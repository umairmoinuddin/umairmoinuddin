# Hi, I’m Umair Moinuddin 👋

**Principal Technical Architect at Snowflake · Applied AI Architecture & Forward Deployed Engineering**

I’ve spent more than 20 years working with enterprise data. At Snowflake, I work with customers to take AI assistants from a pilot to a rollout. I often start by asking whether two people who ask the same question should see the same answer.

I help teams decide when an AI system can act, when it should ask for clarification and when to stop a rollout. My work spans enterprise data, agent integrations and model evaluation.

I advise executives on which AI projects to pursue and work alongside engineers to build them. I also mentor teams on troubleshooting and production readiness.

[Enterprise AI at Work](#enterprise-ai-at-work) · [Engineering leadership](#engineering-leadership) · [Interactive projects](#interactive-projects) · [Healthcare gallery](#healthcare-research) · [AI research](#ai-research-and-evaluation)

[**Open full-width portfolio ↗**](https://umairmoinuddin.github.io/umairmoinuddin/) · [Try the routing lab](https://umairmoinuddin.github.io/applied-ai-evaluation-platform/) · [Research and evaluation framework](https://github.com/umairmoinuddin/applied-ai-evaluation-platform) · [LinkedIn](https://www.linkedin.com/in/moinuddinumair/)

## Enterprise AI at Work

The examples below describe my work with customer teams. I built the public experiments independently using synthetic or public data.

[Two architecture case studies with public verification examples](https://github.com/umairmoinuddin/umairmoinuddin/blob/main/ARCHITECTURE.md)

### How I kept sales pipeline answers within each rep’s territory

![Verify the rep’s identity and filter accounts by territory before displaying the pipeline.](https://raw.githubusercontent.com/umairmoinuddin/umairmoinuddin/main/previews/enterprise-sales.svg)

Two reps could ask “What’s in my pipeline?” and need different answers. I designed identity propagation and territory filters so each rep could see only their accounts. I recommended expanding access in stages using questions from the field. Snowflake applied those policies before the assistant saw the records. The customer rolled out the assistant.

### How I reviewed what an agent could read

![Inventory agents, trace tool access, rank risks and apply controls.](https://raw.githubusercontent.com/umairmoinuddin/umairmoinuddin/main/previews/enterprise-access.svg)

Could an employee use an agent to read a record they couldn’t open directly? I led a review of tool permissions and worked with customer teams to separate permission to run an agent from permission to read the underlying records. I traced the caller’s permissions through each tool to the underlying data and prioritized fixes where that path could expand access.

### How I designed a check for Customer 360 answers

![Match accounts, define shared metrics and compare assistant totals with Power BI.](https://raw.githubusercontent.com/umairmoinuddin/umairmoinuddin/main/previews/enterprise-customer.svg)

A sales team needs to know whether it can trust a revenue total. I designed a reconciliation test against Power BI. For the same rep, account and period, both systems must agree to the cent. The design and synthetic demo are complete. Production verification is pending. If the totals differ, I’d check account matching, reporting periods and metric definitions before expanding access.

## Start here — Three engineering decisions

### Can a correct answer hide an unauthorized read?

In 15,360 synthetic traces, every final answer was correct, yet the tool made **384 unauthorized reads**. I changed the cache key to include tenant, role and policy revision. The replay caught zero violations after the fix. I still held the release because retrieval passed only 9 of 12 separate cases.

[Inspect a trace](https://umairmoinuddin.github.io/fleet-evals/) · [Cache and grader code](https://github.com/umairmoinuddin/fleet-evals/blob/main/fleet.py) · [Results](https://github.com/umairmoinuddin/fleet-evals/blob/main/report.json)

### Would three workers improve incident routing?

I kept one worker for this local Llama setup. One and three workers each verified **28 of 100 incidents** per run. With three workers, p95 latency rose from 232–244 ms to 702–708 ms.

[Try the routing lab](https://umairmoinuddin.github.io/applied-ai-evaluation-platform/) · [Benchmark code](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/live.py) · [Timing results](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/FIELD.md)

### Would I let a model approve an incident route?

I kept the rule-based check in charge. On a synthetic panel, two local model judges each accepted **all 50 incorrect proposals**. Independent human ratings are still pending.

[Try grading a case](https://umairmoinuddin.github.io/applied-ai-evaluation-platform/review.html) · [Scoring code](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/panel.py) · [Judge comparison](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/PANEL.md)

## Engineering leadership

### How I lead teams through delivery

**Setting priorities at Snowflake.** When a customer wanted to expand access to a sales assistant, I recommended a staged rollout. I used questions from the field to define what the team should test before bringing on more users. [See how I evaluate rollout decisions](https://github.com/umairmoinuddin/umairmoinuddin/blob/main/ARCHITECTURE.md).

**Coordinating engineering teams at Costco Wholesale.** I brought application, infrastructure, security and data engineers together to plan the order of platform changes. I established architecture reviews so teams could weigh reliability, cost and delivery risk together, then reuse decisions across projects.

**Mentoring engineers at Oracle.** I led investigations into performance and reliability incidents and worked with engineers on the fixes. I coached teams on how to isolate a bottleneck, test a change and assess readiness for production.

### How I make decisions visible

| Leadership question | Public example |
|---|---|
| Who owns the rollout decision when a check fails? | [Review a simulated access failure and assign the next test](https://umairmoinuddin.github.io/scaled-genai-architect/) |
| When should a team reverse a release? | [Follow a forced outage through a Kubernetes rollback](https://github.com/umairmoinuddin/model-release-review/tree/main/canary) |

These independent exercises illustrate how I approach engineering decisions. They use public examples and synthetic data.

## Can an agent give the right answer and still violate access rules?

<table>
<tr>
<td width="59%" align="center"><a href="https://umairmoinuddin.github.io/fleet-evals/"><img src="https://raw.githubusercontent.com/umairmoinuddin/fleet-evals/main/story.png" width="100%" alt="15,360 correct answers hid 384 unauthorized reads. Role violations 192, Tenant violations 192, Scoped cache 0 violations. The scoped cache fixed both. A separate retrieval test still blocks release."></a></td>
<td width="41%"><strong>Why I held the release</strong><br><br>In this synthetic fleet, the agent refused to share a record its tool had already read. I changed the cache to respect access boundaries and tested the same requests again. The patch passed all 15,360 traces. I’d still hold the release because a separate retrieval challenge passed only 9 of 12 cases.</td>
</tr>
</table>

[Inspect the trace](https://umairmoinuddin.github.io/fleet-evals/) · [Read the experiment](https://github.com/umairmoinuddin/fleet-evals) · [Explore eight demos and six research experiments](https://github.com/umairmoinuddin/umairmoinuddin/blob/main/PROJECTS.md)

## Interactive projects

| When should an agent reuse memory? | Which shipments can still be held? |
|---|---|
| [![Memory saves a lookup on the second run. First run 3 lookups, Save a hint Filing path, Second run 2 lookups. Both runs recheck two years of filings. The replay makes zero model calls.](https://raw.githubusercontent.com/umairmoinuddin/evidence-research-agent/main/story.png)](https://umairmoinuddin.github.io/evidence-research-agent/) | [![Which orders can the warehouse still hold? Already held $480K, Departed $320K, Still staged $240K. Of $1.04M affected, only $240K still needs a hold request.](https://raw.githubusercontent.com/umairmoinuddin/enterprise-ontology-semantic-layer/main/story.png)](https://umairmoinuddin.github.io/enterprise-ontology-semantic-layer/) |
| [Replay the filing research](https://umairmoinuddin.github.io/evidence-research-agent/) · [LangGraph source](https://github.com/umairmoinuddin/evidence-research-agent) | [Advance the loading dock clock](https://umairmoinuddin.github.io/enterprise-ontology-semantic-layer/) · [MCP tools](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer) |

| Architecture review | CRM scoring |
|---|---|
| [![Who can approve the rollout? Missing proof 8 of 9, Verify revocation 9 of 9, Next decision Human review. Complete evidence opens human review. Approval stays with the reviewer.](https://raw.githubusercontent.com/umairmoinuddin/scaled-genai-architect/main/story.png)](https://umairmoinuddin.github.io/scaled-genai-architect/) | [![The same lead wins with the wrong score. Count every event 20 points, Deduplicate 10 points. A duplicate reply pushes Avery over the HOT threshold.](https://raw.githubusercontent.com/umairmoinuddin/snowflake-spec-driven-development/main/story.png)](https://umairmoinuddin.github.io/snowflake-spec-driven-development/) |
| [Review the nine gates](https://umairmoinuddin.github.io/scaled-genai-architect/) | [Change the scoring policy](https://umairmoinuddin.github.io/snowflake-spec-driven-development/) |

| Delayed sensor data | Voice interruptions |
|---|---|
| [![A late reading breaks the alert window. Minute 5 High, Minute 10 · late Low, Minute 15 High. Replay withdraws the alert and preserves the original decision.](https://raw.githubusercontent.com/umairmoinuddin/cold-chain-replay/main/story.png)](https://umairmoinuddin.github.io/cold-chain-replay/) | [![Can a stale answer reach playback? First request Lost badge, Interruption Laptop return, Badge callback Discard. The turn ID check discards the late badge result before playback.](https://raw.githubusercontent.com/umairmoinuddin/voice-turn-lab/main/story.png)](https://umairmoinuddin.github.io/voice-turn-lab/) |
| [Replay delayed readings](https://umairmoinuddin.github.io/cold-chain-replay/) | [Interrupt an answer](https://umairmoinuddin.github.io/voice-turn-lab/) |

## Healthcare research

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/medical-imaging-inference-benchmark"><strong>Medical imaging inference benchmark</strong></a><br><br>
<a href="https://github.com/umairmoinuddin/medical-imaging-inference-benchmark"><img src="https://raw.githubusercontent.com/umairmoinuddin/umairmoinuddin/main/previews/medical-imaging-inference-benchmark.png" width="100%" alt="Medical imaging inference benchmark"></a>
<p>The same chest X-ray CNN scored 0.960 AUROC internally and 0.571 externally. Inspect the frozen-model comparison and its limitations.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/imaging-model-tradeoffs"><strong>Imaging model trade-offs</strong></a><br><br>
<a href="https://github.com/umairmoinuddin/imaging-model-tradeoffs"><img src="https://raw.githubusercontent.com/umairmoinuddin/imaging-model-tradeoffs/main/images/pneumoniamnist-test-0.png" width="46%" alt="PneumoniaMNIST chest radiograph"> <img src="https://raw.githubusercontent.com/umairmoinuddin/imaging-model-tradeoffs/main/images/breastmnist-test-0.png" width="46%" alt="BreastMNIST ultrasound"></a>
<p>Three of four chest models met the pooled 0.35 ms CPU limit. None met it in all five windows. <a href="https://umairmoinuddin.github.io/imaging-model-tradeoffs/">Adjust the latency budget</a> to compare the alternatives.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/clinical-quality-audit"><strong>Clinical quality audit</strong></a><br><br>
<p align="center"><a href="https://github.com/umairmoinuddin/clinical-quality-audit"><img src="https://raw.githubusercontent.com/umairmoinuddin/clinical-quality-audit/main/ward.jpg" width="50%" alt="Empty patient room at the NIH Clinical Research Center"></a></p>
<p>One correction changes a denominator from 100 to 40. The revised SQL withheld all five synthetic reports with incomplete keys.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/umairmoinuddin/medical-device-replay"><strong>Medical device replay</strong></a><br><br>
<a href="https://github.com/umairmoinuddin/medical-device-replay"><img src="https://raw.githubusercontent.com/umairmoinuddin/medical-device-replay/main/hospital-monitor.jpg" width="100%" alt="Hospital bedside monitor photographed by Tony Webster"></a>
<p>A message without an ID made the next valid reading look late. The revised replay passed all 11 synthetic scenarios.</p>
</td>
</tr>
</table>

*For research only. [Image credits and licenses](https://github.com/umairmoinuddin/umairmoinuddin/blob/main/IMAGE-CREDITS.md)*

## Three engineering decisions you can inspect

The public projects use synthetic examples and public research data, separate from customer systems.

### 1. When should an agent stop?

[![More workers, same 28 of 100 verified. One worker 232–244 ms, Three workers 702–708 ms. Use one worker here. Three increased latency with no gain in accuracy.](https://raw.githubusercontent.com/umairmoinuddin/applied-ai-evaluation-platform/main/story.png)](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/FIELD.md)

[Run the live demo](https://umairmoinuddin.github.io/applied-ai-evaluation-platform/) · [Model training](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/train_browser.py) · [Concurrency benchmark](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/FIELD.md)

The browser model disagreed with the routing policy on **314 of 7,104** unseen combinations. Select **Load reporting incident**, simulate a quality tool timeout and retry the same incident. The agent withholds its recommendation when evidence disappears.

In a separate local Llama experiment, one and three workers each verified only 28 of 100 distinct incidents per run. Three workers more than doubled p95 latency. I’d keep the single worker on this setup.

### 2. Can perfect accuracy hide a failure?

[![112 of 112 dropped to zero on unseen delays. Original suite 112 / 112, Retrain without Upstream, Delay holdout 0 / 10. Removing upstream delays from training exposed a gap across all three seeds.](https://raw.githubusercontent.com/umairmoinuddin/snowflake-incident-investigator/main/story.png)](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/transfer.json)

[Incident investigator](https://github.com/umairmoinuddin/snowflake-incident-investigator) · [112-case results](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/evidence.json) · [Family holdouts](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/transfer.json)

A learned policy missed every upstream delay. Reweighting recovered all ten, but a lookup table also scored 112/112. When I removed the entire upstream class before training, the policy scored **0/10 across three seeds**. I’d keep deterministic verification.

### 3. Will an image rollback restore the right response?

[![Did rollback restore the expected route? Policy image REPORT, Forced outage 503 · REVIEW, After rollback REPORT. The probe checks the response after rollback on the same boundary input.](https://raw.githubusercontent.com/umairmoinuddin/model-release-review/main/story.png)](https://github.com/umairmoinuddin/model-release-review/tree/main/canary)

The test removed a downstream service to force an outage. After rollback, the same request returned the expected route. [Inspect the recovery test](https://github.com/umairmoinuddin/model-release-review/tree/main/canary).

## AI research and evaluation

[![Steering changed unrelated predictions. Seed 11 18 changes, Seed 29 49 changes, Seed 47 2 changes. Effects varied by training seed. Keep permission checks in the compiler.](https://raw.githubusercontent.com/umairmoinuddin/governed-text-to-sql/main/story.png)](https://github.com/umairmoinuddin/governed-text-to-sql)

[Open-weight feature steering](https://github.com/umairmoinuddin/governed-text-to-sql/tree/main/open_weights) · [Kubernetes rollout and traces](https://github.com/umairmoinuddin/model-release-review/tree/main/canary) · [Independent retrieval benchmark](https://github.com/umairmoinuddin/scoped-rag-eval/blob/main/EXTERNAL.md)

| Retrieval baselines | Voice cancellation |
|---|---|
| [![BM25 found evidence for 51 more queries. Term overlap 194 / 300, BM25 245 / 300. The 17-point gain measures ranking. Access checks run separately.](https://raw.githubusercontent.com/umairmoinuddin/scoped-rag-eval/main/story.png)](https://github.com/umairmoinuddin/scoped-rag-eval/blob/main/EXTERNAL.md) | [![Audio persisted after the queue cleared. Sender Clear queue, Receiver Signal in 20/20, Last signal · p95 79.96 ms. All 20 interruptions left signal at the receiver. Caller perception is untested.](https://raw.githubusercontent.com/umairmoinuddin/livekit-customer-360/main/story.png)](https://github.com/umairmoinuddin/livekit-customer-360/blob/main/receiver.py) |

| Study | Finding |
|---|---|
| [Mechanistic interpretability and feature steering](https://github.com/umairmoinuddin/governed-text-to-sql) | A sparse feature shifted the intended score and changed up to 49 unrelated predictions. |
| [LLM-as-a-Judge and human review](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/PANEL.md) | Two local models accepted all 50 incorrect proposals. Independent human ratings are pending. |
| [Scoped retrieval](https://github.com/umairmoinuddin/scoped-rag-eval) | Both methods withheld 32/32 blocked requests. On the separate SciFact benchmark, BM25 beat word overlap by 17 percentage points at rank 10. |
| [Voice support](https://github.com/umairmoinuddin/livekit-customer-360) | The sender queue cleared, yet a second LiveKit participant still received signal for 80 ms at p95 on loopback. |
| [Release review](https://github.com/umairmoinuddin/model-release-review) | After [12,288 requests in a disposable Kubernetes cluster](https://github.com/umairmoinuddin/model-release-review/actions/runs/52261245467#summary-161615367755), a forced outage triggered a hold. Image rollback restored the expected route. |

[14 research topics with code](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/CAPABILITIES.md) · [93 historical regression checks at pinned revisions](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/report.json) · [SCALED architecture guide](https://github.com/umairmoinuddin/scaled-genai-architect)
