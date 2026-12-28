# Hi, I’m Umair Moinuddin 👋

**Principal Technical Architect at Snowflake · AI Forward Deployed Engineering**

I’ve spent more than 20 years working with enterprise data. Today I help customers turn AI pilots into production systems. I built a sales assistant for **2,000+ field reps**, reviewed **1,500+ AI agents** and led the rollout of access controls for a customer. I also designed a Customer 360 assistant that sales teams can check against Power BI.

[Agent research](#agent-research-and-evaluation) · [Customer work](#enterprise-ai-work) · [SCALED](#how-i-approach-gen-ai-deployment) · [Healthcare](#healthcare-and-model-evaluation) · [AI agents](#selected-projects) · [Evaluation platform](#applied-ai-evaluation-platform)

## Agent research and evaluation

**A routing policy scored 91% while missing every upstream failure.** It passed 102 of 112 synthetic investigations. I gave rare outcomes more weight during training. Across three training seeds, it caught all 10 upstream failures and kept the other 102 decisions correct. The experiment used a simulator with explicit freshness rules. The next test is whether the policy generalizes to unfamiliar incidents.

[Explore the evaluation framework](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/tree/research/agent-evaluation) · [Find code and evidence for 14 research topics](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/research/agent-evaluation/CAPABILITIES.md) · [Inspect the recorded results](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/research/agent-evaluation/research-results.json)

I ran these experiments on synthetic data. Each link opens the project’s research branch.

| Project | What I tested |
| --- | --- |
| [Applied AI evaluation platform](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/tree/research/agent-evaluation) | **Multi-agent concurrency** with the **OpenAI Agents SDK**. A [local trace](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/research/agent-evaluation/acceleration/worker-trace.jsonl) recorded nine tool calls and three concurrent workers. |
| [Snowflake incident investigator](https://github.com/umairmoinuddin/snowflake-incident-investigator/tree/research/agent-evaluation) | **Tool-calling evaluation** and **LLM-as-a-Judge**. The judge rejected all six proposals, including the one the verifier accepted. I added a [blind human review workflow](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/research/agent-evaluation/human_review.py). |
| [Governed text-to-SQL](https://github.com/umairmoinuddin/governed-text-to-sql/tree/research/agent-evaluation) | **Mechanistic interpretability** with a sparse autoencoder and attention head patching. Steering moved the score toward gross revenue without switching any of six net revenue predictions. |
| [Enterprise policy retrieval](https://github.com/umairmoinuddin/scoped-rag-eval/tree/research/agent-evaluation) | **Prompt injection testing** and abstention. The retriever blocked two ambiguous answers and matched the accuracy of the combined system on all 16 cases. |
| [Customer 360 voice support](https://github.com/umairmoinuddin/livekit-customer-360/tree/research/agent-evaluation) | **Agent tracing and observability** for voice support. In offline text tests, the learned router missed all three account scope cases. The existing policy handled all 24 requests correctly. |
| [Model release review](https://github.com/umairmoinuddin/model-release-review/tree/research/agent-evaluation) | **Human-in-the-loop evaluation**. I tested whether a reviewer could approve their own work, reuse an approval after evidence changed or withdraw a decision. |

### How I evaluate model updates and tool access

- **[MCP and connector architecture](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/research/agent-evaluation/agent.py)**. The application sets the incident scope. The agent can read freshness and quality through two tools.
- **[Deterministic and model-based graders](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/research/agent-evaluation/research_prompt.py)**. The graders agreed on five of six cases. An evaluator that always rejected every proposal would have scored just as well.
- **[Reinforcement fine-tuning](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/research/agent-evaluation/acceleration/post_training.py)**. I used the SQL compiler to reward a small classifier for choosing the correct action.
- **[Constitutional DPO and sparse autoencoders](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/research/agent-evaluation/acceleration/POST_TRAINING.md)**. I turned two access and clarification rules into 48 preference pairs. In a separate experiment, I tested how changing one internal feature affected unrelated decisions.
- **[Autonomous AI research loops](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/research/agent-evaluation/acceleration/post-training.json)**. A bounded search used validation scores to reject an update that would have raised errors from 2 to 14 on 60 held-out questions.
- **[Recursive self-improvement safeguards](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/research/agent-evaluation/acceleration/oversight.py)**. I simulated a 14-day training restriction and tested whether a worker could start training without approval.

## Enterprise AI work

<table>
<tr><td width="100%">
<img src="previews/work-sales.svg" width="100%" alt="Sales assistant in production. A rep asks about their pipeline. the system checks identity and filters accounts by territory before returning results.">
<h3>I built a sales assistant that showed each rep only their own accounts</h3>
<p>When two reps asked “What’s in my pipeline?” each needed an answer specific to their territory. I led the architecture and built the controls that passed each rep’s identity to Snowflake. Row access policies filtered the accounts by territory.</p>
<p><strong>The customer rolled out the assistant to 2,000+ reps.</strong> Responses averaged about one second across roughly 32,000 production queries.</p>
<details>
<summary>How I decided when to expand access</summary>
<p>The customer wanted to reach roughly 3,000 reps. I recommended a staged rollout and required the assistant to score above 85% on questions from the field before each expansion.</p>
</details>
</td></tr>
</table>

<table>
<tr><td width="100%">
<img src="previews/work-access.svg" width="100%" alt="AI agent access controls. Inventory agents, trace tool access, prioritize risks and implement controls.">
<h3>I led a customer’s rollout of data access controls after reviewing 1,500+ AI agents</h3>
<p>The customer’s agent inventory grew more than fivefold in under a week. Security teams needed to know whether employees could use an agent to read records they couldn’t open directly. I led a review of <strong>1,500+ agents</strong>, tracing each user’s access through the agent and its tools to the underlying data.</p>
<p>I prioritized the risks and <strong>led the implementation with the customer’s teams</strong>. We separated permission to build or run an agent from permission to read the business records it could reach.</p>
<details>
<summary>How I prioritized fixes</summary>
<p>I used OWASP and MITRE ATLAS to classify risks. I gave each team a prioritized remediation plan and a reusable access model for new agents.</p>
</details>
</td></tr>
</table>

<table>
<tr><td width="100%">
<img src="previews/work-customer.svg" width="100%" alt="Customer 360 design and demo. Match accounts, define shared metrics and compare the assistant’s totals with Power BI.">
<h3>I designed a way for sales teams to verify AI answers against Power BI</h3>
<p>Only one of five AI proposals had a connected data source. I recommended Customer 360 because sales teams could check the assistant’s answers against a dashboard they already used.</p>
<p><strong>I delivered the architecture and a synthetic demo kit.</strong> The launch test requires both systems to agree to the cent for the same rep, account and reporting period. Production verification is pending.</p>
<details>
<summary>How I made the totals comparable</summary>
<p>I designed account matching across systems and a supervisor that routes questions to specialists. The assistant and Power BI share metric definitions and access rules so they calculate totals for the same accounts.</p>
</details>
</td></tr>
</table>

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

I built these demos independently using synthetic examples and public research data. They contain no customer records.

### [Enterprise Ontology & Semantic Layer for AI Agents](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer)

**OpenAI Agents SDK · MCP · RDF · SQL**

**Eleven minutes before dispatch, a supplier flags a faulty lot. Which shipments can still be stopped?** I built a live event monitor that follows power modules through server racks to orders and warehouse scans. In the synthetic replay, **$1.04 million** in orders are affected, but only **$240,000** is still staged. The agent withholds its recommendation if a truck leaves while it is answering.

[![Dispatch evidence and review queue for a simulated component incident](https://raw.githubusercontent.com/umairmoinuddin/enterprise-ontology-semantic-layer/main/dispatch/preview.png)](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer)

**[Autoresearch experiment](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer/blob/main/research/program.md)** · A fast cache missed a factory correction. I rejected it and tested a version that rebuilds only when the physical links change. On a synthetic 128-rack replay, median compute time for 78 updates fell from **547 ms to 38 ms** with identical decisions.

[Download the interactive replay](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer/raw/refs/heads/main/dispatch.html) · [Inspect the MCP server](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer/blob/main/dispatch/server.py) · [Review failure tests](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer/blob/main/test_dispatch.py)

| [Snowflake incident investigator](https://github.com/umairmoinuddin/snowflake-incident-investigator/tree/research/agent-evaluation) | [Customer 360 voice support](https://github.com/umairmoinuddin/livekit-customer-360/tree/research/agent-evaluation) |
| --- | --- |
| [![Snowflake incident investigator](previews/snowflake-incident-investigator.png)](https://github.com/umairmoinuddin/snowflake-incident-investigator/tree/research/agent-evaluation) | [![Customer 360 voice support](previews/livekit-customer-360.png)](https://github.com/umairmoinuddin/livekit-customer-360/tree/research/agent-evaluation) |
| **Claude Agent SDK** · The source is three minutes old, but the report is 55 minutes old. Two tools help identify who should investigate. | **LiveKit** · A voice agent checks consent and delivery updates before speaking. Interrupt it to test whether an old answer keeps playing. |

### Reliability and governance

| Repository | What it tests |
| --- | --- |
| [Governed text-to-SQL](https://github.com/umairmoinuddin/governed-text-to-sql/tree/research/agent-evaluation) | When “revenue” could mean $320 gross or $290 net, ask before running SQL. |
| [Spec-driven Snowflake development](https://github.com/umairmoinuddin/snowflake-spec-driven-development) | Test how a duplicate CRM reply changes which lead sales calls first. |
| [Enterprise policy retrieval](https://github.com/umairmoinuddin/scoped-rag-eval/tree/research/agent-evaluation) | Recover three missed answers while preserving all seven required refusals. |
| [Model release review](https://github.com/umairmoinuddin/model-release-review/tree/research/agent-evaluation) | Block a rollout after one simulated disclosure despite 15 correct decisions out of 16. |
| [Cold-chain incident replay](https://github.com/umairmoinuddin/cold-chain-replay) | [Replay the correction](https://github.com/umairmoinuddin/cold-chain-replay/raw/refs/heads/main/walkthrough.html) behind 1,980 incorrect review reasons in 5,040 arrival orders. |
| [Voice turn lab](https://github.com/umairmoinuddin/voice-turn-lab) | Stop stale audio when a caller interrupts and changes the question. |

## [Applied AI evaluation platform](https://github.com/umairmoinuddin/applied-ai-evaluation-platform)

**All 93 regression checks passed. I still recommended holding the retrieval release.**

My evaluation runner tests five repositories at specific commits. The retriever scored **16/16** on familiar questions but missed three answers on 12 new ones, including “Who approves annual leave?” A reranker changed zero decisions, so I chose to test the matching rule next.

[![Five regression suites and three retrieval decisions. New questions revealed three misses. One simulated disclosure triggered a separate hold.](https://raw.githubusercontent.com/umairmoinuddin/applied-ai-evaluation-platform/main/release-review.gif)](https://github.com/umairmoinuddin/applied-ai-evaluation-platform#the-release-decision)

A simulated disclosure exposed a second problem. **15/16 cleared the 90% threshold**, even though one answer disclosed restricted information. I evaluate required refusals separately so a high score cannot hide a disclosure.

[Download the interactive review](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/raw/refs/heads/main/review.html) · [Compare the three strategies](https://github.com/umairmoinuddin/applied-ai-evaluation-platform#the-release-decision) · [Inspect all 93 offline checks](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/report.json)
