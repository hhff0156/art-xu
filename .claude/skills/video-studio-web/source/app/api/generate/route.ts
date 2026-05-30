/**
 * POST /api/generate — kick off a vault-media generation as a tracked task.
 *
 * Why a task model: vault-media MCP calls block for 30-180s during video
 * generation. We don't want the browser fetch to also block that long
 * (HMR / disconnects / refreshes lose the result). Instead:
 *   1. Client POSTs here -> we create a task record + return task_id IMMEDIATELY
 *   2. Server fires off the actual MCP call in background (no await on response)
 *   3. Client polls GET /api/tasks/[id] every 2s
 *   4. On completion, we update the task record + append to gallery.jsonl
 *
 * Request body:
 *   tool          one of generate_image | edit_image | text_to_video |
 *                 image_to_video | veo_text_to_video
 *   prompt        the prompt (for image_to_video, used as motion description)
 *   params        tool-specific params: duration, resolution, ratio, size, etc.
 *   image_base64  required for image_to_video / edit_image
 *   image_url     optional: if provided, we'll fetch+compress it to image_base64
 *                 (saves the client from doing the base64 round-trip)
 *   poster        optional: image URL to use as video card thumbnail
 *   characters    optional: array of character card IDs (for gallery metadata)
 */
import { NextResponse } from "next/server";
import { callMcpTool, extractMediaUrl } from "@/lib/vault-media";
import { createTask, updateTask, TaskKind } from "@/lib/tasks";
import { appendGallery, registerMedia } from "@/lib/vault";
import { checkBudget, recordSpend } from "@/lib/budget";
import { urlToCompressedBase64 } from "@/lib/media-bridge";

export const dynamic = "force-dynamic";
export const maxDuration = 600;

interface GenBody {
  tool: string;
  prompt: string;
  params?: Record<string, unknown>;
  image_base64?: string;
  image_url?: string;        // alternative to image_base64: server fetches+compresses it
  poster?: string;
  characters?: string[];
  register?: boolean;        // whether to write to 视频URL.md / 图片URL.md
}

const VIDEO_TOOLS = new Set(["text_to_video", "image_to_video", "veo_text_to_video"]);
const VALID_TOOLS = new Set([
  "generate_image",
  "edit_image",
  "text_to_video",
  "image_to_video",
  "veo_text_to_video",
]);

const TOOL_TO_MODEL: Record<string, string> = {
  generate_image: "GPT-image-2",
  edit_image: "GPT-image-2",
  text_to_video: "Seedance 2.0",
  image_to_video: "Seedance 2.0",
  veo_text_to_video: "Veo 3.1",
};

export async function POST(req: Request) {
  let body: GenBody;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }

  if (!body.tool || !VALID_TOOLS.has(body.tool)) {
    return NextResponse.json(
      { error: `tool must be one of ${[...VALID_TOOLS].join(", ")}` },
      { status: 400 },
    );
  }
  if (!body.prompt && body.tool !== "edit_image" && body.tool !== "image_to_video") {
    return NextResponse.json({ error: "prompt required" }, { status: 400 });
  }
  if ((body.tool === "image_to_video" || body.tool === "edit_image") && !body.image_base64 && !body.image_url) {
    return NextResponse.json(
      { error: `${body.tool} requires image_base64 or image_url` },
      { status: 400 },
    );
  }

  // ── Daily budget guardrail (CLAUDE.md: $100/day default; env STUDIO_DAILY_BUDGET_USD)
  const budget = checkBudget(body.tool, body.params);
  if (!budget.ok) {
    return NextResponse.json({ error: `预算超限：${budget.reason}`, budget }, { status: 402 });
  }

  const kind: TaskKind = VIDEO_TOOLS.has(body.tool) ? "video" : "image";

  // Assemble the arguments forwarded to the MCP tool
  const args: Record<string, unknown> = { ...(body.params ?? {}) };
  if (body.prompt) args.prompt = body.prompt;
  if (body.image_base64) args.image_base64 = body.image_base64;

  const task = createTask({
    kind,
    tool: body.tool,
    prompt: body.prompt ?? "",
    params: body.params ?? {},
    poster: body.poster,
    characters: body.characters,
  });

  // Fire-and-forget background work
  (async () => {
    updateTask(task.id, { status: "running" });
    try {
      // Resolve an image URL → compressed base64 server-side (no browser CORS)
      if (body.image_url && !args.image_base64) {
        args.image_base64 = await urlToCompressedBase64(body.image_url);
      }
      const raw = await callMcpTool(body.tool, args, task.abortController?.signal);
      const url = extractMediaUrl(raw);
      if (!url) {
        updateTask(task.id, {
          status: "error",
          completedAt: Date.now(),
          error: `No media URL found in MCP response: ${raw.slice(0, 200)}`,
          rawResult: raw,
        });
        return;
      }
      const completedAt = Date.now();
      updateTask(task.id, {
        status: "done",
        completedAt,
        url,
        rawResult: raw,
      });
      recordSpend(body.tool, budget.estUsd, "ui");

      // Persist to gallery.jsonl
      try {
        await appendGallery({
          id: task.id,
          kind,
          model: TOOL_TO_MODEL[body.tool] ?? body.tool,
          tool: body.tool,
          url,
          poster: body.poster,
          prompt: body.prompt ?? "",
          params: body.params ?? {},
          characters: body.characters,
          elapsed_s: Math.round((completedAt - task.startedAt) / 1000),
          ts: new Date(completedAt).toISOString(),
        });
      } catch (e) {
        console.error("[gallery write failed]", (e as Error).message);
      }

      // Optionally register to 视频URL.md / 图片URL.md
      if (body.register) {
        try {
          await registerMedia({
            kind,
            url,
            description: body.prompt ?? "",
            model: TOOL_TO_MODEL[body.tool] ?? body.tool,
            poster: body.poster,
          });
        } catch (e) {
          console.error("[register media failed]", (e as Error).message);
        }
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

  return NextResponse.json({
    id: task.id,
    kind,
    tool: body.tool,
    startedAt: task.startedAt,
  });
}
