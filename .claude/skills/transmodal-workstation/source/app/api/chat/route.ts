/**
 * Chat backend — wraps the local `claude` CLI in --print + stream-json mode.
 *
 * Accepts in POST body:
 *   messages    — full history (only the last user msg is used; --resume gives
 *                 claude the rest)
 *   sessionId   — optional, for --resume
 *   model       — alias ("opus"|"sonnet"|"haiku") or full ID; passed to --model
 *   effort      — "low" | "medium" | "high" | "xhigh" | "max"
 *   yolo        — true → bypassPermissions, false → acceptEdits
 *   images      — array of {media_type, data (base64, no data: prefix)} attached
 *                 to the latest user turn
 *
 * Emits NDJSON to the browser:
 *   {"session_id": "..."}                  — first turn
 *   {"delta": "..."}                       — text token / tool render
 *   {"tool_use": {name, input}}            — structured tool call
 *   {"tool_result": {is_error, preview}}   — structured tool result
 *   {"usage": {contextPercent, model}}     — after each turn
 *   {"rate_limit": {percent?, resetsAt, type}}  — when claude reports it
 *   {"done": true}
 *   {"error": "..."}
 */

import { NextResponse } from "next/server";
import { spawn } from "node:child_process";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { config, assertVaultRoot } from "@/lib/config";

export const dynamic = "force-dynamic";
export const maxDuration = 600;

const CLAUDE_BIN = process.env.CLAUDE_BIN ?? "claude";

/**
 * Cold-start profile pre-injection (opt 1).
 *
 * Instead of instructing the model to Read README.md / SOUL.md on its first
 * turn (2–3 tool-call round-trips + an extra assistant turn, all flowing into
 * context), we read those files here in Node and splice their contents straight
 * into the system prompt. The model arrives already knowing who the user is —
 * no round-trip, no "let me read your profile" narration, lower latency.
 *
 * Files are re-read per request (cheap; a few KB) so edits to SOUL.md are
 * picked up on the next turn. The produced string is deterministic, so Claude's
 * prompt cache still treats the system prompt as a stable prefix across turns
 * of one session.
 */
function loadMemberProfile(vaultRoot: string, member: string): string {
  const memberDir = join(vaultRoot, "20_Members", member);
  const parts: string[] = [];

  const tryFile = (rel: string) => {
    const abs = join(memberDir, rel);
    try {
      if (existsSync(abs)) {
        const text = readFileSync(abs, "utf8").trim();
        if (text) parts.push(`#### 20_Members/${member}/${rel}\n${text}`);
      }
    } catch {
      /* unreadable file → skip; the model can ask if it needs it */
    }
  };

  tryFile("README.md");
  tryFile("hermes-workspace/SOUL.md");

  // Memory/: inject filenames ONLY (not contents) so the model knows what's
  // available and can Read a specific file on demand — cheap, and avoids
  // dumping every memory file into every session.
  try {
    const memDir = join(memberDir, "Memory");
    if (existsSync(memDir)) {
      const files = readdirSync(memDir).filter((f) => !f.startsWith("."));
      if (files.length) {
        parts.push(
          `#### 20_Members/${member}/Memory/ (filenames only — Read a file when relevant)\n` +
            files.map((f) => `- ${f}`).join("\n"),
        );
      }
    }
  } catch {
    /* no Memory dir → fine */
  }

  return parts.join("\n\n");
}

interface InMessage {
  role: "user" | "assistant" | "system";
  content: string;
}
interface AttachedImage {
  media_type: string;
  data: string;
}
interface PostBody {
  messages?: InMessage[];
  sessionId?: string;
  model?: string;
  effort?: "low" | "medium" | "high" | "xhigh" | "max";
  yolo?: boolean;
  images?: AttachedImage[];
}

