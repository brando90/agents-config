---
name: pi-local-herdr
description: Use when running Pi with Gemini or local Ollama, resuming a Pi task, or troubleshooting a Herdr connection.
---

# Run Pi or recover a connection

Start in the working repository. Check which model, machine and budget
the task calls for before choosing a launcher.

## Choose the runtime

Use `pi-gemini` for authorized Gemini work. Keep provider keys out of
files and logs. Use `pi-local` for offline work through local Ollama.
A change of provider needs an explicit handoff.

Resume a saved session with its original launcher and `--session PATH`.
For a fresh session, follow the [checkpoint and recovery steps](references/procedure.md).
Verify the first useful result before treating the handoff as complete.

## Find the failing layer

Check the [Herdr profile](references/herdr.md) if selection, pasting or
the terminal connection fails. Once connected, use the [remote Pi checks](references/remote-pi.md)
to verify the launcher on the intended host. Reuse the existing install.
