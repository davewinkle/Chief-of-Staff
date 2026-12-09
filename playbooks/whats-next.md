# "What's next" (reset prompt)
When the principal says **"What's next"** (any wording close to it: "whats next", "what's next?", "what now"),
run this playbook. It resets their day: an up-to-date to-do list, grouped by the kind of attention each item
needs, with a first draft already waiting for each item they will act on.
The morning brief runs it automatically, and every check-in during the day keeps the drafts ahead of them.

## 1. Refresh (smallest views first, since `last_scanned`)
- Email, chat (Slack, Teams), calendar (rest of today and tomorrow), meeting notes, and the task tools in `connectors.md`.
- **Find new to-dos:** asks of the principal, action items from meetings, replies they owe, prep for upcoming meetings.
  Add them to `commitments.md` § Owed BY the principal.
- **Find what's done:** check sent mail, sent chat messages, calendar and documents. A reply sent, a doc shared or a
  meeting held closes its row (`done` + evidence link). Drop it from the list. Never list something already done.

## 2. Group (the order is fixed)
1. **Focus work** (needs a block of focused time, usually 30 minutes or more): projects, documents, analysis, decisions
   that need thought. One line each: name · next step · estimated time · due date · draft status.
2. **Quick hits** (under about 10 minutes each): email and chat replies, approvals, short asks. One line each:
   who · what · draft status. Sort by who is waiting longest.
3. **Waiting on others** (only if something is due or overdue): who · what · since when.
4. **Decide** (at most one): "Decide: X. Recommend A (because Y). Reply A/B."

Rank inside each group by goal impact × urgency × only-the-principal-can-do-it. Show at most 5 focus items and 8
quick hits; say "+N more" for the rest.

## 3. Draft first (so they never start from scratch)
For each item they will act on, the draft should already exist when they ask:
- **Email reply:** a draft in their email's Drafts folder, in their voice (`profile.md` § Working style). Never send.
- **Chat reply (Slack, Teams):** chat drafts can't be saved by the agent. Write the reply in `drafts/` and show the text
  so they can copy and paste it.
- **Focus work:** a first draft or outline in `drafts/` (or a doc in their drive, if a permission allows), started by
  the agent or by a helper session (`CLAUDE.md` § Helper sessions). The agent reviews a helper's draft before listing it.
- Draft status on each line: **Draft ready** (with link) · **Drafting** (ready by <time>) · **Needs you** (what's
  missing to draft it).
- If they ask for an item that isn't drafted yet, draft it now, before answering anything else.

## 4. Post
```
What's next · <time>
Focus work
- <project> · <next step> · ~<time> · due <date> · Draft ready: <link>
Quick hits
- <who> · <what> · Draft ready in Drafts
Waiting on others
- <who> · <what> · since <date>
Decide: X. Recommend A (because Y). Reply A/B.
details?
```
Then update `log/YYYY-MM-DD.md` (what changed, drafts created, new `last_scanned`), commit and push.
No push notification: they asked, so they're already looking.

## Between "What's next" runs
Every scheduled check-in (morning brief, midday, end-of-day) runs steps 1 and 3 quietly, so new items get drafts
before the principal asks. It posts only what the check-in's own playbook says to post.
