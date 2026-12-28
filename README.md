## Hi, I’m Umair Moinuddin 👋

I’m a **Principal Technical Architect at Snowflake** with more than 20 years in enterprise data. I help teams take AI assistants from pilot to production.

At Snowflake, I led the architecture and built an AI sales assistant with my team. The customer deployed it to **2,000+ field reps**. I also led a security assessment covering **1,500+ AI agents** and designed a Customer 360 assistant that shares metric definitions with Power BI. [Read the three project stories](#enterprise-ai-work).

`Applied AI architecture` · `Forward-deployed engineering` · `Snowflake` · `Evaluation and governance`

### Enterprise AI work

#### I built an AI sales assistant that limited 2,000+ reps to their own territory’s accounts

A customer wanted to expand a small pilot to roughly 3,000 reps. When two reps asked “What’s in my pipeline?” the assistant had to give each one an answer limited to their own territory.

I led the architecture and built the territory-based access controls. I passed each rep’s identity to Snowflake so row access policies could restrict the accounts behind every answer. Before each rollout stage, I required a score above 85% on questions from the field.

The customer launched the assistant for **2,000+ reps**. Responses averaged **about one second** across roughly 32,000 production queries.

#### I showed a customer which data access risks to fix first across 1,500+ AI agents

The customer’s agent inventory grew more than fivefold in under a week. Security teams needed to know whether employees could use an agent to read records they couldn’t open directly.

I led the review of **1,500+ agents**, tracing requests from each user through the agent and its tools to the underlying data. I used OWASP and MITRE ATLAS to classify risks and gave the teams a **prioritized remediation plan**. I also designed an access model that separates permission to build or run an agent from permission to read business records.

#### I designed a way for sales teams to verify AI-generated account totals against Power BI

A customer had five AI proposals and only one connected data source. I recommended starting with Customer 360 because sales teams could check the assistant’s numbers against a dashboard they already used.

I designed the assistant to match account identities across systems, route questions to specialists and use the same metric definitions and access rules as Power BI. I delivered the architecture and a synthetic demo kit with a concrete launch test. **For the same rep, account and reporting period, the totals must match to the cent.** Production verification is still pending.

### How I approach Gen AI deployment

[![SCALED architecture blueprint showing Scope, Connect, Align, Latency, Evaluate and Deploy](previews/scaled.png)](https://github.com/umairmoinuddin/scaled-genai-architect)

I use [SCALED](https://github.com/umairmoinuddin/scaled-genai-architect) to organize six design decisions across the life of a GenAI application. The diagram traces a request from the client to the response, then shows how the team decides whether to expand or roll back a release.

[Architecture skill](https://github.com/umairmoinuddin/scaled-genai-architect/tree/main/skills/scaled-architect) · [Slide deck](https://github.com/umairmoinuddin/scaled-genai-architect/tree/main/slides) · [OWASP review](https://github.com/umairmoinuddin/scaled-genai-architect/blob/main/skills/scaled-architect/references/threats.md)

### Healthcare and model evaluation

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/medical-imaging-inference-benchmark"><strong>Medical imaging inference benchmark</strong></a><br><br>
<a href="https://github.com/umairmoinuddin/medical-imaging-inference-benchmark"><img src="previews/medical-imaging-inference-benchmark.png" width="100%" alt="Medical imaging inference benchmark"></a>
<p>The same chest X-ray CNN scored 0.960 AUROC internally and 0.571 externally. Inspect the frozen-model comparison and its limitations.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/imaging-model-tradeoffs"><strong>Imaging model trade-offs</strong></a><br><br>
<a href="https://github.com/umairmoinuddin/imaging-model-tradeoffs"><img src="https://raw.githubusercontent.com/umairmoinuddin/imaging-model-tradeoffs/main/images/pneumoniamnist-test-0.png" width="46%" alt="PneumoniaMNIST chest radiograph"> <img src="https://raw.githubusercontent.com/umairmoinuddin/imaging-model-tradeoffs/main/images/breastmnist-test-0.png" width="46%" alt="BreastMNIST ultrasound"></a>
<p>Explore 4,000 CPU measurements across eight model and dataset combinations. Change the latency target to see which models fit.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/clinical-quality-audit"><strong>Clinical quality audit</strong></a><br><br>
<a href="https://github.com/umairmoinuddin/clinical-quality-audit"><img src="https://raw.githubusercontent.com/umairmoinuddin/clinical-quality-audit/main/ward.jpg" width="22%" alt="NIH patient room"> <img src="previews/clinical-quality-audit.png" width="73%" alt="Synthetic ward rates"></a>
<p>One correction changes a denominator from 100 to 40. See how the SQL handles duplicate submissions and conflicting revisions.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/medical-device-replay"><strong>Medical device replay</strong></a><br><br>
<a href="https://github.com/umairmoinuddin/medical-device-replay"><img src="https://raw.githubusercontent.com/umairmoinuddin/medical-device-replay/main/hospital-monitor.jpg" width="100%" alt="Hospital bedside monitor photographed by Tony Webster"></a>
<p>What if an older reading arrives twice after a newer one? Replay five messages to separate delays, duplicates and ordering faults.</p>
</td>
</tr>
</table>

*Research only. The radiographs and ultrasound enlarge test image 0 from PneumoniaMNIST and BreastMNIST. [Yang et al. and original data credits](https://github.com/umairmoinuddin/medical-imaging-inference-benchmark/blob/main/DATA.md) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [NIH patient room](https://commons.wikimedia.org/wiki/File:Patient_room_with_hospital_bed.jpg) by Diane A. Reid, NCI, public domain. The audit uses fictional counts. [Hospital Patient Monitor](https://commons.wikimedia.org/wiki/File:Hospital_Patient_Monitor_%2817239884329%29.jpg) by Tony Webster, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), resized.*

### Selected projects

#### [Enterprise Ontology & Semantic Layer for AI Agents](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer)

**Would you publish a $350 equipment subtotal when the entire business earned $290?** In this synthetic case, a $130 headset counted twice. I built an [MCP server](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer/blob/main/revenue_mcp.py) that exposes both the ontology calculation and a recursive SQL check. My [OpenAI Agents SDK guardrail](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer#openai-agents-sdk-and-mcp) blocks the $350 answer. It also blocks the correct **$220** if the agent skips verification. You can replay both failures without an API key.

[![How two classification paths can double count one order](https://raw.githubusercontent.com/umairmoinuddin/enterprise-ontology-semantic-layer/main/revenue.gif)](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer)

#### Agents and Snowflake

| [Claude Agent SDK incident investigator](https://github.com/umairmoinuddin/snowflake-incident-investigator) | [Customer 360 voice support](https://github.com/umairmoinuddin/livekit-customer-360) |
| --- | --- |
| [![Claude Agent SDK incident investigator](previews/snowflake-incident-investigator.png)](https://github.com/umairmoinuddin/snowflake-incident-investigator) | [![Customer 360 voice support](previews/livekit-customer-360.png)](https://github.com/umairmoinuddin/livekit-customer-360) |
| A source is three minutes old and its report is 55 minutes old. Two scoped tools help decide who should investigate. All six SQL cases matched in Snowflake. | A LiveKit worker checks consent and delivery freshness before speaking. Try changing tenants or interrupting an answer. |

| [Spec-driven development in Snowflake](https://github.com/umairmoinuddin/snowflake-spec-driven-development) | [Governed text-to-SQL](https://github.com/umairmoinuddin/governed-text-to-sql) |
| --- | --- |
| [![Spec-driven development in Snowflake](previews/snowflake-spec-driven-development.png)](https://github.com/umairmoinuddin/snowflake-spec-driven-development) | [![Governed text-to-SQL](previews/governed-text-to-sql.png)](https://github.com/umairmoinuddin/governed-text-to-sql) |
| A duplicate CRM reply changes the first sales call. Run two scoring policies and two deliberate failures in a single worksheet. | Gross revenue is $320 and net revenue is $290. The compiler asks which one the user means before executing a scoped query. |

#### Reliability and governance

| [Enterprise policy retrieval](https://github.com/umairmoinuddin/scoped-rag-eval) | [Model release review](https://github.com/umairmoinuddin/model-release-review) |
| --- | --- |
| [![Enterprise policy retrieval](previews/scoped-rag-eval.png)](https://github.com/umairmoinuddin/scoped-rag-eval) | [![Model release review](previews/model-release-review.png)](https://github.com/umairmoinuddin/model-release-review) |
| Five vocabulary mappings recover three missed answers while preserving all seven required abstentions in a 16-case suite. | One simulated disclosure blocks a canary despite 15 correct decisions out of 16. Inspect approval and withdrawal rules. |

| [Cold-chain incident replay](https://github.com/umairmoinuddin/cold-chain-replay) | [Voice turn lab](https://github.com/umairmoinuddin/voice-turn-lab) |
| --- | --- |
| [![Cold-chain incident replay](previews/cold-chain-replay.png)](https://github.com/umairmoinuddin/cold-chain-replay) | [![Voice turn lab](previews/voice-turn-lab.png)](https://github.com/umairmoinuddin/voice-turn-lab) |
| The baseline asked for review for the wrong reason in 1,980 of 5,040 synthetic arrival orders. [Replay the correction](https://github.com/umairmoinuddin/cold-chain-replay/raw/refs/heads/main/walkthrough.html) and compare the evidence. | Interrupt a browser assistant and see how it prevents an old response from playing after the question changes. |

These independent projects use synthetic fixtures or public research datasets. They contain no customer records. The imaging studies are unsuitable for clinical use.

### [Applied AI evaluation platform](https://github.com/umairmoinuddin/applied-ai-evaluation-platform)

**All 93 regression checks passed. I still recommended holding the retrieval release.**

I built a runner that pins five projects to specific commits and records the evidence behind each result. It checks voice routing, agent tool use, document retrieval, SQL policies and imaging benchmarks.

[![Five regression suites and three retrieval decisions. New questions revealed three misses. One simulated disclosure triggered a separate hold.](https://raw.githubusercontent.com/umairmoinuddin/applied-ai-evaluation-platform/main/release-review.gif)](https://github.com/umairmoinuddin/applied-ai-evaluation-platform#the-release-decision)

The retriever scored **16/16** on familiar questions. On 12 new ones, it missed three documented answers, including “Who approves annual leave?” Adding a reranker changed **zero decisions**. I kept the simpler approach and targeted the matching rule for the next experiment.

Then I simulated one forbidden reply. **15/16 still cleared the 90% threshold.** A separate safety check caught the failure. That’s why I evaluate required refusals independently of the overall score.

[Download the interactive review](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/raw/refs/heads/main/review.html) · [Compare the three strategies](https://github.com/umairmoinuddin/applied-ai-evaluation-platform#the-release-decision) · [Inspect all 93 offline checks](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/report.json)
