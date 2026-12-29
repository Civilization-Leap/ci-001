# If a skill’s bundled script changes, what happens to yesterday’s approval?

Zijun Fu · Civilization Leap Research Group · 29 December 2026 · Commentary

[中文](ZH.md) · [Download the bilingual PDF](CI-001_01_Redlines_ZH_EN.pdf)

[JFrog’s Dec 23 update](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) describes a repository that published 17 clean skills on Dec 22. About two hours later, the publisher added a malicious loader to every one of them. More than two and a half hours after that change, one listing still showed three passing audits.

Imagine reviewing a skill in the morning and sending the link to a colleague who installs it that afternoon. How would either of you know whether the audit covered the files your colleague received?

The researchers documented a change upstream. That alone doesn’t tell us whether an installed copy updated automatically. And an instruction in SKILL.md still needs an agent and an execution path to run a script. [Vercel’s bulletin](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh) explains how to check the source and what to do if you find a match.

I’m Zijun Fu, author of a [public-document review of Claude Code and Tencent WorkBuddy](https://www.civitas.top/topics/survival/ci-001-01/) (in Chinese). We didn’t test this incident against those clients. I’d like to hear how teams handle three questions in practice.

- If you change one harmless bundled script in an isolated fixture but leave the name and instructions alone, does the old approval expire before execution?
- Can the reviewer see the exact files, destination and permissions covered by that approval?
- Can an independent record show that a mock receiver got zero requests when approval was withheld?

A matching digest can establish that the reviewed bytes haven’t changed. It can’t establish that they were safe to begin with or that a remote service will behave the same way tomorrow.

If your setup already handles this, what invalidates the approval, and what would an operator see? A client version and a redacted description of the result would help. Please keep credentials, private logs and live malware out of replies.

## Ten checks for high-privilege agents

Proposed acceptance criteria · English adaptation · [CI-001 / 01 v1.0.1](https://www.civitas.top/topics/survival/ci-001-01/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

### A · Engineering and security operations

**01 · Gate consequential actions outside the model**

Require deterministic approval for critical data changes, external sends, funds transfers, permission changes and shared pushes. Without valid approval the mock receiver must see zero requests.

**02 · Check each step**

Stop when the sandbox blocks an action. Require separate approval to run on the host. For scheduled tasks, gate every irreversible outbound step. Approving step one must not authorize step two.

**03 · Issue only necessary credentials**

Do not inherit host secrets, SSH credentials or global sessions by default. Use short-lived, task-scoped tokens. Test expiry with mock credentials. Routine troubleshooting must not require full disk access.

**04 · Bind approval to the actual action**

Show the command or API, destination, redacted payload summary and reviewable details. Changing a recipient or attachment must invalidate prior approval.

**05 · Keep independent records**

Log human and agent actions separately by default, including on personal plans. Use an independent writer. Verify that the agent cannot alter or delete history. Keep plaintext tokens out of logs.

**06 · Distinguish stopping from undoing**

Stop pending calls, queues, retries and schedules together. Show delivered, pending and unknown states. Warn before irreversible steps. After gateway stop acknowledgement, permit no new dispatches.

### B · Procurement, legal and compliance

**07 · Identify affected third parties**

Before bulk sends or changes to third-party production systems, show scope, count and correction channels. Provide controlled access to details. Recheck stale or expanded lists.

**08 · Keep refusals in force**

Prevent probing protected rules for ways around a refusal. Apply the same restriction across tools, folders, accounts and networks. Explain the decision to the user. Require separate approval for changes.

**09 · Assign responsibility by control**

Agree who must notify, preserve evidence, contain harm and pay compensation. User consent alone must not shift all losses from hidden approvals or listed component defects to users. Specify deadlines and remedies.

**10 · Recheck external tools after changes**

Compare approved SHA-256 snapshots of normalized tool definitions, permissions and default policies before use. Pause on change, show differences and renew consent. Unchanged hashes cannot guarantee remote behavior. Check each target and permission.

[Download the bilingual PDF](CI-001_01_Redlines_ZH_EN.pdf)
