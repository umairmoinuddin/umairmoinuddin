# Umair Moinuddin

**Principal Technical Architect at Snowflake · AI Forward Deployed Engineering**

I help enterprise teams decide which AI use cases to pursue, build the systems and test whether they’re ready for production. My work spans a sales assistant deployed to **2,000+ reps**, a security review of **1,500+ agents** and a Customer 360 design that sales teams can check against Power BI.

[Customer work](#enterprise-ai-work) · [SCALED](#how-i-approach-gen-ai-deployment) · [Healthcare](#healthcare-and-model-evaluation) · [Agent projects](#selected-projects) · [Evaluation platform](#applied-ai-evaluation-platform)

## Enterprise AI work

### I built a sales assistant that showed each rep only their own accounts

Two reps could ask “What’s in my pipeline?” and each needed to see only their own accounts. I led the architecture and built the access controls. The customer rolled out the assistant to **2,000+ field reps**, with responses averaging **about one second** across roughly 32,000 production queries.

<details>
<summary>How I tested readiness for rollout</summary>

I passed each rep’s identity to Snowflake so row access policies could restrict the accounts behind every answer. I recommended a staged rollout and required a score above 85% on questions from the field before expanding access.

</details>

### I helped a customer prioritize data access risks across 1,500+ AI agents

The customer’s agent inventory grew more than fivefold in under a week. I led a review of which records employees could reach through agents and gave security teams a **prioritized remediation plan** and a reusable access model.

<details>
<summary>How I traced permissions</summary>

I followed each request from the user through the agent and its tools to the underlying data. I used OWASP and MITRE ATLAS to classify risks and designed separate permissions for building agents, operating them and reading business records.

</details>

### I designed a way for sales teams to check AI answers against Power BI

Of five proposed AI projects, only Customer 360 had a connected data source. I delivered an architecture and a synthetic demo with one launch test. For the same rep, account and period, **the assistant and Power BI must agree to the cent**. Production verification is pending.

<details>
<summary>How I made account totals comparable</summary>

I designed account matching across source systems and a supervisor that routes questions to specialists. The assistant and Power BI use the same metric definitions and access rules so both calculate totals for the same accounts.

</details>

## How I approach Gen AI deployment

I use [SCALED](https://github.com/umairmoinuddin/scaled-genai-architect) to define what an assistant can do, where it gets evidence and which failures should stop a rollout.

[![SCALED architecture blueprint showing Scope, Connect, Align, Latency, Evaluate and Deploy](previews/scaled.png)](https://github.com/umairmoinuddin/scaled-genai-architect)

[Architecture skill](https://github.com/umairmoinuddin/scaled-genai-architect/tree/main/skills/scaled-architect) · [Slide deck](https://github.com/umairmoinuddin/scaled-genai-architect/tree/main/slides) · [OWASP review](https://github.com/umairmoinuddin/scaled-genai-architect/blob/main/skills/scaled-architect/references/threats.md)

## Healthcare and model evaluation

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/medical-imaging-inference-benchmark"><strong>Medical imaging inference benchmark</strong></a><br><br>
<p align="center"><a href="https://github.com/umairmoinuddin/medical-imaging-inference-benchmark"><img src="previews/medical-imaging-inference-benchmark.png" width="100%" alt="Medical imaging inference benchmark"></a></p>
<p>The same chest X-ray model scored <strong>0.960 AUROC</strong> internally and <strong>0.571</strong> on an external dataset.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/imaging-model-tradeoffs"><strong>Imaging model trade-offs</strong></a><br><br>
<p align="center"><a href="https://github.com/umairmoinuddin/imaging-model-tradeoffs"><img src="https://raw.githubusercontent.com/umairmoinuddin/imaging-model-tradeoffs/main/images/pneumoniamnist-test-0.png" width="48%" alt="PneumoniaMNIST chest radiograph"> <img src="https://raw.githubusercontent.com/umairmoinuddin/imaging-model-tradeoffs/main/images/breastmnist-test-0.png" width="48%" alt="BreastMNIST ultrasound"></a></p>
<p>Compare <strong>4,000 CPU measurements</strong> across eight model and dataset combinations to see which fit a latency target.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/clinical-quality-audit"><strong>Clinical quality audit</strong></a><br><br>
<p align="center"><a href="https://github.com/umairmoinuddin/clinical-quality-audit"><img src="https://raw.githubusercontent.com/umairmoinuddin/clinical-quality-audit/main/ward.jpg" width="40%" alt="Empty patient room at the NIH Clinical Research Center"></a></p>
<p>A correction changes the eligible count from 100 to 40. SQL catches duplicates and recalculates the readmission rate from <strong>8% to 20%</strong>.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/medical-device-replay"><strong>Medical device replay</strong></a><br><br>
<p align="center"><a href="https://github.com/umairmoinuddin/medical-device-replay"><img src="https://raw.githubusercontent.com/umairmoinuddin/medical-device-replay/main/hospital-monitor.jpg" width="80%" alt="Hospital bedside monitor photographed by Tony Webster"></a></p>
<p>At second 36, the dashboard went back in time. I replayed <strong>five deliveries</strong> to identify four unique events and recover the latest reading.</p>
</td>
</tr>
</table>

*For research only. [Image credits and licenses](https://github.com/umairmoinuddin/umairmoinuddin/blob/main/IMAGE-CREDITS.md)*

## Selected projects

These independent projects use synthetic examples or public research data. They contain no customer records.

### [Enterprise Ontology & Semantic Layer for AI Agents](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer)

**OpenAI Agents SDK · MCP · SQL**

A $130 headset belonged to two categories. Counting both paths inflated equipment revenue from **$220 to $350**, more than the business earned in total. I built an MCP server with two ways to calculate revenue. The SDK guardrail blocks the inflated amount and even the correct answer if the agent skips verification.

[![How two classification paths can double count one order](https://raw.githubusercontent.com/umairmoinuddin/enterprise-ontology-semantic-layer/main/revenue.gif)](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer)

[Replay both failures](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer#openai-agents-sdk-and-mcp) · [Inspect the MCP server](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer/blob/main/revenue_mcp.py)

### Incident investigation and voice support

| [Snowflake incident investigator](https://github.com/umairmoinuddin/snowflake-incident-investigator) | [Customer 360 voice support](https://github.com/umairmoinuddin/livekit-customer-360) |
| --- | --- |
| [![Snowflake incident investigator](previews/snowflake-incident-investigator.png)](https://github.com/umairmoinuddin/snowflake-incident-investigator) | [![Customer 360 voice support](previews/livekit-customer-360.png)](https://github.com/umairmoinuddin/livekit-customer-360) |
| **Claude Agent SDK** · The source is three minutes old, but the report is 55 minutes old. Two tools help identify who should investigate. | **LiveKit** · A voice agent checks consent and delivery updates before speaking. Interrupt it to test whether an old answer keeps playing. |

### More engineering projects

| Project | Problem explored |
| --- | --- |
| [Governed text-to-SQL](https://github.com/umairmoinuddin/governed-text-to-sql) | When “revenue” could mean $320 gross or $290 net, ask before running SQL. |
| [Spec-driven Snowflake development](https://github.com/umairmoinuddin/snowflake-spec-driven-development) | Test how a duplicate CRM reply changes which lead sales calls first. |
| [Enterprise policy retrieval](https://github.com/umairmoinuddin/scoped-rag-eval) | Recover three missed answers while preserving all seven required refusals. |
| [Model release review](https://github.com/umairmoinuddin/model-release-review) | Block a rollout after one simulated disclosure despite 15 correct decisions out of 16. |
| [Cold-chain incident replay](https://github.com/umairmoinuddin/cold-chain-replay) | [Replay the correction](https://github.com/umairmoinuddin/cold-chain-replay/raw/refs/heads/main/walkthrough.html) behind 1,980 incorrect review reasons in 5,040 arrival orders. |
| [Voice turn lab](https://github.com/umairmoinuddin/voice-turn-lab) | Stop stale audio when a caller interrupts and changes the question. |

## [Applied AI evaluation platform](https://github.com/umairmoinuddin/applied-ai-evaluation-platform)

**All 93 regression checks passed. I still recommended holding the retrieval release.**

I built a runner that checks five projects at fixed commits. The retriever scored **16/16** on familiar questions but missed three answers on 12 new ones, including “Who approves annual leave?” A reranker changed zero decisions, so I chose to test the matching rule next.

[![Five regression suites and three retrieval decisions. New questions revealed three misses. One simulated disclosure triggered a separate hold.](https://raw.githubusercontent.com/umairmoinuddin/applied-ai-evaluation-platform/main/release-review.gif)](https://github.com/umairmoinuddin/applied-ai-evaluation-platform#the-release-decision)

A simulated disclosure exposed a second problem. **15/16 cleared the 90% threshold**, even though one answer disclosed restricted information. I evaluate required refusals separately so a high score cannot hide a disclosure.

[Download the interactive review](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/raw/refs/heads/main/review.html) · [Compare the three strategies](https://github.com/umairmoinuddin/applied-ai-evaluation-platform#the-release-decision) · [Inspect all 93 offline checks](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/report.json)
