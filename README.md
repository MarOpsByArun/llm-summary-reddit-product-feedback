# Reddit Product Feedback Intelligence

A portfolio reconstruction of a workflow Arun Mohan used in a previous role: monitor selected subreddits for competitor feedback, summarize customer challenges with an LLM, and deliver weekly insights to Sales and BDR through Slack.

## Project context

The original workflow ran in a sandbox until Arun validated the summaries and Slack delivery. Weekly insights included source links, customer pain points and improvement opportunities.

This repository documents that approach using a new reference design and fictional examples. It contains no original employer code, internal data or exported automation. The original competitor list, subreddit selection, model and exact implementation are not established here.

## What is included

| File | Purpose |
| --- | --- |
| [Workflow guide](docs/workflow.md) | Configuration, collection, review and delivery steps |
| [Summary prompt](prompts/summarize.md) | Evidence grounded instructions and output structure |
| [Example input](examples/feedback.json) | Fictional feedback and a manually prepared summary |
| [Example digest](examples/weekly-digest.md) | Illustrative Slack digest |
| [Preview script](scripts/preview.py) | Offline rendering of the prepared example |

## Try the offline preview

Requires Python 3.10 or later. No additional packages or credentials are required.

```bash
python3 scripts/preview.py
```

The script renders a prepared summary. It does not collect Reddit data, call an LLM or send Slack messages. Compare its output with the example digest.

## Intended live workflow

Collect approved Reddit discussions within a defined reporting window, filter for configured product mentions, deduplicate sources, ask the LLM for a structured evidence based summary, review it and deliver a weekly Slack digest.

Live integrations are described in the workflow guide and are not implemented in this initial version. Review current Reddit access requirements and the selected model provider's data terms before connecting live data.

## Interpretation

Reddit discussions are qualitative signals from a self selected audience. A complaint is a reported experience, not a verified product defect. Mentions do not establish purchase intent, market prevalence or a qualified lead. Human review is required before using a summary in sales conversations.

## Author

Arun Mohan · Marketing Operations and Analytics
