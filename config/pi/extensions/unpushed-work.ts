/** Session start: warn about work that exists only on this machine (Hard Rule 2); read only, no model calls. */
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { homedir } from "node:os";
import { resolve } from "node:path";

export default function (pi: ExtensionAPI) {
  pi.on("session_start", async (_event, ctx) => {
    const script = resolve(homedir(), "agents-config/scripts/unpushed_work.py");
    const result = await pi.exec("python3", [script, "--budget", "8"], { timeout: 15000 });
    if (result.code === 1 && result.stdout.trim()) {
      ctx.ui.notify("Work on this machine only (Hard Rule 2): push it before new work.\n" + result.stdout.trim(), "warning");
    }
  });
}
