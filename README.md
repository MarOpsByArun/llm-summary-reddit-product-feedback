# Reddit Product Feedback Intelligence

A portfolio reconstruction of a workflow I used in a previous role: monitor selected subreddits for competitor feedback, summarize customer challenges with an LLM, and deliver weekly insights to Sales and BDR through Slack.

## Process overview

The diagram shows the intended live workflow. This repository currently provides documentation and an offline preview; the live integrations are not implemented.

![Colourful process overview showing collection, filtering, LLM summarization, validation, review and delivery.](assets/process-overview.svg)

<details>
<summary>Detailed decisions and exception paths</summary>

```mermaid
flowchart TD
    A["Weekly reporting window"] --> B["Collect selected Reddit posts and comments"]
    B --> C["Filter product mentions and remove duplicates"]
    C --> D{"Relevant sources available?"}
    D -->|No| E["Record an empty result"]
    D -->|Yes| F["LLM summarizes feedback with source IDs"]
    F --> G{"Evidence and structure valid?"}
    G -->|No| H["Hold for correction"]
    G -->|Yes| I["Resolve original source links"]
    I --> J{"Human review approved?"}
    J -->|No| H
    J -->|Yes| K["Send weekly Slack digest"]
    K --> L["Sales and BDR review insights"]
    L --> M["Research pain points and opportunities"]
    B -. Collection failure .-> N["Flag failed run"]
```

</details>

The digest includes reported pain points, evidence links, uncertainty and follow up research questions. A collection failure is recorded separately from a week with no relevant feedback.

## Project context

The original workflow ran in a sandbox until I validated the summaries and Slack delivery. Weekly insights included source links, customer pain points and improvement opportunities.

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
