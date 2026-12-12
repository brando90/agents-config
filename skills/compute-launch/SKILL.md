---
name: compute-launch
description: Use when launching GPU or other compute work, compute is blocked or queued, or allocated hardware needs cleanup.
---

# Launch compute, then release it

1. **Before launching an experiment on a GPU,** read the Allocation Rules and Post-Experiment Cleanup sections of the [experiment workflow](../../workflows/expts-and-results.md). Run or reason from a one-device baseline when practical, then report estimated GPU memory, expected utilization and estimated duration (or that it is unknown). When the job is CPU-bound, I/O-bound or computes in brief bursts, say so and suggest a smaller machine or a CPU-only node.
2. **Before the run starts,** show the allocation per device and wait for approval. On the cluster in your `compute-launch` settings, record the plan in the checkpoint and proceed under [Rule 51](../worker-dispatch/references/dispatch.md#trigger-rule-51)'s pre-approval. A small footprint on a shared device is fine; do not spread low-utilization work across devices or hold devices idle for long.
3. **When launching,** run `export CUDA_VISIBLE_DEVICES=<chosen_ids>` in Bash before any Python script. Check `nvidia-smi` within a few minutes; if utilization stays low, report it and suggest consolidation, input-pipeline fixes or moving the job off the GPU.
4. **When asked to run or launch something, or an experiment, benchmark, judge batch or long job must execute,** check the reachable or reusable routes and the hardware's suitability, and prefer a suitable authorized remote host, especially for long or heavy work. Respect cooldowns, login and allocation requirements. With no suitable remote route, run a small bounded CPU study locally without asking, even during a cluster cooldown, and record host, reason, resource and time caps and software versions. A local fallback authorizes neither paid compute nor new provider charges.
5. **For a persistent remote job,** use named tmux or byobu sessions ([Rule 42](../worker-dispatch/references/dispatch.md#trigger-rule-42)), full access (Rule 51) and verified launch, progress and terminal receipts; a coordinator may run deterministic Python directly with equivalent bounds and receipts. Verify the route and the actual execution. Send repairs to the current owner of a running job; if the owner is gone, recover from the checkpoint and record the takeover.
6. **When a run is pending, capped or failed on a cluster, or you are asked why it has not started,** do this in the same turn without asking which host to use: list idle GPUs on every reachable cluster in your settings, match each pending job to GPU memory, driver and CUDA version, disk and tensor-parallel size, and launch what fits on empty GPUs using free hardware only. Log checkpoint, quantization, thinking mode, serving version and hardware or serving deviations in the experiment's GitHub notes. If a launch is blocked (for example, detached execution is refused), report the exact blocker and give a ready one-line launcher.
7. **When launching, queueing or sizing a GPU job, or seeing free GPUs on the free-GPU hosts in your settings,** run `nvidia-smi` first and use only empty GPUs. Leave every running job alone. Shard larger models across 4 to 5 GPUs (16 GB A4000s on those hosts), or use 5 to 8 or a whole node when warranted for one sanity-checked run, and log hardware and serving deviations under [Rule 75](references/compute.md#trigger-rule-75).
8. **When a run ends,** remove its orphaned processes, release idle allocations as soon as the job ends and report the final device state.

## Rules of engagement

- **Authorized:** free hardware on every reachable cluster, a bounded local CPU study when no remote route fits, and the allocation plan on the settings cluster under Rule 51's pre-approval.
- **Ask only when:** a GPU allocation is not covered by that pre-approval (show it per device and wait). Never trigger Duo, use paid cloud or API spend, take a non-empty GPU or change a frozen protocol's analysis.
- **Ends when:** `nvidia-smi` confirms the job runs where planned (or the exact blocker and a one-line launcher are reported) and idle hardware is released. Keep account and funding scopes separate, and preserve private data, one execution owner, other users' resources, scientific settings, protocol and budgets.

**Rule aliases:** [Trigger Rule 9](references/compute.md#trigger-rule-9), [Trigger Rule 55](references/compute.md#trigger-rule-55), [Trigger Rule 75](references/compute.md#trigger-rule-75), [Trigger Rule 80](references/compute.md#trigger-rule-80)
