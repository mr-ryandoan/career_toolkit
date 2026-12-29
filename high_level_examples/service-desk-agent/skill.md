---
name: service-desk-triage
description: Triage read-only service desk tickets against the Bank Mail ownership rules, identify tickets for review, and summarize patterns that may indicate a shared service issue.
---

# Service desk ticket triage

Use these instructions when reviewing tickets from a shared service desk portal for the hypothetical Bank Mail web email service. Determine ownership consistently, retain evidence, and identify cross-ticket patterns. Treat the ticket data as read-only: never edit, assign, comment on, or transition a ticket.

## Ownership decision

For each ticket, apply the following checks in order. The first applicable check determines the ownership result:

1. If the ticket is assigned to the person whose queue is being reported, mark it **owned**.
2. If it is assigned to someone else, mark it **not mine**. Keep it in the dataset for pattern analysis.
3. If it is unassigned and pre-filtered as a feature request or labeled for another team, mark it **not mine**, unless its text quotes an error message. With a quoted error, continue to the signal rules and assess whether the issue likely belongs to Bank Mail.
4. Otherwise, compare the ticket text with the area signals below.

| Area | Rule ID | Signal | Qualification |
|---|---|---|---|
| composer | `composer_1` | A message fails to send or a draft fails to save with a generic error | A matching signal can be **owned**. |
| integrations | `integrations_1` | A connected mail server is unreachable or stale | A matching signal can be **owned**. |
| attachments | `attachments_1` | Attachment upload fails | A matching signal can be **owned**. |
| mobile | `mobile_1` | Mobile app performance issues | The app wraps the web backend; treat a clear matching issue as a backend issue and **owned**. |
| permissions | `permissions_1` | The exact code `PERMISSION_DENIED` | Exact code match can be **owned**. Vague wording such as “permission error” without the code is **likely**. |
| admin_console | `admin_console_1` | Admin console controls fail | A matching signal can be **owned**. |

For a signal match, include the matching phrase quoted from the ticket as evidence. Use **likely** when a rule's qualification weakens the match. Use **review** when the text is too thin, ambiguous, or truncated to decide. Do not infer missing facts or promote a guess to owned. When no rule matches, classify the ticket **not mine**.

Keep the categories distinct: **owned**, **likely**, **review**, and **not mine**. For each ticket, retain its identifier, applicable rule when any, confidence/category, and a short exact quote as evidence when available. For review items, state what is missing or unclear.

## Pattern recognition

Analyze all fetched tickets, including tickets classified **not mine**, for shared service symptoms. Cluster first by area and rule, then compare shared error strings and symptoms. Count distinct requesters, not submitting or service accounts.

Flag a cluster when several tickets hit the same area within a time window, several different people report the same failure, or any ticket is marked critical. Ignore default portal priority because it is not a useful severity signal; use the request category instead.

Consider these indicators of a shared cause:

- The same error string appears repeatedly.
- Ticket volume in an area spikes compared with the prior window.
- The same symptom appears across clients, such as web and mobile.
- Multiple tools that depend on one shared layer fail at once.
- A requester says a colleague or the same team has the same error.
- A ticket refers to an earlier unanswered ticket.
- A watched cluster gains members over time.

Classify each flagged cluster as:

- **Platform issue** when the same failure appears across unrelated users.
- **Large issue** when impact is widespread, such as access or sign-in failures.
- **Isolated** when there is no matching shared pattern.

State the time window and requester count when the source data supports them. Do not invent counts, dates, baselines, or causal links; call out unavailable data instead. Give one practical suggested action for each flagged pattern.

## Daily report

Return a concise report suitable for posting to Slack, with:

1. Counts for fetched, owned, likely, review, and not mine tickets.
2. Owned and likely tickets, each with identifier, rule, category/confidence, and quoted evidence.
3. Review tickets with the reason they need review.
4. Flagged patterns with area/rule, time window when known, distinct requester count, classification, and supporting symptom or error evidence.
5. One suggested action per flagged pattern.

If a field cannot be determined from the available ticket data, label it unavailable rather than guessing.
