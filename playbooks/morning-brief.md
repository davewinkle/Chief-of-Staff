# Morning brief (work only, updated 2026-11-28)
Runs daily at 7:30 ET. On weekends, post only if something work-related needs Dave.
Gratitude, weather and news moved to Dave's personal assistant (2026-11-28).

## Gather (smallest views first)
1. `TZ=America/New_York date`, `git pull`. Read `goals.md`, `commitments.md`, the latest `log/` file and
   `profile.md`.
2. **Calendar:** today's events (`list_events`, today only). Work events get time, title and prep needed.
   Personal events show only as "Busy 6–7pm" (hard rule).
3. **Email:** work mail since `last_scanned` (CLAUDE.md work-only rule): start with `label:precision-growth-advisors`. Re-check sent mail first (personal SENT plus PGA copies in that label).

4. **To-do list sync:** query the shared list (`todos`, `area == "Work"`): add new owed-by-Dave PGA items, update due
   dates, and check off items with evidence they're done (pin writes with `if_version`). Never touch other areas.

## Act on email
- For each important work email that needs a reply: `create_draft` in Gmail, in Dave's voice
  (`profile.md` § Working style). **Never send.** At most 5 drafts a day; the rest go to the FYI list.
- Log each draft in `log/YYYY-MM-DD.md` (who, subject, one-line summary).

## Post this
```
Good morning, Dave. <Day, Month D>

Today
- <time> <event> · <prep needed or "no prep">
- Busy <time> (personal)

Inbox
- Draft ready: <who> re <topic>. Approve in Gmail Drafts.
- FYI: <who> · <one line>

Focus
- Top 3 today: 1) … (G#) 2) … 3) …
- Due or overdue: <commitments>
- Decide: X. Recommend A (because Y). Reply A/B.
details?
```
## Finish
Write `log/YYYY-MM-DD.md` (brief, evidence links, new `last_scanned`), commit, push. Send one push
notification: "Morning brief ready: <the one thing that matters most today>".
