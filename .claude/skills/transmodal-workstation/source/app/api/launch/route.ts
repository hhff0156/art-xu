/**
 * On-demand launch endpoint.
 *
 *   GET /api/launch?port=3040           → ensure it's running (spawn if down)
 *   GET /api/launch?port=3040&check=1   → only report status, never spawn
 *
 * Response: { ready, launchable, started? }
 *   ready      — the port is listening now
 *   launchable — we know how to start this port (see lib/launchers)
 *   started    — we just spawned it this call
 *
 * The /go page calls this (once to trigger, then with check=1 to poll).
 */
import { NextResponse } from "next/server";
import { spawn } from "node:child_process";
import { isPortUp, launchSpecForPort } from "@/lib/launchers";

export const dynamic = "force-dynamic";

// Debounce re-spawns: if the user clicks again while an app is still booting,
// don't fire a second `npm run dev`. port -> last-spawn timestamp.
const starting = new Map<number, number>();
const START_TTL_MS = 40_000;

export async function GET(req: Request) {
  const u = new URL(req.url);
  const port = Number(u.searchParams.get("port"));
  const check = u.searchParams.get("check") === "1";
  if (!Number.isInteger(port) || port < 1 || port > 65535) {
    return NextResponse.json({ error: "invalid port" }, { status: 400 });
  }

  if (await isPortUp(port)) {
    starting.delete(port);
    return NextResponse.json({ ready: true, launchable: !!launchSpecForPort(port) });
  }

  const spec = launchSpecForPort(port);
  // Just polling, or nothing we can start → report and stop.
  if (check || !spec) {
    return NextResponse.json({ ready: false, launchable: !!spec });
  }

  // Down + we know how to start it + not a poll → spawn (unless one is already
  // booting within the TTL window).
  const last = starting.get(port);
  const now = Date.now();
  if (!last || now - last > START_TTL_MS) {
    starting.set(port, now);
    try {
      // Spawn with a CLEAN, login-shell-like env — NOT the hub's process.env.
      // The hub is itself a `next dev` process, so its process.env carries Next
      // runtime vars plus its own .env.local values (NEXT_PUBLIC_TITLE,
      // VAULT_ROOT, …). Inheriting those wholesale breaks the child's own
      // .env.local loading — song-master came up titled "marx 的超模态工作台" /
      // "Transmodal Workstation" instead of "🎵 主题曲大师". A direct `npm run
      // dev` (clean shell env) loads .env.local fine, so we mirror that: pass
      // only PATH/HOME/locale essentials and let each child read its own config.
      const KEEP = ["PATH", "HOME", "USER", "SHELL", "LANG", "LC_ALL", "LC_CTYPE", "TMPDIR", "TERM", "TZ"];
      const childEnv: NodeJS.ProcessEnv = {};
      for (const k of KEEP) {
        const v = process.env[k];
        if (v !== undefined) childEnv[k] = v;
      }
      const child = spawn(spec.cmd, spec.args, {
        cwd: spec.cwd,
        detached: true, // survive this request and the hub itself
        stdio: "ignore",
        env: childEnv,
      });
      child.unref();
    } catch (e) {
      starting.delete(port);
      return NextResponse.json(
        { ready: false, launchable: true, error: (e as Error).message },
        { status: 500 },
      );
    }
  }
  return NextResponse.json({ ready: false, launchable: true, started: true });
}
