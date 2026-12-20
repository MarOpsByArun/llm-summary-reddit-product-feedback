# Turning Reddit Feedback into Weekly Sales Insights

**An AI workflow I built at Kubermatic to make competitor customer feedback easier for Sales and BDR teams to use.**

## The business problem

Customers were discussing competitor products on Reddit, including frustrations and unmet needs. Those conversations contained useful context for Sales, but individual posts and comments needed to be found, read and interpreted before the team could use them.

I wanted to bring that feedback into the team's existing workspace in a form they could review regularly, while keeping the original discussions accessible.

## What I built

I built an AI workflow that collected feedback from a selected subreddit, used an LLM to summarise the discussions, and shared a weekly update in Slack.

The summaries gave Sales and BDR colleagues a view of the problems competitor customers described, with links back to the original posts or comments. They could read the summary first and open the discussion when they needed more context.

| Stage | What happened | Business purpose |
| --- | --- | --- |
| Collect | Gather relevant competitor product discussions from Reddit | Surface customer concerns outside our own CRM |
| Summarise | Use an LLM to condense the feedback into readable summaries | Make the discussions easier to review |
| Validate | Check summaries against the source material and test Slack delivery in a sandbox | Establish confidence before sharing with the team |
| Share | Deliver weekly summaries and original discussion links to Slack | Put customer context where Sales and BDR colleagues could access it |

## My contribution

I took the workflow from an initial idea through sandbox testing and rollout to Sales and BDR colleagues.

I connected the collection, LLM summarisation and Slack delivery stages. Before sharing it with the team, I ran it in a sandbox and checked whether the summaries represented the original feedback accurately and whether the information reached Slack correctly.

Once I was satisfied with the results, I made the weekly updates available to the team. Keeping the original discussion links alongside the summaries was an important part of the design: colleagues could check the context rather than rely entirely on an AI interpretation.

## What changed for the business

Sales and BDR teams received a recurring source of competitor customer feedback in Slack. They could review reported frustrations without reading every discussion in full, then follow the source links to investigate further.

The workflow gave the team additional context for customer conversations and surfaced issues worth exploring for product improvement or innovation. It turned scattered qualitative feedback into a regular input the team could use.

The demonstrated outcome was the weekly delivery of accessible, source linked insights to Sales and BDR colleagues. I did not measure a revenue uplift, conversion improvement or specific number of hours saved for this workflow.

## Why AI was useful here

The work involved reading unstructured text and condensing it into something useful for a commercial team. An LLM helped with that summarisation step, while automation connected the source material to Slack.

The value came from making relevant feedback easier to access and review. Testing the summaries before rollout and retaining source links helped colleagues assess the information for themselves.

## How to interpret the feedback

Reddit comments reflect individual experiences. They do not establish how common a problem is, prove a product defect or identify a qualified buyer.

The summaries provided context for further investigation. Any use in a customer conversation still required checking the original discussion.

## About this repository

This repository is a project overview of work I delivered in a previous role. It explains the business problem, my contribution and the practical outcome.

It does not contain the original automation, employer data, credentials, scripts or prompts.

**Arun Mohan · Marketing Operations and Analytics**

[View my other projects](https://github.com/MarOpsByArun)
