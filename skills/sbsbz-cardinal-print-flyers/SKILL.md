---
name: sbsbz-cardinal-print-flyers
description: Use when Brando asks to print club flyers, posters or handouts for Stanford Bachata Sensual & Brazilian Zouk (SBSBZ) on Cardinal Print, including “print again.”
---

<a id="skill-print-sbsbz-flyers-on-cardinal-print"></a>

# Print the club flyers on Cardinal Print

<a id="brandos-standing-preferences"></a>

On Brando’s Mac, “print” authorizes submitting the job and its cost. Use 25
color, one-sided, US Letter copies of each current design unless he specifies
another quantity. A reprint is a fresh submission even if earlier jobs are
waiting. Tell him about those jobs so he can choose which to release. The
printing request covers no email, social post or WhatsApp message.

<a id="procedure"></a>

## Find the latest approved designs

Work in `~/sbsbz`. Check the `DISPATCH-REPORT.md` in newer
`events/*print*/assets/` or `events/*flyer*/` event trees for the latest set
Brando or the last print task approved. For example, the approved set in
`events/10-09-2026-three-flyer-print/assets/` contained these three files.

- `A-Campus-Casual-Bachata-and-Zouk-10-09-2026.pdf`
- `B-Your-First-Class-Bachata-and-Zouk-10-09-2026.pdf`
- `C-Just-Come-Dance-Bachata-and-Zouk-10-09-2026.pdf`

Confirm that each PDF is one Letter page. Remove panels for past events.
Check each flyer with `pdftotext FILE - | grep -i zouk`. Always include
Brazilian Zouk, using “Schedule tentative - stay tuned” when the schedule is
unconfirmed. Never invent a day, time, room or instructor. Inspect the matching
PNG preview if the flyer changed. If it needs edits, rebuild it with the
event folder's `build_flyers.py` and inspect the rendered page.

Previous receipts are under `events/*/private/print-receipt*.json`. Check
recent local job history with `lpstat -W completed -o CardinalPrint | head`.

## Preview the jobs and submit

Use the bundled [print script](scripts/print_flyers.sh). Managed copies under
`~/.claude/skills/` and `~/.codex/skills/` also work. This example uses the
three dated designs above. Substitute the verified event, approved files and
requested quantity.

```bash
script="$HOME/agents-config/skills/sbsbz-cardinal-print-flyers/scripts/print_flyers.sh"
event="$HOME/sbsbz/events/10-09-2026-three-flyer-print"
files=("$event"/assets/A-*.pdf "$event"/assets/B-*.pdf "$event"/assets/C-*.pdf)
receipt="$event/private/print-receipt-$(date +%Y%m%d-%H%M%S).json"

"$script" --dry-run "${files[@]}"
"$script" --copies 25 --receipt "$receipt" "${files[@]}"
```

Inspect the dry run before submitting. The installed driver defaults to
monochrome and duplex. The script supplies all these options.
`-o media=Letter -o sides=one-sided -o CNColorMode=color -o ColorModel=RGB -o CNDuplex=None -o fit-to-page`.

## Verify acceptance and handle a cancelled job

The script waits for the jobs to leave the local queue. Check the returned
copies, sides and color for each job. A successful exit and `VERIFIED` mean
all jobs completed in color with no matching lines in the CUPS (Common Unix
Printing System) error log. Use `"$script" --verify JOBID ...` to check again.

If a job was cancelled with `popup - failed to obtain popup information`,
Stanford's sign-in popup failed to answer. Resubmit **that file once**. If
the retry fails, report it. The fallback is [Cardinal Print Center](https://cardinalprintcenter.stanford.edu),
where the uploader sets color, one-sided printing and copies.

<a id="releasing-the-jobs-tell-brando"></a>

## Give Brando the release instructions

Keep receipts and job attributes private in the event folder’s `private/`
directory, outside public Git. Report each job number, design and copies,
the color and one-sided settings, and earlier jobs still waiting. Say which
jobs Stanford’s server accepted. Physical printing can only be confirmed at
release.

At any Cardinal Print device, scan a Stanford ID, use Mobile Key or sign in
with a SUNet ID. Jobs expire after 48 hours. [Student instructions](https://uit.stanford.edu/service/cardinal-print/students)
and [Cardinal Print FAQ](https://uit.stanford.edu/service/cardinal-print/faq)

<a id="copy-paste-prompt-claude-codex-or-chatgpt-agent-on-brandos-mac"></a>

## Hand off the task on another local client

Use the [standalone prompt](references/mac-prompt.md) when starting a fresh
client session on Brando's Mac. The installed skill directories link to this
canonical agents-config skill. When the procedure changes, update the Drive
guide in the club’s shared Marketing folder, [Agent skills and prompts](https://drive.google.com/drive/folders/1U3EmA7i5W0O1hrDmYw37QiYi9aDxEG05).

[Canonical skill on GitHub](https://github.com/brando90/agents-config/blob/main/skills/sbsbz-cardinal-print-flyers/SKILL.md)
