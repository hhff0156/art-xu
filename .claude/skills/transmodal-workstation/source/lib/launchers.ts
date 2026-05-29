/**
 * On-demand launcher registry for the sibling local apps.
 *
 * The hub (this app, :3000) runs under launchd and is always up. The other
 * workstations are NOT kept running — instead, when the user clicks one, the
 * hub checks whether its port is listening and, if not, spawns it (npm run dev
 * / python server) detached, then the /go page polls until it's up and
 * redirects. This avoids keeping 5 dev servers resident.
 *
 * Only ports we know how to start appear here; an arbitrary user-added URL is
 * "not launchable" and /go just tries to open it directly.
 */
import net from "node:net";
import os from "node:os";
import path from "node:path";
import { config } from "./config";

export interface LaunchSpec {
  cwd: string;
  cmd: string;
  args: string[];
}

const workApp = (name: string) => path.join(os.homedir(), "work", name);

/** Map a localhost port to how to start the app that should own it. */
export function launchSpecForPort(port: number): LaunchSpec | null {
  switch (port) {
    case 3010:
      return { cwd: workApp("poster-studio"), cmd: "npm", args: ["run", "dev"] };
    case 3020:
      return { cwd: workApp("video-studio"), cmd: "npm", args: ["run", "dev"] };
    case 3030:
      return { cwd: workApp("song-master"), cmd: "npm", args: ["run", "dev"] };
    case 3040:
      return { cwd: workApp("marx-dashboard"), cmd: "npm", args: ["run", "dev"] };
    case 8731:
      // 文案工作台 is a python server launched from the vault root.
      return {
        cwd: config.vaultRoot,
        cmd: "python3",
        args: [".claude/skills/skills-frontend/server.py"],
      };
    default:
      return null;
  }
}

/** True if something is already listening on 127.0.0.1:port. */
export function isPortUp(port: number, host = "127.0.0.1", timeout = 700): Promise<boolean> {
  return new Promise((resolve) => {
    const sock = new net.Socket();
    let done = false;
    const finish = (up: boolean) => {
      if (done) return;
      done = true;
      try {
        sock.destroy();
      } catch {}
      resolve(up);
    };
    sock.setTimeout(timeout);
    sock.once("connect", () => finish(true));
    sock.once("timeout", () => finish(false));
    sock.once("error", () => finish(false));
    try {
      sock.connect(port, host);
    } catch {
      finish(false);
    }
  });
}
