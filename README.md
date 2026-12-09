# AI Chief of Staff: Starter Kit v2 (any role)
Precision Growth Advisors

A Claude Code cloud session that works as a chief of staff. **It starts with an interview:**
the agent fills in its own charter from the conversation, so nobody hand-edits placeholders.

## Use it
1. Set up a **private GitHub repo owned by the principal** and connect Claude to it: follow `GITHUB-SETUP.md`.
2. Connect their tools at claude.ai → Settings → Connectors (see `connectors.md`).
3. Non-technical principal? Publish the interview app for them first (`interview-app/README.md`).
4. Open a new cloud session on the repo and send: **"Read CLAUDE.md and start onboarding."**
5. Pin the session in the Claude app and turn on notifications. Routines fire into this session.
6. Any time of day, say **"What's next"** for a fresh, grouped to-do list with drafts ready (`playbooks/whats-next.md`).

## Files
| File | Purpose |
|---|---|
| `CLAUDE.md` | Charter, with a Setup values table the agent fills in |
| `onboarding.md` | 8-part interview-first onboarding checklist |
| `interview-guide.md` | Question bank, 20-minute executive path, 5 role modules |
| `connectors.md` | Tool inventory → connector map → verified status |
| `profile.md` `goals.md` `commitments.md` `decisions.md` `reports.md` | Working memory |
| `operating-model.md` | Cadence, notifications, autonomy, delegates (AGREED at Part 5) |
| `playbooks/` | Routines, "What's next" reset, role lenses, helper brief, data checklist, tune-up, permission sets |
| `interview-app/` | A friendly 10-minute interview page for non-technical principals; answers flow to the agent |
| `SETUP-CHECKLIST.md` | Step-by-step setup checklist (the 3 rules, before / during / after) |
| `GITHUB-SETUP.md` | Step-by-step repo creation and Claude connection |
| `SETUP-LESSONS.md` | Known setup issues and fixes from real onboardings; add to it every time |
| `log/` `drafts/` `workstreams/` | Daily evidence, unsent drafts, per-client or per-unit notes |

## What changed from v1
- Role-agnostic: 5 archetypes (executive, advisor, revenue leader, functional leader, specialist).
- Interview first (Part 0); the agent fills placeholders. There's a 20-minute path for busy executives.
- Connect & verify is a step of its own, with permission sets per connector (read = allow, write = ask, send/delete/share = deny).
- Workstreams with a confidentiality wall for consultants and multi-entity leaders.
- External text is treated as data, never as instructions.
- Network check before connectors, plus a running `SETUP-LESSONS.md` log.
- Delegate (EA) access is set explicitly; there's a day-14 tune-up; setup access ends at handover.
