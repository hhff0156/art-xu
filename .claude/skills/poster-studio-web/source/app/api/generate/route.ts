/**
 * POST /api/generate
 *
 * Kicks off a poster generation as a tracked task.
 *
 * Three modes:
 *   - "single"   :  one image with the requested aspect
 *   - "four-up"  :  four images, one per aspect (2:3 / 16:9 / 1:1 / 9:16), concurrency capped at 2
 *   - "motion"   :  one image_to_video on a source URL, using a named motion preset
 *
 * Request body shape:
 *   {
 *     mode: "single" | "four-up" | "motion",
 *     // For single + four-up:
 *     brief?: BuildBriefInput,    // see lib/poster-prompt.ts
 *     quality?: "high" | "medium" | "low",
 *     // For motion:
 *     source_url?: string,        // image to animate
 *     preset_id?: string,         // motion preset id
 *     story_title?: string,       // for gallery metadata
 *     genre?: string,
 *     director_anchor?: string,
 *   }
 *
 * Returns 200 with { task_ids: [...] } immediately.
 * Caller polls /api/tasks/[id] every ~2s.
 */

import { NextResponse } from "next/server";
import { callMcpTool, extractMediaUrl } from "@/lib/vault-media";
import { createTask, updateTask } from "@/lib/tasks";
import { appendGallery } from "@/lib/vault";
import {
  buildPrompt,
  ASPECT_SPECS,
  PosterAspect,
  BuildBriefInput,
  motionPresetById,
  MOTION_PRESETS,
  Genre,
  Director,
} from "@/lib/poster-prompt";
import sharp from "sharp";

export const dynamic = "force-dynamic";
export const maxDuration = 600;

interface GenerateBody {
  mode: "single" | "four-up" | "motion";
  brief?: BuildBriefInput;
  quality?: "high" | "medium" | "low";
  source_url?: string;
  preset_id?: string;
  ratio?: "16:9" | "9:16" | "1:1" | "4:3" | "3:4" | "21:9";
  duration?: number;
  resolution?: "480p" | "720p" | "1080p";
  story_title?: string;
  genre?: string;
  director_anchor?: string;
}

const ALL_ASPECTS: PosterAspect[] = ["2:3", "16:9", "1:1", "9:16"];

export async function POST(req: Request) {
  let body: GenerateBody;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }

  if (body.mode === "single") {
    const t = startImageGeneration(body, body.brief!.aspect);
    return NextResponse.json({ task_ids: [t.id] });
  }
  if (body.mode === "four-up") {
    if (!body.brief) {
      return NextResponse.json({ error: "brief required for four-up" }, { status: 400 });
    }
    const ids: string[] = [];
    // Schedule 4 tasks; the runner caps concurrency.
    for (const aspect of ALL_ASPECTS) {
      const t = startImageGeneration(body, aspect);
      ids.push(t.id);
    }
    return NextResponse.json({ task_ids: ids });
  }
  if (body.mode === "motion") {
    if (!body.source_url || !body.preset_id) {
      return NextResponse.json(
        { error: "source_url and preset_id required for motion" },
        { status: 400 },
      );
    }
    const preset = motionPresetById(body.preset_id);
    if (!preset) {
      return NextResponse.json(
        { error: `unknown preset_id; valid: ${MOTION_PRESETS.map((p) => p.id).join(", ")}` },
        { status: 400 },
      );
    }
    const t = startMotionGeneration(body, preset);
    return NextResponse.json({ task_ids: [t.id] });
  }
  return NextResponse.json({ error: "mode must be one of: single, four-up, motion" }, { status: 400 });
}

// ---- concurrency throttle for four-up --------------------------------------
let inFlightImageTasks = 0;
const MAX_IMAGE_CONCURRENCY = 2;
const imageQueue: (() => void)[] = [];

function acquireSlot(): Promise<void> {
  return new Promise<void>((resolve) => {
    if (inFlightImageTasks < MAX_IMAGE_CONCURRENCY) {
      inFlightImageTasks++;
      resolve();
    } else {
      imageQueue.push(() => {
        inFlightImageTasks++;
        resolve();
      });
    }
  });
}

function releaseSlot(): void {
  inFlightImageTasks = Math.max(0, inFlightImageTasks - 1);
  const next = imageQueue.shift();
  if (next) next();
}

// ---- image generation ------------------------------------------------------

