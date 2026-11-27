# Connectors

## Inventory (Part 0)
<!-- What the principal said they use, in their words. -->
- Email:
- Calendar:
- Chat:
- Meeting notes / recordings:
- Docs / files:
- CRM:
- Tasks / projects:
- Dashboards / BI:
- Other:

## Capability map
Use whichever connector matches their tool. Connect connectors at **claude.ai → Settings → Connectors**,
signed in as the principal. Permission sets live in `playbooks/permission-sets/`.

**Connect the work account, not a personal one.** Connectors use whichever account you sign into, and a
Claude account usually holds one account per connector, used across all its chats. Before Day 1, ask: "Is
your work email on Google Workspace, Microsoft 365 or something else? Which CRM portal is the business one?"
When signing in, use the work account. If a personal account is already connected: claude.ai → Settings →
Connectors → the connector → **Disconnect**, then **Connect** again and pick the work account in the
sign-in window (use "Use another account" if needed). See `SETUP-LESSONS.md` L5.

| Capability | Common tools | Permission set |
|---|---|---|
| Email | Gmail · Outlook | `google-workspace.json` · `microsoft-365.json` |
| Calendar | Google Calendar · Outlook | `google-workspace.json` · `microsoft-365.json` |
| Files | Google Drive · OneDrive/SharePoint · Box | `google-workspace.json` · `microsoft-365.json` |
| Chat | Slack · Teams | `slack.json` · `microsoft-365.json` |
| Meeting notes | Granola · Notion meeting notes · Fireflies · Otter · Zoom | `granola.json` · `notion.json` |
| Docs / wiki / tasks | Notion · Confluence/Jira · Asana · Monday | `notion.json` · `atlassian.json` |
| CRM | HubSpot · Salesforce | `hubspot.json` |
| BI / data | Hex · Looker · warehouse | add during Part 1; read-only only |

**Network note (cloud sessions).** New environments default to **Limited** network access, which
blocks ordinary websites and some connectors. Symptoms: "ENOTFOUND", "no rule allows this host", or
a connector "failed to connect · proxy 403". Fix: environment settings → Network access (broader
access, or add exact domains). Then start a new session. Details: `SETUP-LESSONS.md` L1.

| Network check (Part 1) | Result |
|---|---|
| Company website | |
| Public site (e.g. a news site) | |

## Active (Part 1)
<!-- One line per source after a test read. Format:
- Gmail · PASS 2026-12-01 · work Workspace account (confirmed) · read 1 thread
- Slack · FAIL 2026-12-01 · proxy 403, fix in network settings (?) -->

## Not connected / gaps
<!-- What's missing and what it costs us, e.g. "No meeting notes → can't capture verbal commitments." -->
