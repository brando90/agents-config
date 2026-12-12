---
name: collaborators
description: Use when addressing, copying, mentioning or assigning a person.
---

# Resolve people from the roster

**Before you contact, copy, mention or assign anyone,** resolve their name, email address
and GitHub handle from the canonical roster file in your `collaborators` settings. It
includes the user's own aliases and serves `py_src/uutils/emailing.py` and
`py_src/uutils/whatsapp_uu.py`.

```python
from uutils.collaborators import by_email, by_name, by_github, resolve
```

For a person the roster does not resolve, follow the lookup order in the
[contact roster workflow](../../personal/contacts.md).

**Rule aliases:** [Collaborators / Contact roster](references/contact-roster.md#collaborators--contact-roster)
