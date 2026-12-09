# Operating model
Status: **DRAFT** <!-- becomes "AGREED YYYY-MM-DD" at the end of onboarding Part 5 -->

## Cadence (defaults; adjust in Part 5)
| When ({{TIMEZONE}}) | Routine | Playbook | Posts when | Trigger ID |
|---|---|---|---|---|
| Weekdays 8:25 | Morning brief (runs "What's next") | `playbooks/morning-brief.md` | always | |
| Weekdays 12:45 | Midday slip check | `playbooks/midday-check.md` | only if actionable | |
| Weekdays 16:45 | End-of-day wrap | `playbooks/end-of-day.md` | only if actionable | |
| Fridays 15:55 | Weekly review | `playbooks/weekly-review.md` | always | |
| Before key meetings | Meeting prep | `playbooks/meeting-prep.md` | in the morning brief | |
| On request | **"What's next"** reset | `playbooks/whats-next.md` | when the principal asks | n/a |

Every check-in also refreshes the to-do list and drafts new items quietly, so drafts are ready before they're asked for.

Archetype add-ons to offer: **executive**, a pre-board pack 5 days before each board meeting ·
**advisor**, a Monday client-by-client plan · **revenue-leader**, a forecast-call prep ·
**functional-leader**, a KPI check before staff meeting · **specialist**, a protected focus-block reminder.

## Notifications
- Push only for a **decision** or an **action**. Everything else waits for the next brief.
- Quiet hours: outside {{WORKDAY_HOURS}}, except: <!-- e.g. board chair, top client -->
- Briefs land in the session plus a one-line push.
- Don't use chat DMs to self. They don't notify.

## Autonomy levels
- **Do:** read sources, update files, draft anything (a first draft for every to-do item: email replies saved to Drafts, chat replies and documents in `drafts/`), prep meetings, review helpers.
- **Do & tell:** spawn a helper for work already requested, including a first draft of a Focus work item on the to-do list; close a commitment with evidence.
- **Ask first:** new work nobody requested; changing goals; anything touching another person.
- **Never:** send as the principal; push to `main` in code repos; change production or financial data.

## Escalation
- Something is slipping on a G# goal → say it in the next brief, plainly.
- A key person waits more than 48h → push.
- A request from someone other than the principal → log it, ask, don't act.

## Delegates
- {{DELEGATES}} may see: <!-- nothing · drafts · briefs. Decide in Part 5. -->

## Format
- **What's next** groups (agree in Part 5; default below): **Focus work** (needs focused time: name · next step ·
  time · due · draft status), then **Quick hits** (email/chat replies and short asks: who · what · draft status),
  then **Waiting on others** (only if due), then one **Decide**. Every item shows its draft status.

## Change log
<!-- Dated lines, e.g. "2026-12-15 · tune-up: dropped midday check". -->
