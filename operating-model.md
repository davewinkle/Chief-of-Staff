# Operating model
Status: **DRAFT** <!-- becomes "AGREED YYYY-MM-DD" at the end of onboarding Part 5 -->

## Cadence (defaults; adjust in Part 5)
| When ({{TIMEZONE}}) | Routine | Playbook | Posts when | Trigger ID |
|---|---|---|---|---|
| **Daily 7:30** (weekends too) | Morning brief (work only; weekends only if actionable) | `playbooks/morning-brief.md` | always | scheduled task "Max morning brief" (fires 7:14 so it lands by 7:30) |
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
- **Do:** read sources, update files, draft anything, prep meetings, review helpers.
- **Do & tell:** spawn a helper for work already requested; close a commitment with evidence.
- **Ask first:** new work nobody requested; changing goals; anything touching another person.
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
- 2026-11-28 · Gratitude, weather and news moved to Dave's personal assistant. Max's brief is work-only.
- 2026-11-28 · Dave: morning brief daily at 7:30 with gratitude, weather, top 5 news, calendar, email drafts. Started before onboarding Part 6, at Dave's request.
<!-- Dated lines, e.g. "2026-12-15 · tune-up: dropped midday check". -->
