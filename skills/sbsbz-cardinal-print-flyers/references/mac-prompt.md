# Print from a fresh session on Brando’s Mac

Paste this prompt into Claude, Codex or the ChatGPT desktop agent. It includes the manual fallback for a Mac without the installed skill.

> Print the current Stanford Bachata Sensual & Brazilian Zouk (SBSBZ) flyers on Stanford Cardinal Print. Brando approves the print job and its cost; do not ask again. Default: 25 copies of each current design, color, one-sided, US Letter. Read `~/agents-config/skills/sbsbz-cardinal-print-flyers/SKILL.md`; use `~/sbsbz` as the work repository and follow it. If that file is missing, use the newest one-page Letter PDFs under `~/sbsbz/events/*print*/assets/` (as of 10-09-2026: the A Campus Casual, B Your First Class and C Just Come Dance designs). Make sure Brazilian Zouk appears on each flyer, marked "Schedule tentative - stay tuned" if no schedule is confirmed, and never invent Zouk times. Submit each PDF with `lp -d CardinalPrint -n 25 -o media=Letter -o sides=one-sided -o CNColorMode=color -o ColorModel=RGB -o CNDuplex=None -o fit-to-page FILE.pdf`; the driver defaults to black-and-white duplex, so keep every option. Then confirm each job left the local queue with state "completed", in color, and with no `[Job N]` lines in `/var/log/cups/error_log`. Resubmit a file once if its job was cancelled with "failed to obtain popup information". Save a private receipt in the event folder's `private/` directory and do not commit it. Do not send emails, social posts or WhatsApp messages. Report the job numbers, designs and copies, any earlier jobs still waiting, and that jobs are released at any Cardinal Print device with a Stanford ID, Mobile Key or SUNet login within 48 hours. No external rules file exists for this prompt; everything you need is above.


## Recognize two earlier jobs

On 10-09-2026, the 13:31 batch was still queued when Brando asked for the
flyers to be printed again. His reply, “Again duh”, confirmed that a waiting
batch was no reason to decline the reprint. On 10-08-2026, job 856 was
cancelled because the sign-in popup did not answer. That cancellation is
the case for a single retry of the affected file.
