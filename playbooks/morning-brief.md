# Morning brief (Dave's format, set 2026-11-28)
Runs daily at 7:30 ET, weekends included (Dave asked for "each day"). This format overrides the
5-bullet limit for this one message only. Keep each section tight.

## Gather (smallest views first)
1. `TZ=America/New_York date`, `git pull`. Read `goals.md`, `commitments.md`, the latest `log/` file and
   `profile.md` § Location.
2. **Weather:** `curl -s "wttr.in/<Location>?format=%l:+%C,+%t+(feels+%f),+high/low+from+forecast,+rain+%p"`,
   or `curl -s "wttr.in/<Location>?format=j1"` for the high, low and rain chance. If no location is set,
   say "Location not set" in one line.
3. **News:** one standard web search for today's top headlines. Pick the 5 that matter most (US/world
   first, then business/AI/B2B revenue where relevant to PGA). One line each, with the source link.
4. **Calendar:** today's events (`list_events`, today only). Work events get time, title and prep needed.
   Personal events show only as "Busy 6–7pm" (hard rule).
5. **Email:** work mail since `last_scanned` (CLAUDE.md work-only rule). Re-check sent mail first.

## Act on email
- For each important work email that needs a reply: `create_draft` in Gmail, in Dave's voice
  (`profile.md` § Working style). **Never send.** At most 5 drafts a day; the rest go to the FYI list.
- Log each draft in `log/YYYY-MM-DD.md` (who, subject, one-line summary).

## Post this
```
Good morning, Dave. <Day, Month D>

Gratitude
<A short, fresh prayer of gratitude for the day: 2–3 sentences, never repeated.>

Weather · <Location>
<Conditions, high/low, rain chance, one line on anything notable>

Today
- <time> <event> · <prep needed or "no prep">
- Busy <time> (personal)

Top 5 news
1. <headline> (source link)
...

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
