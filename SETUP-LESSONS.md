# Setup lessons (known issues and fixes)
A running log of problems found during real onboardings, so the next setup avoids them. When one
comes up, add it here and fold the fix into `onboarding.md`, `connectors.md` or the runbook.

| # | Symptom | Cause | Fix | Prevented by |
|---|---|---|---|---|
| L1 | Agent can't open websites ("ENOTFOUND", "no rule allows this host"). Some connectors show "failed to connect · proxy 403". | Cloud environments default to **Limited** network access: package registries only, plus an empty allowed-domains list. The environment's description can still say "trusted", so don't rely on it. | Principal (or IT) sets Network access in the environment's settings (cloud environment menu in the session title bar → Edit). Either choose broader access, or add exact domains under Allowed domains and leave "Allow package managers" ticked. Then start a new session if a connector still fails. Docs: https://code.claude.com/docs/en/cloud-environments#network-access | Pre-flight network decision + Part 1 network check |
| L2 | Network is allowed and `curl` works, but the agent's built-in web fetch still fails ("ENOTFOUND"). | The fetch tool can keep the session's old network rules after a mid-session change. | Fall back to `curl -sSL <url>` in Bash and parse the HTML. Or start a new session, which picks up the new rules everywhere. | Part 1 network check tests both web fetch and `curl` |
| L3 | `git push` or `gh` fails ("token invalid", "repository not found"); the agent can't save its memory. | GitHub isn't connected to Claude, the Claude GitHub App isn't installed on the repo, or the session was started without the repo selected. | Connect at claude.ai/connect-github, install the app on the repo, then start a new session with the repo selected. | `GITHUB-SETUP.md` done in pre-flight, before Day 1 |
| L4 | Agent tries to create the GitHub repo and gets "HTTP 403 · sessions are bound to their configured repositories". | Cloud sessions can only work inside repos that already exist and are attached; they can't create new ones. | The principal creates the empty private repo on github.com (30 sec), then the agent attaches it and pushes. | `GITHUB-SETUP.md` step 2 is done by a person, never delegated to the agent |

## Network decision guide (pre-flight)
| Principal does… | Recommended access | Why |
|---|---|---|
| Research-heavy work (advisor, executive, revenue leader) | **Broad / full internet** | Briefs and prep need company sites, news and prospect pages |
| Regulated or security-sensitive org | **Limited + allowed domains** | IT controls the list: own company site, key customers, industry sources, connector hosts |
| Code-only helper work | **Limited** (default) | Package registries are enough |
