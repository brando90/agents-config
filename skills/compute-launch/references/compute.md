# Compute launch, hosts and cleanup

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/compute-launch/references/compute.md>

**TLDR:** Full rule text for the `compute-launch` skill, moved from `rules/` on 12-11-2026; the rule headings stay as anchors.

## Hard Rule 5

**Launch without waiting.** Brando, 12-16-2026: "Please please don't stall things."
He waived launch approval for vb, vb-priv, corr vs ce and anarres experiments, so
his waiver is the go.

1. Experiments, mega QA and heavy, overnight or unattended runs use the account
   `round-robin` picks (spare credits, Cursor/Grok included). Run to the real limit,
   then fail over to the next account or host.
2. Use free or already-allocated hardware. Stop only for cost (a paid key, overage,
   top-ups or paid cloud) or a missing credential (no login or allocation for that
   host), and report that one blocker with a ready launcher.
3. vb-priv stays on Vals accounts.
4. Before writing "waiting on Brando", name the exact approval needed and the
   message where he asked for it. If there is none, launch. Pick and record a label,
   name or estimate yourself (Rule 57).

## Trigger Rule 9

**Size, verify and release graphics processing unit (GPU) allocations.** Before launching
an experiment on a GPU, read the Allocation Rules and Post-Experiment Cleanup sections
of the [experiment workflow](../../expt-results/references/expts-and-results.md).

1. **Start with one device.** Run or reason from a one-device baseline when practical.
   Report estimated GPU memory (VRAM), expected utilization, and estimated duration
   or that it is unknown. If the job is mostly bound by the central processing unit
   (CPU) or input/output, or has brief compute bursts, say so and suggest a smaller
   machine or a CPU-only node.
2. **Record the allocation per device and launch.** Wait for approval only when it
   costs money or needs a missing login or allocation (Hard Rule 5). The Stanford
   Network Analysis Project (SNAP) cluster is also covered by Rule 51's pre-approval. A small footprint on a shared device is fine. Avoid spreading
   low-utilization work across devices or holding them idle for long periods.
3. **Isolate and verify the run.** Set `export CUDA_VISIBLE_DEVICES=<chosen_ids>` in Bash
   before executing any Python script. Check `nvidia-smi` within a few minutes of launch.
   If utilization stays low, report it and suggest consolidation, input-pipeline fixes
   or moving the job off the GPU.
4. **Clean up on completion.** Remove orphaned processes from the run and report the
   final device state.

## Trigger Rule 55

**Prefer remote compute and use a bounded local CPU fallback when needed.**

_Trigger: Brando asks to "run", "launch", "can you run X" or "check if you can run it",
or an experiment, benchmark, judge batch or long job needs to execute._

1. Check reachable or reusable routes and hardware suitability. Prefer SNAP or another
   suitable authorized host, especially for long or heavy work. Respect cooldowns, login
   and allocation requirements. If no suitable remote route is available, run a small
   bounded central processing unit (CPU) study locally without asking, including during
   a cluster cooldown. Record host, reason, resource/time caps and software versions.
2. Apply applicable host routing and recovery rules to persistent remote jobs. On SNAP,
   use named tmux/byobu sessions (Rule 42), full access (Rule 51), and verified launch,
   progress and terminal receipts. Coordinators can run deterministic Python directly
   with equivalent bounds and receipts.
3. Verify the route and actual execution. Send repairs to the current owner of a running
   job. If the owner is gone, recover from the checkpoint and record the takeover.

Keep account and funding scopes separate. Preserve private data, one execution owner,
other users' resources, scientific settings, protocol and budgets. Local fallback
authorizes neither paid compute nor new provider charges.

## Trigger Rule 75

**Try every reachable cluster before reporting a run stuck.**

_Trigger: a run is pending, capped or failed on a cluster such as Sherlock, FarmShare,
SNAP, skampere, mercury or Delta/ACCESS, or Brando asks why it has not started._

In the same turn, without asking which host to use:

1. List idle GPUs on every reachable cluster. Match each pending job to GPU memory,
   driver and CUDA version, disk and tensor-parallel size.
2. Launch what fits on empty GPUs using free hardware only. Never trigger Duo, use
   paid cloud or application programming interface (API) spend, take a non-empty GPU
   or change a frozen protocol's analysis.
3. Log checkpoint, quantization, thinking mode, serving version and hardware/serving
   deviations in the experiment's GitHub notes. Release idle allocations when done.
4. If a launch is blocked, for example because detached execution is refused,
   report the exact blocker and provide a ready one-line launcher.

## Trigger Rule 80

**Fill free mercury GPUs with useful experiments on Brando's priority projects.**

_Trigger: launching, queueing or sizing a GPU experiment, evaluation, judge batch or
training run, or seeing free GPUs on mercury1 or mercury2._

Run `nvidia-smi` first. Use only empty GPUs and release them as soon as the job ends.
Leave every running job alone. The GPUs are 16 GB A4000s. Shard larger models across
4 to 5, or use 5 to 8 or a whole node when warranted for one sanity-checked run.
Use free hardware and log hardware and serving deviations under Rule 75.
[mercury1](../../../machine/mercury1.md) · [mercury2](../../../machine/mercury2.md)
