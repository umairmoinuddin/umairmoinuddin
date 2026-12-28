# Umair Moinuddin

**Principal Technical Architect at Snowflake · Applied AI Architecture & Forward Deployed Engineering**

I help teams decide when an AI system can act, when it should ask for clarification and when to stop a rollout. My work spans enterprise data, agent integrations and model evaluation.

[Try the routing lab](https://umairmoinuddin.github.io/applied-ai-evaluation-platform/) · [Research and evaluation framework](https://github.com/umairmoinuddin/applied-ai-evaluation-platform) · [LinkedIn](https://www.linkedin.com/in/moinuddinumair/)

## Can an agent give the right answer and still violate access rules?

[![15,360 correct answers hid 384 unauthorized reads. Role violations 192, Tenant violations 192, Scoped cache 0 violations. The scoped cache fixed both. A separate retrieval test still blocks release.](https://raw.githubusercontent.com/umairmoinuddin/fleet-evals/main/story.png)](https://umairmoinuddin.github.io/fleet-evals/)

[Inspect the trace](https://umairmoinuddin.github.io/fleet-evals/) · [Read the experiment](https://github.com/umairmoinuddin/fleet-evals) · [Explore eight demos and six research experiments](https://github.com/umairmoinuddin/umairmoinuddin/blob/main/PROJECTS.md)

In this synthetic fleet, the agent refused to share a record its tool had already read. I changed the cache to respect access boundaries and tested the same requests again. The patch passed all 15,360 traces. I’d still hold the release because a separate retrieval challenge passed only 9 of 12 cases.

## Two decisions to try in your browser

| When should an agent reuse memory? | Which shipments can still be held? |
|---|---|
| [![Memory saves a lookup on the second run. First run 3 lookups, Save a hint Filing path, Second run 2 lookups. Both runs recheck two years of filings. The replay makes zero model calls.](https://raw.githubusercontent.com/umairmoinuddin/evidence-research-agent/main/story.png)](https://umairmoinuddin.github.io/evidence-research-agent/) | [![Which orders can the warehouse still hold? Already held $480K, Departed $320K, Still staged $240K. Of $1.04M affected, only $240K still needs a hold request.](https://raw.githubusercontent.com/umairmoinuddin/enterprise-ontology-semantic-layer/main/story.png)](https://umairmoinuddin.github.io/enterprise-ontology-semantic-layer/) |
| [Replay the filing research](https://umairmoinuddin.github.io/evidence-research-agent/) · [LangGraph source](https://github.com/umairmoinuddin/evidence-research-agent) | [Advance the loading dock clock](https://umairmoinuddin.github.io/enterprise-ontology-semantic-layer/) · [MCP tools](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer) |

[Architecture review](https://umairmoinuddin.github.io/scaled-genai-architect/) · [CRM scoring](https://umairmoinuddin.github.io/snowflake-spec-driven-development/) · [Delayed sensor data](https://umairmoinuddin.github.io/cold-chain-replay/) · [Voice interruptions](https://umairmoinuddin.github.io/voice-turn-lab/)

## Enterprise AI work

[Two architecture case studies with public verification examples](ARCHITECTURE.md)

- **Sales assistant.** I designed identity propagation and territory filters so each rep could see only their accounts. I recommended expanding access in stages using questions from the field.
- **Agent governance.** I led a review of tool permissions and worked with customer teams to separate permission to run an agent from permission to read the underlying records.
- **Customer 360.** I designed a reconciliation test against Power BI. For the same rep, account and period, both systems must agree to the cent. The design and synthetic demo are complete. Production verification is pending.

## Three engineering decisions you can inspect

The public projects use synthetic examples and public research data, separate from customer systems.

### 1. When should an agent stop?

[Run the live demo](https://umairmoinuddin.github.io/applied-ai-evaluation-platform/) · [Model training](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/train_browser.py) · [Concurrency benchmark](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/FIELD.md)

The browser model disagreed with the routing policy on **314 of 7,104** unseen combinations. Select **Load reporting incident**, simulate a quality tool timeout and retry the same incident. The agent withholds its recommendation when evidence disappears.

In a separate local Llama experiment, one and three workers each verified only 28 of 100 distinct incidents per run. Three workers more than doubled p95 latency. I’d keep the single worker on this setup.

### 2. Can perfect accuracy hide a failure?

[Incident investigator](https://github.com/umairmoinuddin/snowflake-incident-investigator) · [112-case results](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/evidence.json) · [Family holdouts](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/transfer.json)

A learned policy missed every upstream delay. Reweighting recovered all ten, but a lookup table also scored 112/112. When I removed the entire upstream class before training, the policy scored **0/10 across three seeds**. I’d keep deterministic verification.

### 3. Will an image rollback restore the right response?

[![Did rollback restore the expected route? Policy image REPORT, Forced outage 503 · REVIEW, After rollback REPORT. The probe checks the response after rollback on the same boundary input.](https://raw.githubusercontent.com/umairmoinuddin/model-release-review/main/story.png)](https://github.com/umairmoinuddin/model-release-review/tree/main/canary)

## AI research and evaluation

[![Steering changed unrelated predictions. Seed 11 18 changes, Seed 29 49 changes, Seed 47 2 changes. Effects varied by training seed. Keep permission checks in the compiler.](https://raw.githubusercontent.com/umairmoinuddin/governed-text-to-sql/main/story.png)](https://github.com/umairmoinuddin/governed-text-to-sql)

[Open-weight feature steering](https://github.com/umairmoinuddin/governed-text-to-sql/tree/main/open_weights) · [Kubernetes rollout and traces](https://github.com/umairmoinuddin/model-release-review/tree/main/canary) · [Independent retrieval benchmark](https://github.com/umairmoinuddin/scoped-rag-eval/blob/main/EXTERNAL.md)

| Study | Finding |
|---|---|
| [Mechanistic interpretability and feature steering](https://github.com/umairmoinuddin/governed-text-to-sql) | A sparse feature shifted the intended score and changed up to 49 unrelated predictions. |
| [LLM-as-a-Judge and human review](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/PANEL.md) | Two local models accepted all 50 incorrect proposals. Independent human ratings are pending. |
| [Scoped retrieval](https://github.com/umairmoinuddin/scoped-rag-eval) | Both methods withheld 32/32 blocked requests. On the separate SciFact benchmark, BM25 beat word overlap by 17 percentage points at rank 10. |
| [Voice support](https://github.com/umairmoinuddin/livekit-customer-360) | The sender queue cleared, yet a second LiveKit participant still received signal for 80 ms at p95 on loopback. |
| [Release review](https://github.com/umairmoinuddin/model-release-review) | After [12,288 requests in a disposable Kubernetes cluster](https://github.com/umairmoinuddin/model-release-review/actions/runs/52261245467#summary-161615367755), a forced outage triggered a hold. Image rollback restored the expected route. |

[14 research topics with code](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/CAPABILITIES.md) · [93 historical regression checks at pinned revisions](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/report.json) · [SCALED architecture guide](https://github.com/umairmoinuddin/scaled-genai-architect)

## Healthcare research

[Imaging benchmark](https://github.com/umairmoinuddin/medical-imaging-inference-benchmark) · [Inference trade-offs](https://github.com/umairmoinuddin/imaging-model-tradeoffs) · [Clinical quality audit](https://github.com/umairmoinuddin/clinical-quality-audit) · [Device event replay](https://github.com/umairmoinuddin/medical-device-replay)
