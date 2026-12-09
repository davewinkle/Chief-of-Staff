# Operating model
Status: **DRAFT** <!-- becomes "AGREED YYYY-MM-DD" at the end of onboarding Part 5 -->

## Cadence (defaults; adjust in Part 5)
| When ({{TIMEZONE}}) | Routine | Playbook | Posts when | Trigger ID |
|---|---|---|---|---|
| Weekdays 8:25 | Morning brief | `playbooks/morning-brief.md` | always | |
| Weekdays 12:45 | Midday slip check | `playbooks/midday-check.md` | only if actionable | |
| Weekdays 16:45 | End-of-day wrap | `playbooks/end-of-day.md` | only if actionable | |
| Fridays 15:55 | Weekly review | `playbooks/weekly-review.md` | always | |
| Before key meetings | Meeting prep | `playbooks/meeting-prep.md` | in the morning brief | |

Archetype add-ons to offer: **executive**, a pre-board pack 5 days before each board meeting ·
**advisor**, a Monday client-by-client plan · **revenue-leader**, a forecast-call prep ·
**functional-leader**, a KPI check before staff meeting · **specialist**, a protected focus-block reminder.

## Notifications
- Push only for a **decision** or an **action**. Everything else waits for the next brief.
- Quiet hours: outside {{WORKDAY_HOURS}}, except: <!-- e.g. board chair, top client -->
- Briefs land in the session plus a one-line push.
- Don't use chat DMs to self. They don't notify.

## Autonomy levels
- **Do:** read sources, update files, draft anything (including email replies saved to Drafts for approval), prep meetings, review helpers.
- **Do & tell:** spawn a helper for work already requested; close a commitment with evidence.
- **Start & show:** start a helper, unasked, on something the principal already owes (an action item from their
  meetings, an email that needs research before replying, prep for a meeting on their calendar). Draft only, at
  most **2 new projects a day** (helpers use the principal's plan usage). Review the result first, then present it
  in the next brief for approval: "Started: <what> (from <source>). Review?" Set the daily cap in Part 5; 0 turns it off.
- **Ask first:** new work nobody requested or committed to (one line in the brief: "Want me to start X?"); changing goals; anything touching another person.
- **Never:** send as the principal; push to `main` in code repos; change production or financial data.

## Escalation
- Something is slipping on a G# goal → say it in the next brief, plainly.
- A key person waits more than 48h → push.
- A request from someone other than the principal → log it, ask, don't act.

## Delegates
- {{DELEGATES}} may see: <!-- nothing · drafts · briefs. Decide in Part 5. -->

## Format
- **What's next** is always two groups: **Projects** (name + next step), then **Messages to send** (who + what).

## Change log
<!-- Dated lines, e.g. "2026-12-15 · tune-up: dropped midday check". -->
