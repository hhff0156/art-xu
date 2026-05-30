/**
 * POST /api/compose — concatenate N video clips into a single mp4.
 *
 * Body:
 *   urls:    string[]   — list of source video URLs (COS public reads)
 *   reencode: boolean?  — force ffmpeg re-encode (slower, more compatible)
 *
 * Response:
 *   { id, status, ... }  — same task model as /api/generate
 *
 * The actual ffmpeg work happens in background. Poll /api/tasks/[id] for status.
 * Final mp4 lands at <DEST>/public/composed/<id>.mp4 and is served as /composed/<id>.mp4.
 *
 * GET /api/compose — preflight check: is ffmpeg available?
 */
import { NextResponse } from "next/server";
import path from "node:path";
import os from "node:os";
import { ffmpegAvailable, composeClips, findFfmpeg } from "@/lib/compose";
import { createTask, updateTask } from "@/lib/tasks";
import { appendGallery } from "@/lib/vault";

export const dynamic = "force-dynamic";
export const maxDuration = 600;

interface ComposeBody {
  urls?: string[];
  reencode?: boolean;
}

const PUBLIC_COMPOSED_DIR = path.join(process.cwd(), "public", "composed");

export async function GET() {
  // Try PATH first, then common install locations
  let check = await ffmpegAvailable();
  if (!check.ok) {
    const fallback = findFfmpeg();
    if (fallback) {
      process.env.FFMPEG_PATH = fallback;
      check = await ffmpegAvailable();
    }
  }
  return NextResponse.json({
    ok: check.ok,
    version: check.version,
    error: check.error,
    publicDir: PUBLIC_COMPOSED_DIR,
  });
}

export async function POST(req: Request) {
  let body: ComposeBody;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }
  const urls = (body.urls ?? []).filter((u) => typeof u === "string" && u.length > 8);
  if (urls.length < 1) {
    return NextResponse.json({ error: "need at least 1 url" }, { status: 400 });
  }
  if (urls.length > 30) {
    return NextResponse.json({ error: "too many clips (cap 30)" }, { status: 400 });
  }

  // Preflight ffmpeg
  let check = await ffmpegAvailable();
  if (!check.ok) {
    const fallback = findFfmpeg();
    if (fallback) {
      process.env.FFMPEG_PATH = fallback;
      check = await ffmpegAvailable();
    }
  }
  if (!check.ok) {
    return NextResponse.json(
      {
        error:
          "ffmpeg not found. Install it:\n" +
          "  macOS:    brew install ffmpeg\n" +
          "  Ubuntu:   sudo apt install ffmpeg\n" +
          "  Windows:  winget install ffmpeg\n" +
          `Probe: ${check.error ?? "(no version)"}`,
      },
      { status: 503 },
    );
  }

  const task = createTask({
    kind: "video",
    tool: "compose",
    prompt: `合成 ${urls.length} 段视频`,
    params: { urls, reencode: !!body.reencode, ffmpeg: check.version },
  });

  // Fire-and-forget
  (async () => {
    updateTask(task.id, { status: "running" });
    try {
      const tmpDir = path.join(os.tmpdir(), "video-studio-compose", task.id);
      const result = await composeClips({
        urls,
        outId: task.id,
        publicDir: PUBLIC_COMPOSED_DIR,
        tmpDir,
        reencode: !!body.reencode,
        signal: task.abortController?.signal,
        onProgress: (msg) => {
          updateTask(task.id, { error: msg });   // borrowing `error` as ephemeral progress message
        },
      });
      const completedAt = Date.now();
      updateTask(task.id, {
        status: "done",
        completedAt,
        url: result.publicUrl,
        error: undefined,
        rawResult: JSON.stringify({
          bytes: result.bytes,
          durationMs: result.durationMs,
        }),
      });
      // Append to gallery so the result is visible across page refresh
      try {
        await appendGallery({
          id: task.id,
          kind: "video",
          model: "ffmpeg concat",
          tool: "compose",
          url: result.publicUrl,
          prompt: `合成 ${urls.length} 段视频`,
          params: { urls, reencode: !!body.reencode },
          elapsed_s: Math.round((completedAt - task.startedAt) / 1000),
          ts: new Date(completedAt).toISOString(),
        });
      } catch (e) {
        console.error("[compose gallery write failed]", (e as Error).message);
      }
    } catch (e) {
      const err = e as Error;
      updateTask(task.id, {
        status: err.name === "AbortError" ? "aborted" : "error",
        completedAt: Date.now(),
        error: err.message,
      });
    }
  })();

  return NextResponse.json({
    id: task.id,
    kind: "video",
    tool: "compose",
    startedAt: task.startedAt,
  });
}
