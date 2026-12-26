# Service desk agent

A daily report agent that tells me which service desk tickets belong to me.

## The problem

The Jira Service Desk (JSD) portal gets about 20 new tickets every day, not counting live chat channels such as Slack and Webex. The portal is shared, so a ticket can belong to any of these groups:

- The product team
- The site reliability engineering (SRE) team
- MCP developers
- Our contractors

I used to triage the list by hand, applying a set of ownership rules to decide which tickets were mine. That took about an hour every day.

## The solution

An agent applies those same ownership rules for me and posts a daily report of only my tickets. Filtering the list automatically saves about one hour of triaging ticket reports every day.

The ownership rules live in the agent's built-in `skill.md` file, so the criteria are written down once, reused on every run, and refined as new cases appear. A Jira MCP server is also attached to the agent, and is a one-time setup step.

## The flow

```text
+--------------------+

| Elastic Watcher    |  scheduled trigger (cron)
| (daily schedule)   |
+--------------------+
          |
          v
+--------------------+

| Cron job script    |  starts the run
+--------------------+
          |
          v
+----------------------------------+

| Agent                            |
|  - skill.md (ownership rules)    |
|  - attached Jira MCP server      |
+----------------------------------+
          |  reads JSD tickets, applies the rules
          v
+--------------------+

| Agent response     |  report of tickets that belong to me
+--------------------+
          |
          v
+---------------------------------+

| Slack bot (Slack bot API)       |
| posts the report to a channel   |
+---------------------------------+
```

1. **Trigger:** the Elastic Watcher schedule starts the cron job on its own every day, so nothing runs manually.
2. **Agent call:** the job calls the agent with the built-in `skill.md` file and the attached Jira MCP server.
3. **Triage:** the agent pulls the day's JSD tickets through the Jira MCP and applies the ownership rules from `skill.md` to pick out mine.
4. **Report:** the job takes the agent's response and posts it to a Slack channel as a Slack bot, using the Slack bot API.

## High-level rules of Ownership

The rules are summarized and generalized here.

Hypothetical scenario: I own support for a web email service and we will call it Bank mail, and the shared portal gets tickets for many teams. For each ticket the agent runs these checks in order, and the first match decides:

1. Assigned to me: **owned**.
2. Assigned to someone else: **not mine** (still counted for pattern analysis).
3. Unassigned but pre-filtered (for example a feature request or a ticket labeled for another team): **not mine**, unless it quotes an error message, in which case the issue is likely mine.
4. Otherwise the ticket text is matched against my rules.

My rules are grouped by area, with one signal per rule:

```yaml
areas:
  composer:
    - id: composer_1
      signal: message fails to send or save a draft with a generic error
  integrations:
    - id: integrations_1
      signal: a connected mail server is unreachable or stale
  attachments:
    - id: attachments_1
      signal: attachment upload fails
  mobile:
    - id: mobile_1
      signal: mobile app performance issues
      note: the app wraps the web backend, so treat it as a backend issue
  permissions:
    - id: permissions_1
      signal: PERMISSION_DENIED
      note: vague "permission error" wording without the code is only "likely"
  admin_console:
    - id: admin_console_1
      signal: admin console controls failing
```

A matching signal means it's potentially an **owned** issue, with the matching phrase quoted as evidence. A note can lower that to **likely**, and text too thin to decide goes to **review**.

Example tickets:

| Ticket | What the agent sees | Decided by | Result |
|---|---|---|---|
| A | Assigned to me | Check 1 | **owned** |
| B | Assigned to a teammate | Check 2 | **not mine** |
| C | Unassigned feature request, no error | Check 3 | **not mine** |
| D | Unassigned, "attachment upload fails" | Check 4, `attachments_1` | **owned** |
| E | Unassigned, "I get a permission error" | Check 4, `permissions_1` | **likely**, since the code is missing |

The agent never guesses on thin or truncated text, and it only reads tickets, never changes them.

### Pattern recognition

Beyond ownership, the agent looks for patterns that indicate a real service-disrupting issue is occurring, instead of a set of unrelated tickets:

- **Cluster first.** Group tickets by area and rule, then by shared error strings or symptoms.
- **Count distinct people.** Use the requester, not the account that filed the ticket, since a shared service account would make every ticket look like one person.
- **Flag a cluster** when several tickets hit the same area within a time window, when several different people report the same failure, or when a ticket is marked critical.
- **Ignore default priority.** Portal tickets default to the same priority, so severity comes from the request category.

Other signals that point to a shared cause:

- The same error string repeating across tickets
- A volume spike in one area compared to the prior window
- The same symptom reported from more than one client, such as web and mobile
- Several tools that depend on one shared layer failing at once
- A ticket mentioning "a colleague" or "the same team" with the same error
- A ticket referencing an earlier ticket that is still unanswered
- A cluster I am watching gaining new members over time

Each cluster is then classified:

| Classification | Meaning |
|---|---|
| Platform issue | The same failure appears across unrelated users |
| Large issue | Widespread impact, such as access or sign-in failures |
| Isolated | No matching pattern |

### Daily report

The agent's response is a short report that gets posted to Slack:

1. Summary counts: fetched, owned, likely, review, and not mine
2. My tickets, each with its rule, confidence, and quoted evidence
3. Tickets that need review, with the reason
4. Flagged patterns, with the people count and classification
5. One suggested action per flagged pattern

## Why

- **Saves time.** Removes about an hour of daily manual triage.
- **Consistent.** The same written rules apply to every ticket, every day.
- **Shared portal, personal view.** Only my tickets reach me, even though the portal holds tickets for several teams.
- **Hands-off.** The schedule runs the whole flow with no one starting it.
