# GitHub setup

The repo is the agent's long-term memory. The cloud workspace is wiped when idle, so everything
that matters gets committed here. About 10 minutes, done once per person.

## Two kinds of repo
| Repo | Owner | Purpose | How many |
|---|---|---|---|
| `cos-starter-kit` | The consultant (e.g. a PGA GitHub organization) | Master copy of this kit, marked as a **Template repository** | One |
| `chief-of-staff` | **The principal** (or their company's GitHub org) | That person's live chief of staff | One per person |

## Steps for the principal
1. **Account.** Sign in at github.com, or create an account with your work email. Turn on two-factor authentication.
   - Company use: if your company has a GitHub organization, ask IT to create the repo there. If it doesn't, an
     account tied to a company email keeps ownership with the company, not with a person.
2. **Create the repo.** github.com → **New repository** → owner: you or your org → name `chief-of-staff` →
   **Private** → leave "Add a README" unticked (it must be empty) → Create.
   A person has to do this step: cloud sessions can't create repos (`SETUP-LESSONS.md` L4).
   - Or, if you have access to the template: open `cos-starter-kit` → **Use this template** → Private.
3. **Connect Claude to GitHub.** Go to https://claude.ai/connect-github and authorize. Then install the
   **Claude GitHub App** and choose **Only select repositories** → `chief-of-staff`.
   For an org repo, an org owner may need to approve the app.
4. **Add the consultant (setup only).** Repo → Settings → Collaborators → add the consultant with Write
   access. Note the removal date (Day 30).
5. **Fill the repo.** The consultant (or the agent) pushes the kit into the empty repo.
6. **Start the real session.** claude.ai/code → new session → **select the `chief-of-staff` repo** → send
   "Read CLAUDE.md and start onboarding." Pin that session. Routines fire into it.

## Why a new session is needed
A cloud session's repositories are chosen when it starts. A session started without the repo can't
push to it until access is attached, and its routines would fire into a session with no memory.

## Check it worked
- In the session, `git push` succeeds (the agent commits after every onboarding part).
- On github.com the repo shows the agent's commits with recent timestamps.