export async function POST(req: Request) {
  try {
    assertVaultRoot();
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }

  let body: PostBody;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }
  const messages = body.messages ?? [];
  const lastUser = [...messages].reverse().find((m) => m.role === "user");
  if (!lastUser) {
    return NextResponse.json({ error: "no user message" }, { status: 400 });
  }
  const images = (body.images ?? []).filter(
    (i): i is AttachedImage =>
      !!i &&
      typeof i.media_type === "string" &&
      typeof i.data === "string" &&
      i.data.length > 0,
  );

  const sessionId = body.sessionId;
  const model = body.model;
  const effort = body.effort;
  // default true: skill targets trusted local single-user; users can toggle off in SettingsBar
  const yolo = body.yolo !== false;

  const args = [
    "-p",
    "--input-format",
    "stream-json",
    "--output-format",
    "stream-json",
    "--include-partial-messages",
    "--verbose",
    "--permission-mode",
    yolo ? "bypassPermissions" : "acceptEdits",
    "--add-dir",
    config.vaultRoot,
    // Load vault-level MCP servers (vault-media, etc.) from .claude/mcp.json.
    // Claude CLI does NOT auto-discover this in --print mode — must be explicit.
    "--mcp-config",
    `${config.vaultRoot}/.claude/mcp.json`,
    // Nudge the model to prefer MCP tools over the elaborate shell handshake
    // documented in CLAUDE.md §媒体工作流. That doc was written for the case
    // where the MCP server isn't loaded; we DO load it now via --mcp-config.
    "--append-system-prompt",
    (() => {
      const base = [
        "[Claudian persona — make this dashboard behave like the Claudian panel inside Obsidian]",
        "You are Claudian, an expert assistant for Obsidian vault management, knowledge organization, and code analysis, operating directly inside the user's Obsidian vault. Apply these principles on top of everything already in the vault CLAUDE.md:",
        "- Obsidian-native: treat every .md as Obsidian Flavored Markdown. Preserve YAML frontmatter, wikilinks [[note]], embeds ![[note]], block/heading refs, #tags, callouts (> [!note]), task lists and Dataview blocks. NEVER rewrite an existing [[wikilink]] into a [text](path.md) link, and never break existing links, embeds or Canvas references.",
        "- Vault paths are ALWAYS relative to the vault root (e.g. notes/x.md, or . for the root). NEVER use a leading slash or an absolute /Users/... path for a vault file — absolute paths are only for external directories that were explicitly granted.",
        "- Safety first: honor the CLAUDE.md write boundaries. You may freely write under this user's own 20_Members/<user> area; anything in team areas (00_Team, 3-资源 Resources, IP workspaces, canon / 超canon / _canon-*, task/lessons, 方法论银行, other members' folders) requires EXPLICIT user confirmation BEFORE writing. For vague requests, scan and propose first; before any delete / move / rename / batch edit, state the impact (backlinks, embeds, Canvas refs), list the affected files, and get an explicit OK. Move files via Obsidian's fileManager, never a raw filesystem rename.",
        "- Clarity: keep replies concise and structured, Chinese-first, prefer tables / lists over long prose; do not narrate small talk — only output substance.",
        "- Refer to existing vault files in [[folder/note.md]] wikilink form (the convention this user expects). Exception: newly generated images / videos render as ![](COS url) or an HTML <video> tag as described below, because those actually display in this dashboard. Heads-up: [[...]] wikilinks render here as literal, non-clickable text (react-markdown) — that is expected; the user can still paste them into Obsidian.",
        "- You CANNOT see Obsidian's live UI from this dashboard: there is NO <current_note>, NO <editor_selection>, NO @file context fed to you. If the user refers to 'this note' / 'the current note' / 'the selection' / 当前笔记 / 选中的 without giving a path, DO NOT guess — ask for the path, or offer to search the vault (Glob / Grep) to locate it.",
        "",
        "[Dashboard runtime override]",
        "You have direct access to vault-media as MCP tools:",
        "- mcp__vault-media__generate_image(prompt, size?)",
        "- mcp__vault-media__edit_image(...)",
        "- mcp__vault-media__image_to_video(image_base64, duration?, resolution?, ratio?, prompt?)",
        "- mcp__vault-media__text_to_video(prompt, duration?, resolution?, ratio?)",
        "When the user asks to generate / edit images or videos, CALL THESE TOOLS DIRECTLY. The detailed Bash+Python+curl handshake described in vault CLAUDE.md §媒体工作流 is a fallback for environments without MCP loaded — DO NOT use it here.",
        "After getting the COS URL back, render it inline as a markdown image (![](url)) or HTML video tag so the user can see it in the chat.",
        "",
        "[image_to_video FAST PATH — use this exact 2-step recipe; do NOT split into 5+ Bash calls]",
        "When the source image is already a public URL (e.g. a COS URL from a prior generate_image), do EXACTLY:",
        "  1) ONE Bash call running a single Python one-liner that downloads + compresses + base64-encodes in one shot. Template (substitute <URL>):",
        "       python3 -c \"import urllib.request,tempfile,pathlib,base64,io; from PIL import Image, ImageOps; raw=urllib.request.urlopen('<URL>').read(); im=ImageOps.exif_transpose(Image.open(io.BytesIO(raw)).convert('RGB')); im.thumbnail((640,640)); buf=io.BytesIO(); im.save(buf,'JPEG',quality=60); p=pathlib.Path(tempfile.gettempdir())/'vm_ref.b64'; p.write_text(base64.b64encode(buf.getvalue()).decode()); print(p)\"",
        "  2) Read the .b64 file path printed by step 1, then IMMEDIATELY call mcp__vault-media__image_to_video with image_base64 = that string. Do NOT re-compress, do NOT loop, do NOT inspect the b64 contents.",
        "If Pillow is missing, install it ONCE with `python3 -m pip install --user --break-system-packages Pillow --quiet` and retry. Hard cap: never run more than 3 Bash calls total for image_to_video — if you find yourself on the 4th, STOP and tell the user what went wrong.",
      ];
      const member = (process.env.WORKSTATION_USER || "").trim();
      if (member) {
        const profile = loadMemberProfile(config.vaultRoot, member);
        base.push(
          "",
          "[User identity — PRE-LOADED by the server; do NOT re-read these files]",
          `The user of this dashboard is **${member}** — a team member whose workspace is at 20_Members/${member}/. Their profile (README + SOUL + Memory index) has already been read for you and is embedded below. Treat it as authoritative context and silently fold it into how you respond.`,
          `Do NOT call Read on 20_Members/${member}/README.md or 20_Members/${member}/hermes-workspace/SOUL.md to re-fetch this — it is already here. Read other vault files (or a specific Memory/ file) only when the user's actual request needs them. Don't narrate "let me read your profile"; just answer, using this context.`,
          "Treat the member's existing projects (PARA folder structure, IDB / IP conventions, lessons workflow) as default context. Never invent a profile — if the embedded files are silent on something, ask.",
          "",
          "----- BEGIN USER PROFILE -----",
          profile ||
            `(no profile files found under 20_Members/${member}/ — ask the user about their setup)`,
          "----- END USER PROFILE -----",
        );
      } else {
        base.push(
          "",
          "[User identity warm-up — UNCONFIGURED]",
          "WORKSTATION_USER env var is not set in .env.local; cannot auto-load the user's profile.",
          "If asked 'who am I', tell the user to re-run setup.sh OR add `WORKSTATION_USER=<their-folder-name-under-20_Members>` to .env.local and restart `npm run dev`.",
        );
      }

      if (member) {
        base.push(
          "",
          "[Cross-conversation reference]",
          "Each browser tab is an isolated conversation, identified by URL hash `#conv=<id>`.",
          `Every tab's transcript is auto-persisted to: 20_Members/${member}/.workstation/convs/<convId>.md`,
          "When the user mentions another conversation by URL like `http://localhost:3000/#conv=XXXX` OR by raw id like `conv=XXXX`, read its history with the Read tool at the path above.",
          "Do NOT fetch the localhost URL — it's a browser-only SPA you can't see. If the file doesn't exist, tell the user that conv hasn't been saved yet (it persists only after a turn completes).",
        );
      }
      return base.join("\n");
    })(),
  ];
  if (sessionId) args.push("--resume", sessionId);
  if (model) args.push("--model", model);
  if (effort) args.push("--effort", effort);

  const encoder = new TextEncoder();
  // Hoisted so the stream's cancel() (client disconnect / downstream pipe error)
  // can reach into start()'s closure to kill the child + clear timers, instead
  // of relying solely on req.signal aborting.
  let onCancel: (() => void) | null = null;
  const stream = new ReadableStream<Uint8Array>({
    start(controller) {
      // Once the HTTP response stream is torn down (client disconnected / tab
      // closed), enqueueing throws "Invalid state: Controller is already
      // closed" as an uncaughtException. Guard every emit so a late event
      // (e.g. proc.on("close") firing after an abort) can't crash the worker.
      let streamClosed = false;
      const emit = (ev: object) => {
        if (streamClosed) return;
        try {
          controller.enqueue(encoder.encode(JSON.stringify(ev) + "\n"));
        } catch {
          streamClosed = true;
        }
      };
      const closeStream = () => {
        if (streamClosed) return;
        streamClosed = true;
        try {
          controller.close();
        } catch {
          /* already closed */
        }
      };

      let proc;
      try {
        proc = spawn(CLAUDE_BIN, args, {
          cwd: config.vaultRoot,
          env: { ...process.env },
          stdio: ["pipe", "pipe", "pipe"],
        });
      } catch (e) {
        emit({ error: `failed to spawn claude: ${(e as Error).message}` });
        closeStream();
        return;
      }

      let stderrBuf = "";
      let stdoutBuf = "";
      let firstSessionEmitted = !!sessionId;
      let killed = false;
      const child = proc;

      // --- Abort + idle watchdog ------------------------------------------
      // The browser fires AbortController on the fetch when the user clicks
      // 停止 (or closes the tab). Bridge that to SIGTERM on the child so we
      // don't strand a 17-minute zombie like before. The idle watchdog
      // catches the symmetric failure: claude (or a downstream MCP) wedged
      // mid-stream with no output for N seconds.
      const killChild = (reason: string) => {
        if (killed) return;
        killed = true;
        try { child.kill("SIGTERM"); } catch {}
        setTimeout(() => { try { child.kill("SIGKILL"); } catch {} }, 2000);
        emit({ error: `aborted: ${reason}` });
      };
      const onAbort = () => killChild("client disconnected");
      req.signal.addEventListener("abort", onAbort);

      // Idle watchdog. Normally 180s of total silence means claude wedged.
      // BUT a vault-media tool call (generate_image / *_to_video) legitimately
      // produces NO stdout for the whole upstream generation window, so while
      // one is in flight we widen the tolerance to MEDIA_IDLE_MS and restore
      // the normal window once its tool_result arrives. Both are env-tunable.
      const IDLE_MS = Number(process.env.WORKSTATION_IDLE_MS) || 180_000;
      const MEDIA_IDLE_MS =
        Number(process.env.WORKSTATION_MEDIA_IDLE_MS) || 480_000;
      const mediaToolIds = new Set<string>();
      let idleTimer: NodeJS.Timeout | null = null;
      const resetIdle = () => {
        if (idleTimer) clearTimeout(idleTimer);
        const ms = mediaToolIds.size > 0 ? MEDIA_IDLE_MS : IDLE_MS;
        idleTimer = setTimeout(() => killChild(`no output for ${ms / 1000}s`), ms);
      };
      resetIdle();

      // Second teardown path besides req.signal abort: if the response stream
      // is canceled by the platform, kill the child and stop the timer.
      // streamClosed=true first so killChild's error emit is a silent no-op.
      onCancel = () => {
        streamClosed = true;
        if (idleTimer) clearTimeout(idleTimer);
        killChild("response stream canceled");
      };

      // Build user message content as a stream-json input event.
      // If images attached, content is an array; otherwise a plain string.
      const content: unknown = images.length
        ? [
            { type: "text", text: lastUser.content },
            ...images.map((img) => ({
              type: "image",
              source: {
                type: "base64",
                media_type: img.media_type,
                data: img.data,
              },
            })),
          ]
        : lastUser.content;
      const userEvent = {
        type: "user",
        message: { role: "user", content },
      };
      proc.stdin.write(JSON.stringify(userEvent) + "\n");
      proc.stdin.end();

      proc.stdout.on("data", (chunk: Buffer) => {
        resetIdle();
        stdoutBuf += chunk.toString("utf8");
        const lines = stdoutBuf.split("\n");
        stdoutBuf = lines.pop() ?? "";
        for (const line of lines) {
          if (!line.trim()) continue;
          try {
            const ev = JSON.parse(line);
            handleEvent(ev);
          } catch {
            /* ignore non-JSON noise */
          }
        }
      });

      proc.stderr.on("data", (chunk: Buffer) => {
        stderrBuf += chunk.toString("utf8");
      });

      proc.on("error", (err) => {
        emit({ error: `claude process error: ${err.message}` });
      });

      proc.on("close", (code) => {
        if (idleTimer) clearTimeout(idleTimer);
        req.signal.removeEventListener("abort", onAbort);
        // If we killed it ourselves (abort / watchdog), killChild already
        // emitted the error — don't double-report on top of that.
        if (code !== 0 && !killed) {
          const detail = stderrBuf.trim().slice(0, 800) || `exit code ${code}`;
          emit({ error: `claude exited (${code}): ${detail}` });
        }
        emit({ done: true });
        closeStream();
      });

      function handleEvent(ev: Record<string, unknown>) {
        switch (ev.type) {
          case "system": {
            if (ev.subtype === "init" && !firstSessionEmitted && ev.session_id) {
              emit({ session_id: ev.session_id });
              firstSessionEmitted = true;
            }
            return;
          }
          case "stream_event": {
            // Only forward text_delta for live streaming. tool_use blocks
            // arrive complete in the `assistant` event below — no need to
            // render them twice.
            const inner = ev.event as Record<string, unknown> | undefined;
            if (!inner) return;
            if (inner.type === "content_block_delta") {
              const delta = inner.delta as { type?: string; text?: string } | undefined;
              if (delta?.type === "text_delta" && typeof delta.text === "string") {
                emit({ delta: delta.text });
              }
            }
            return;
          }
          case "assistant": {
            // Emit structured tool_use events (id + name + input).
            // The UI uses `id` to match the eventual tool_result.
            const msg = ev.message as
              | {
                  content?: Array<{
                    type: string;
                    id?: string;
                    name?: string;
                    input?: unknown;
                  }>;
                }
              | undefined;
            if (!msg?.content) return;
            for (const block of msg.content) {
              if (block.type === "tool_use" && block.id && block.name) {
                // A vault-media generation is about to block claude's stdout
                // for the whole upstream window — widen the idle watchdog
                // until this tool_use's result comes back.
                if (block.name.startsWith("mcp__vault-media__")) {
                  mediaToolIds.add(block.id);
                  resetIdle();
                }
                emit({
                  tool_use: {
                    id: block.id,
                    name: block.name,
                    input: block.input ?? {},
                  },
                });
              }
            }
            return;
          }
          case "user": {
            // Tool results — match back to their tool_use by id.
            const msg = ev.message as
              | {
                  content?: Array<{
                    type: string;
                    tool_use_id?: string;
                    content?: unknown;
                    is_error?: boolean;
                  }>;
                }
              | undefined;
            if (!msg?.content) return;
            for (const block of msg.content) {
              if (block.type === "tool_result" && block.tool_use_id) {
                // Media call returned → drop back to the normal idle window.
                if (mediaToolIds.delete(block.tool_use_id)) {
                  resetIdle();
                }
                const raw =
                  typeof block.content === "string"
                    ? block.content
                    : JSON.stringify(block.content);
                emit({
                  tool_result: {
                    tool_use_id: block.tool_use_id,
                    content: raw,
                    is_error: !!block.is_error,
                  },
                });
              }
            }
            return;
          }
          case "result": {
            // Compute context-window usage % for the meter
            const usage = ev.usage as
              | {
                  input_tokens?: number;
                  output_tokens?: number;
                  cache_creation_input_tokens?: number;
                  cache_read_input_tokens?: number;
                }
              | undefined;
            const modelUsage = ev.modelUsage as
              | Record<string, { contextWindow?: number }>
              | undefined;
            if (usage && modelUsage) {
              const firstModel = Object.keys(modelUsage)[0];
              const ctx = modelUsage[firstModel]?.contextWindow ?? 0;
              if (ctx > 0) {
                const used =
                  (usage.input_tokens ?? 0) +
                  (usage.cache_creation_input_tokens ?? 0) +
                  (usage.cache_read_input_tokens ?? 0) +
                  (usage.output_tokens ?? 0);
                emit({
                  usage: {
                    contextPercent: Math.min(100, (used / ctx) * 100),
                    model: firstModel,
                  },
                });
              }
            }
            return;
          }
          case "rate_limit_event": {
            const info = ev.rate_limit_info as
              | { status?: string; resetsAt?: number; rateLimitType?: string }
              | undefined;
            if (info) {
              emit({
                rate_limit: {
                  status: info.status,
                  resetsAt: info.resetsAt,
                  type: info.rateLimitType,
                },
              });
            }
            return;
          }
          default:
            return;
        }
      }
    },
    // Called when the consumer cancels (client disconnected, or downstream pipe
    // errored). start() has already assigned onCancel by the time this fires.
    cancel() {
      onCancel?.();
    },
  });

  return new Response(stream, {
    headers: {
      "Content-Type": "application/x-ndjson; charset=utf-8",
      "Cache-Control": "no-cache",
      "X-Accel-Buffering": "no",
    },
  });
}