function startImageGeneration(body: GenerateBody, aspect: PosterAspect) {
  const brief: BuildBriefInput = { ...body.brief!, aspect };
  const { prompt, aspect: spec } = buildPrompt(brief);

  const params = {
    size: spec.size,
    quality: body.quality ?? "high",
  };

  const task = createTask({
    kind: "image",
    tool: "generate_image",
    prompt,
    params,
    aspect_tag: spec.tag,
    story_title: brief.story_title,
    genre: brief.genre,
  });

  void (async () => {
    await acquireSlot();
    try {
      updateTask(task.id, { status: "running" });
      const raw = await callMcpTool(
        "generate_image",
        { prompt, size: spec.size, quality: body.quality ?? "high" },
        task.abortController?.signal,
      );
      const url = extractMediaUrl(raw);
      if (!url) {
        updateTask(task.id, {
          status: "error",
          completedAt: Date.now(),
          error: `No image URL found in MCP response: ${raw.slice(0, 200)}`,
          rawResult: raw,
        });
        return;
      }
      const completedAt = Date.now();
      updateTask(task.id, { status: "done", completedAt, url, rawResult: raw });

      try {
        await appendGallery({
          id: task.id,
          kind: "image",
          model: "GPT-image-2",
          tool: "generate_image",
          url,
          prompt,
          params,
          brief_id: undefined,
          aspect_tag: spec.tag,
          story_title: brief.story_title,
          genre: brief.genre,
          director_anchor: brief.director_anchor,
          elapsed_s: Math.round((completedAt - task.startedAt) / 1000),
          ts: new Date(completedAt).toISOString(),
        });
      } catch (e) {
        console.error("[gallery write failed]", (e as Error).message);
      }
    } catch (e) {
      const name = (e as Error).name;
      if (name === "AbortError") {
        updateTask(task.id, { status: "aborted", completedAt: Date.now() });
      } else {
        updateTask(task.id, {
          status: "error",
          completedAt: Date.now(),
          error: (e as Error).message,
        });
      }
    } finally {
      releaseSlot();
    }
  })();

  return task;
}

// ---- motion (image_to_video) ----------------------------------------------

function startMotionGeneration(body: GenerateBody, preset: { id: string; label_zh: string; prompt_en: string }) {
  const sourceUrl = body.source_url!;
  const params = {
    preset_id: preset.id,
    preset_label: preset.label_zh,
    duration: body.duration ?? 5,
    resolution: body.resolution ?? "480p",
    ratio: body.ratio ?? "1:1",
  };

  const task = createTask({
    kind: "video",
    tool: "image_to_video",
    prompt: preset.prompt_en,
    params,
    poster: sourceUrl,
    aspect_tag: `motion-${preset.id}`,
    story_title: body.story_title,
    genre: body.genre,
  });

  void (async () => {
    try {
      updateTask(task.id, { status: "running" });

      // 1) Fetch source URL → buffer
      const resp = await fetch(sourceUrl, { signal: task.abortController?.signal });
      if (!resp.ok) {
        throw new Error(`fetch source image: HTTP ${resp.status}`);
      }
      const buf = Buffer.from(await resp.arrayBuffer());

      // 2) Compress with sharp: longest side 640, JPEG q=60
      const compressed = await sharp(buf)
        .rotate()                                     // honor EXIF
        .resize({ width: 640, height: 640, fit: "inside" })
        .jpeg({ quality: 60 })
        .toBuffer();
      const base64 = compressed.toString("base64");

      // 3) Call MCP image_to_video
      const args: Record<string, unknown> = {
        image_base64: base64,
        prompt: preset.prompt_en,
        duration: params.duration,
        resolution: params.resolution,
        ratio: params.ratio,
      };
      const raw = await callMcpTool("image_to_video", args, task.abortController?.signal);
      const url = extractMediaUrl(raw);
      if (!url) {
        updateTask(task.id, {
          status: "error",
          completedAt: Date.now(),
          error: `No mp4 URL found in MCP response: ${raw.slice(0, 600)}`,
          rawResult: raw,
        });
        return;
      }
      const completedAt = Date.now();
      updateTask(task.id, { status: "done", completedAt, url, rawResult: raw });

      try {
        await appendGallery({
          id: task.id,
          kind: "video",
          model: "Seedance 2.0",
          tool: "image_to_video",
          url,
          poster: sourceUrl,
          prompt: preset.prompt_en,
          params,
          aspect_tag: `motion-${preset.id}`,
          story_title: body.story_title,
          genre: body.genre,
          director_anchor: body.director_anchor,
          elapsed_s: Math.round((completedAt - task.startedAt) / 1000),
          ts: new Date(completedAt).toISOString(),
        });
      } catch (e) {
        console.error("[gallery write failed]", (e as Error).message);
      }
    } catch (e) {
      const name = (e as Error).name;
      if (name === "AbortError") {
        updateTask(task.id, { status: "aborted", completedAt: Date.now() });
      } else {
        updateTask(task.id, {
          status: "error",
          completedAt: Date.now(),
          error: (e as Error).message,
        });
      }
    }
  })();

  return task;
}
