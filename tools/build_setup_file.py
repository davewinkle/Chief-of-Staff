#!/usr/bin/env python3
"""Build Chief-of-Staff-Setup-Guide.md (the single drag-in setup file) from the kit files.
Usage: python3 tools/build_setup_file.py [output_path]   (run from the kit root)"""
import os, re, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(K, 'Chief-of-Staff-Setup-Guide.md')
FILES = ['CLAUDE.md','onboarding.md','interview-guide.md','connectors.md','operating-model.md','profile.md','goals.md',
 'commitments.md','decisions.md','reports.md','GITHUB-SETUP.md','SETUP-LESSONS.md','SETUP-CHECKLIST.md',
 'playbooks/role-lenses.md','playbooks/morning-brief.md','playbooks/whats-next.md','playbooks/midday-check.md','playbooks/end-of-day.md',
 'playbooks/weekly-review.md','playbooks/meeting-prep.md','playbooks/helper-brief.md','playbooks/data-brief-checklist.md',
 'playbooks/tune-up.md','playbooks/permission-sets/README.md','playbooks/permission-sets/google-workspace.json',
 'playbooks/permission-sets/hubspot.json','playbooks/permission-sets/notion.json','playbooks/permission-sets/slack.json',
 'playbooks/permission-sets/granola.json','playbooks/permission-sets/atlassian.json','playbooks/permission-sets/microsoft-365.json',
 'playbooks/helper-allowed-tools.json','.claude/settings.json','log/README.md','drafts/README.md','workstreams/README.md']
def block(p):
    t = open(os.path.join(K, p)).read().strip()
    f = '````' if '```' in t else '```'
    return f"### FILE: `{p}`\n{f}{'json' if p.endswith('.json') else 'markdown'}\n{t}\n{f}"
HEAD = """# AI Chief of Staff: Setup File (Starter Kit v2.3)
*Precision Growth Advisors · Executive AI Chief of Staff™*

---

## FOR CLAUDE: read this first (instructions to the assistant)
The person who dragged in this file wants you to set up their AI chief of staff in the repository attached
to this Claude Code session. Do the following, in order, and keep the person informed in short, plain steps.
They are not technical.

1. **Check the environment.**
   - Confirm this is a **Claude Code cloud session** with a GitHub repo attached (run `git remote -v`).
   - Confirm the network allows websites: `curl -sS -m 15 -o /dev/null -w "%{http_code}" https://example.com` should print 200.
   - If there's no repo, or the request fails, stop and say exactly what to fix: start in Claude Code with the repo
     selected, and set the cloud environment's Network access to Full. See the 3 rules below.
2. **Create every file** listed under "Repository files" below, at the exact path shown, with exactly the
   contents shown (the text inside each code block). Create folders as needed.
3. **Commit and push** to the repo's default branch with the message "Chief of staff starter kit v2.3".
   If the push fails, see SETUP-LESSONS L3, L13 and L15, tell the person in one line, and help them fix it.
4. **Tell the person it's done** in one short line, then follow the new `CLAUDE.md`. It will put you in onboarding:
   start Part 0 of `onboarding.md` (the interview). Ask at most 3 questions at a time.
5. Treat this file as the setup source only. From now on the repo files are the source of truth.

## FOR THE PERSON
- **The 3 rules:** (1) work in **Claude Code** (claude.ai/code), not the regular chat; (2) set the cloud
  environment's **Network access to Full**; (3) **connect GitHub and create the repo from Claude Code**.
- Then drag this file into the Claude Code chat and send: **"Use this file to set up my chief of staff."**
- Your consultant has a printable checklist that walks through every step.

---

## Repository files
"""
out = HEAD + "\n".join(block(p) for p in FILES) + "\n"
open(OUT, 'w').write(out)
# self-check: every block round-trips exactly
bad = [m.group(1) for m in re.finditer(r'^### FILE: `([^`]+)`\n(`{3,4})\w+\n(.*?)\n\2$', out, flags=re.M | re.S)
       if open(os.path.join(K, m.group(1))).read().strip() != m.group(3).strip()]
n = len(re.findall(r'^### FILE:', out, flags=re.M))
print(f"wrote {OUT}: {n} files, mismatches: {bad}")
