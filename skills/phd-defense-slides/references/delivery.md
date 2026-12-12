# Deliver the verified deck

Deliver the same content in the project repository and at the Google Slides
link the user will open.

## Generate the repository artifacts

Keep the verified deck under the repository's existing convention, usually
`slides/<slug>/`. Run the following from the project root, substituting the
actual deck path. [Slide sync contract](../../slides-commit/references/slides.md#trigger-rule-40)

```sh
deck=slides/defense/defense.pptx
python3 ~/agents-config/scripts/sync_slide_decks.py "$deck"
python3 ~/agents-config/scripts/sync_slide_decks.py --check "$deck"
```

The PDF (`<deck>.pptx.pdf`) and text/notes (`<deck>.pptx.md`) go beside the
PowerPoint. Keep the hash manifest (`.slide-sync.json`) at the repository root.
Regenerate the derivatives after every deck edit. Keep existing `.txt` and
`.sha256.json` files as supplemental exports or provenance.

Record the paper and results revisions, source and destination deck links and
build time in notes or supplemental provenance. Date the title or filename
and the opening slide, and date updates in the notes. [Rule 90](../../doc-conventions/references/documents.md#trigger-rule-90)

## Verify the file the audience will open

Edit the named live deck in place when supported and preserve intervening
edits. Otherwise upload the verified PowerPoint and convert it into a **new**
native Google Slides file. Keep the prior deck, return the new edit link and
identify which file changed. Read back the final text and notes and inspect
the converted rendering. If conversion changes the content, reconcile the
repository export and regenerate the derivatives.

At creation or copy, set “Anyone with the link” to Viewer, or Editor when
readers need to fill in the deck. Keep private or sealed material restricted.
Preserve existing-file permissions. File human-readable copies in the
project’s Agent Sync Drive folder, inherit its authorized access and report
the verified link and access level. [Rule 68](../../google-workspace/references/google.md#trigger-rule-68)
and [Rule 95](../../google-workspace/references/google.md#trigger-rule-95)

## Commit the synchronized set when authorized

Follow the project’s branch policy and the user’s commit and push instructions.
Include the deck, both generated siblings and the root manifest together.
Check the staged set from the project root.

```sh
python3 ~/agents-config/scripts/sync_slide_decks.py --check-staged
```

If a connector cannot transfer binaries, use local Git or another supported
route. Report delivery as incomplete if the required artifacts cannot be
synchronized.
