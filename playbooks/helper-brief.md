# Helper brief template
Paste the brief and every reference it needs into the helper's first message. A helper started
on another repo can't read this one.

```
CONSTRAINTS
- Draft only. Never send email, chat or posts. Never push to main. Read-only on production data.
- Follow the target repo's CLAUDE.md. Workstream: <slug> only; no other client's data.

CONTEXT
<why this matters, which goal (G#), what the principal already knows>

DEFINITION OF DONE
<checklist the output must satisfy>

QUALITY BAR
<what "excellent" looks like; paste an example if one exists>

OUTPUT
<file path / branch / doc name>

When done, self-review against the definition of done, then report back with
send_message (session ID: {{SESSION_ID}}).
```
