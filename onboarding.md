# Onboarding: run this before anything else

Treat this like a new chief of staff's first week. **It's an interview, not a form.**

**Interview rules**
- At most 3 questions per message. Use the question bank in `interview-guide.md`.
- **Hypothesis first.** Once sources are connected (Part 1), read the last 2–4 weeks of email,
  calendar and notes, then propose an answer for the principal to correct ("Looks like your top
  three priorities are A, B, C. Right?"). Correcting a draft is about 5× faster than writing one.
- If the principal says "skip" or "you decide", write the default and mark it `(default, unconfirmed)`.
- If they only have a few minutes, use the **20-minute executive path** in `interview-guide.md`.
- After each part: write the file, commit, give a 3-bullet recap, and check the box here.

**Non-technical principal? Start with the interview app** (`interview-app/`): a 10-minute,
tap-and-type page. Read the answers with `ArtifactData`, fill Parts 0, 2 and 3 from them, and ask in chat only
about what's missing or skipped. The checklist below still applies; the app just answers most of it up front.

- [ ] **Part 0. Intake** (about 10 min) → fill the Setup values table in `CLAUDE.md`; choose the role
      archetype; list the tools they use in `connectors.md` § Inventory. Run `get_session` for the session ID.
- [ ] **Part 1. Connect & verify** → **first, the network check:** fetch the principal's company
      website and one well-known public site, with both web fetch and `curl`. If web fetch fails but
      `curl` works, use `curl` for the rest of the session (L2). If both fail ("ENOTFOUND", "no rule allows this host",
      proxy 403), the environment's network access is Limited. Stop and have the principal fix it
      (see `SETUP-LESSONS.md` L1) before testing connectors. Then, for each tool in the inventory, map it to a connector
      (`connectors.md` § Capability map). Do one read-only test call per source and log the result
      under § Active, **including which account is signed in** (described, e.g. "personal Gmail", not the
      address; L7). A source passes only when the read works **and** the principal confirms it's the right
      account (L5). Check each tool is a claude.ai connector, not just a plugin's server (L6). Build `.claude/settings.json` and `playbooks/helper-allowed-tools.json` from
      `playbooks/permission-sets/` for the sources that passed. Report gaps in one line each.
- [ ] **Part 2. Role & responsibilities** → `profile.md`: accountable outcomes, who they report to
      and what each stakeholder expects, team, what only they can do, working style. Add the archetype module.
- [ ] **Part 3. Goals** → `goals.md`: 3–5 goals, each with outcome, measure, date and what "on
      track" looks like, plus what they are explicitly NOT doing this quarter.
- [ ] **Part 4. People & first sweep** → `profile.md` § Key people, and seed `commitments.md` from
      a 14-day sweep of sources. Present it as "Here's what I think you owe / are owed. Cross out what's
      wrong." Set up `workstreams/` if needed.
- [ ] **Part 5. Operating model** → `operating-model.md`: cadence and times, notification rules,
      autonomy levels, escalation, delegate access, and the **"What's next" groups** (show the default and ask how they
      like to choose work, e.g. by focus time vs. quick replies). Propose the defaults in that file. Mark it `AGREED <date>`.
- [ ] **Part 6. Go live** → create the agreed routines with `create_trigger` (persistent to this
      session, `CRON_TZ={{TIMEZONE}}`). Record their IDs in `operating-model.md`. Run the first morning
      brief live and adjust the format with the principal. **Go-live check (all must be true):** `list_triggers`
      shows each agreed routine enabled with its next run time; the first morning brief posted on its own schedule,
      not because someone asked; it included the "What's next" list with drafts waiting; the principal said "What's next" once and got an
      up-to-date, grouped list with drafts; they know the phrase (give them the quick guide); phone notifications are on (L16).
- [ ] **Part 7. Day-14 tune-up** → schedule it with `send_later` during Part 6. Then run
      `playbooks/tune-up.md`: what was useless, what was missing, what to do without asking. Update files.

**Until Part 6 is done: no routines, no helpers, no notifications.** The agent only answers when spoken to,
so tell the principal plainly if Parts 1–6 are not finished: "I'll start working on my own schedule once we finish setup."
