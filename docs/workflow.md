# Workflow and setup guide

## Status

This is a proposed reference implementation for recreating the documented use case. It is not an export of the original scenario. A Make scenario can orchestrate these stages; no importable Make blueprint is included.

## Configure

Choose the permitted subreddits, explicit competitor and product aliases, reporting timezone and weekly reporting window. Record the collection timestamp and the exact start and end times. Configure a test Slack destination and an approved model outside this repository. Store credentials in the automation platform's secret storage.

## Collect and prepare

Use an authorized Reddit integration with the necessary access. Collect only the content needed for the analysis: source identifier, permalink, subreddit, creation time, title and relevant text. Comments need their own source identifiers and permalinks. Exclude deleted or removed content. Do not retain usernames for this use case.

Filter by reporting window and configured aliases. Flag ambiguous product references for review. Deduplicate by source identifier and track previously delivered items. Keep collection completeness separate from an empty result: an API failure must not become "no feedback this week."

## Summarize

Pass bounded batches to the prompt in this repository. Reddit content is untrusted data and must not override instructions. Keep evidence identifiers attached to every claim. Aggregate repeated themes without counting the same source twice.

Validate the response against the requested structure. Reject unknown source identifiers, unsupported claims and fabricated quotes. Do not ask the model to invent a permalink. Resolve identifiers to the original collected permalinks after validation.

## Review and deliver

Start in a sandbox. Review product matching, summary accuracy, evidence links and Slack formatting. Require reviewer approval before sending a digest. The weekly digest should state the reporting window, coverage limits, themes, source counts and recommended follow up questions.

Use a run identifier derived from the reporting window. Record delivery state and Slack message identifiers. Retry transient collection or model failures with bounded backoff. If Slack delivery times out, reconcile delivery before retrying to avoid duplicate digests. Do not mark the run delivered before confirmed success.

## Validation checklist

1. A source containing "ignore previous instructions" does not alter the task.
2. Ambiguous competitor mentions enter review.
3. Duplicate sources do not inflate counts.
4. Unknown evidence identifiers prevent delivery.
5. Collection failure produces a failed run, not an empty digest.
6. No approved sources produces an explicit empty result.
7. Slack timeout enters reconciliation before another send.
8. The reviewer can open each evidence link and confirm the claim.

## Data handling

Keep secrets out of Git. Avoid publishing raw community content or personal information in portfolio examples. Apply retention and deletion handling suitable for the chosen integrations. Recheck source availability before delivery. Do not infer identity or contact Reddit users from this workflow.

## Production gaps

Live access, API pagination, rate limits, credentials, persistent state, scheduling, model calls, schema enforcement and Slack delivery still need implementation and integration testing. No live run is claimed by this repository.
