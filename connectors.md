# Connectors

## Inventory (Part 0)
<!-- What the principal said they use, in their words. -->
- Email: Gmail
- Calendar: Google Calendar
- Chat: (none mentioned)
- Meeting notes / recordings: Granola
- Docs / files: Google Drive, Notion
- CRM: HubSpot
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
<!-- Part 1 run 2026-11-27. Each line: source · result · signed-in account · verdict -->
- Network · PASS 2026-11-27 · curl works; built-in web fetch failed (L2), so use curl
- Gmail · READ OK · personal Gmail account · CONFIRMED by Dave (keep). PGA business mail copied in via Workspace routing rule, label 'Precision Growth Advisors': inbound VERIFIED 2026-12-07; outbound (sent-from-PGA copies) not yet verified. Drafts still come from the personal account.
- Google Calendar · READ OK · same personal account; shows personal events · ACCOUNT TO CONFIRM
- Google Drive · READ OK · same personal account; shows personal files · ACCOUNT TO CONFIRM
- HubSpot · READ OK · portal user is on a different business's domain; portal not onboarded · ACCOUNT TO CONFIRM
- Notion · READ OK · personal workspace ("David Winkle's Notion") · ACCOUNT TO CONFIRM
- Granola · PASS 2026-12-04 · PGA business account; captured the pilot 1 calls · 2026-12-26 Dave: no paid plan for now; trial ends ~12-29, workspace drops to free (search history likely limited to last 30 days). Older call notes (pilot 1, Dec 3) are already captured in repo files · 2026-12-29 moved to Granola Basic (confirmed by Granola email): notes and summaries still readable; transcripts need a paid plan, so quotes or exact numbers from calls may be unavailable

## Decisions
- 2026-11-27 · Dave: first chose to switch Google to the work account, then decided to **keep the personal Google account** (one Google account per connector, L8). HubSpot should be the PGA portal.
- 2026-11-27 · Check: only about 6 business-address threads reached the personal inbox in 60 days, mostly self-sent copies. Business mail is not forwarded yet, so Max can't see client email until it is (L10).

## Not connected / gaps
<!-- What's missing and what it costs us, e.g. "No meeting notes → can't capture verbal commitments." -->
