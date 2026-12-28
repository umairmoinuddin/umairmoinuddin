## Hi, I’m Umair Moinuddin 👋

I’m a **Principal Technical Architect at Snowflake** with more than 20 years in enterprise data. I help teams take AI assistants from pilot to production.

I co-built a sales assistant that went live for **2,000+ field reps**, led a security assessment covering **1,500+ AI agents**, and designed a Customer 360 assistant that shares metric definitions with Power BI. [Read the three project stories](#enterprise-ai-work).

`Applied AI architecture` · `Forward-deployed engineering` · `Snowflake` · `Evaluation and governance`

### Enterprise AI work

#### Scaling a sales assistant to 2,000+ field reps

**Situation** — A small pilot answered sales questions, but a wider rollout meant every rep needed answers limited to their territory.<br>
**Task** — I needed to show that the team could expand access while keeping responses fast and traceable.<br>
**Action** — I co-built the assistant, carried each rep’s identity into Snowflake and enforced territory access on the underlying tables. I made access tests and answer quality part of each rollout decision.<br>
**Result** — The assistant went live for more than 2,000 reps. Response time averaged about one second across roughly 32,000 production queries.

#### Reviewing access across 1,500+ AI agents

**Situation** — Agent creation was outpacing individual security reviews.<br>
**Task** — I needed a consistent way to determine which data and tools each agent could reach.<br>
**Action** — I traced access from the user through each agent and its tools to the data. I used OWASP and MITRE ATLAS to organize the review and separated permissions for building, running and monitoring agents.<br>
**Result** — I assessed more than 1,500 agents and delivered a reusable access model and prioritized remediation plan.

#### Designing a Customer 360 assistant that sales teams could check

**Situation** — Five AI use cases were competing for investment. Only one had a connected data source.<br>
**Task** — I needed to choose a starting point and give sales teams a way to check the assistant’s answers against their dashboard.<br>
**Action** — I started with account identity, designed a supervisor that routes questions to specialists and put the assistant and Power BI on one semantic view with shared access rules.<br>
**Result** — I delivered a reusable design and a synthetic demo kit. Before launch, the assistant must match the dashboard to the cent for the same account and reporting period.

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
<a href="https://github.com/umairmoinuddin/medical-device-replay"><img src="https://raw.githubusercontent.com/umairmoinuddin/medical-device-replay/main/bedside-monitor.png" width="100%" alt="AI-generated bedside monitor and gateway"></a>
<p>What if an older reading arrives twice after a newer one? Replay five messages to separate delays, duplicates and ordering faults.</p>
</td>
</tr>
</table>

*Research only. The radiographs and ultrasound enlarge test image 0 from PneumoniaMNIST and BreastMNIST. [Yang et al. and original data credits](https://github.com/umairmoinuddin/medical-imaging-inference-benchmark/blob/main/DATA.md) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [NIH patient room](https://commons.wikimedia.org/wiki/File:Patient_room_with_hospital_bed.jpg) by Diane A. Reid, NCI, public domain. The audit uses fictional counts. The bedside monitor is an AI-generated illustration.*

### Selected projects

#### [Enterprise Ontology & Semantic Layer for AI Agents](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer)

**How did an equipment subtotal reach $350 when total net revenue was $290?** One headset qualified through two category paths. I kept both paths for audit and counted the order once. The corrected subtotal was **$220**. The ontology and a recursive SQL baseline agreed on all 14 synthetic cases.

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

**“Who approves annual leave?”** The answer was in the policy, but the assistant stayed silent. It had passed all 16 original tests. When I tried 12 new questions, it missed three answers.

[![Twelve paired cases show where aliases recovered three answers and reranking added none](https://raw.githubusercontent.com/umairmoinuddin/applied-ai-evaluation-platform/main/challenge.png)](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/paired.json)

**I recommended holding the release.** Reranking changed none of the 12 decisions. The matching rule still required every query term to appear in one record. My next test is whether relaxing that rule recovers the missed answers while preserving all five required refusals.

[Read the evaluation](https://github.com/umairmoinuddin/applied-ai-evaluation-platform#the-release-decision) · [Inspect the 12 synthetic cases](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/challenge.json) · [Explore 93 regression checks across five projects](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/report.json)
