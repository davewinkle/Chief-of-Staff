# Permission sets
In onboarding Part 1, merge the `allow` and `deny` arrays of each **passing** source into
`.claude/settings.json` (keep `Bash(git:*)` and `Bash(date:*)`). Copy the merged `allow` list into
`playbooks/helper-allowed-tools.json`. Anything under `ask_every_time` stays out of both lists, so
Claude Code asks first. Sets marked UNVERIFIED or PLACEHOLDER must be checked against the live tool list.
Default stance: **read = allow · write = ask · send / delete / share = deny.**
