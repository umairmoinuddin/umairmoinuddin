# Umair Moinuddin

**Principal Technical Architect at Snowflake · Applied AI Architecture & Forward Deployed Engineering**

I help teams decide when an AI system can act, when it should ask for clarification and when to stop a rollout. My work spans enterprise data, agent integrations and model evaluation.

[Try the routing lab](https://umairmoinuddin.github.io/applied-ai-evaluation-platform/) · [Research and evaluation framework](https://github.com/umairmoinuddin/applied-ai-evaluation-platform) · [LinkedIn](https://www.linkedin.com/in/moinuddinumair/)

## Enterprise AI work

- **Sales assistant.** I designed identity propagation and territory filters so each rep could see only their accounts. I recommended expanding access in stages using questions from the field.
- **Agent governance.** I led a review of tool permissions and worked with customer teams to separate permission to run an agent from permission to read the underlying records.
- **Customer 360.** I designed a reconciliation test against Power BI. For the same rep, account and period, both systems must agree to the cent. The design and synthetic demo are complete. Production verification is pending.

## Three engineering decisions you can inspect

These public experiments use synthetic examples, separate from customer systems.

### 1. When should an agent stop?

[Run the live demo](https://umairmoinuddin.github.io/applied-ai-evaluation-platform/) · [Model training](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/train_browser.py) · [Concurrency benchmark](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/FIELD.md)

The browser model disagreed with the routing policy on **314 of 7,104** unseen combinations. Try **Recover**, then simulate a quality tool timeout. The agent withholds its recommendation when evidence disappears.

In a separate local Llama experiment, three concurrent workers verified the same number of proposals as a single worker and increased per-request latency. I’d keep the single worker on this setup.

### 2. Can perfect accuracy hide a failure?

[Incident investigator](https://github.com/umairmoinuddin/snowflake-incident-investigator) · [112-case results](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/evidence.json) · [Family holdouts](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/transfer.json)

A learned policy missed every upstream delay. Reweighting recovered all ten, but a lookup table also scored 112/112. When I removed the entire upstream class before training, the policy scored **0/10 across three seeds**. I’d keep deterministic verification.

### 3. Which shipments can still be stopped?

[Enterprise ontology and MCP tools](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer) · [Download the replay](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer/raw/refs/heads/main/dispatch.html)

A faulty component affects $1.04 million in simulated orders. Only $240,000 is still staged. If a truck leaves while the agent is answering, it withholds the outdated recommendation.

[![Simulated dispatch monitor showing affected orders and the review queue](https://raw.githubusercontent.com/umairmoinuddin/enterprise-ontology-semantic-layer/main/dispatch/preview.png)](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer)

## AI research and evaluation

| Study | Finding |
|---|---|
| [Mechanistic interpretability and feature steering](https://github.com/umairmoinuddin/governed-text-to-sql) | A sparse feature shifted the intended score and changed up to 49 unrelated predictions. |
| [LLM-as-a-Judge and human review](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/PANEL.md) | The local judge accepted all 50 incorrect proposals. Independent human ratings are pending. |
| [Scoped retrieval](https://github.com/umairmoinuddin/scoped-rag-eval) | Aliases improved 54/120 to 85/120. Both methods withheld all 32 blocked requests. |
| [Voice support](https://github.com/umairmoinuddin/livekit-customer-360) | All 20 local audio queues cleared on interruption. Receiver latency remains unmeasured. |
| [Release review](https://github.com/umairmoinuddin/model-release-review) | A local canary rejected owner approval and rolled back after withdrawal. |

[14 research topics with code](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/CAPABILITIES.md) · [93 historical regression checks at pinned revisions](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/report.json) · [SCALED architecture guide](https://github.com/umairmoinuddin/scaled-genai-architect)

## Healthcare research

[Imaging benchmark](https://github.com/umairmoinuddin/medical-imaging-inference-benchmark) · [Inference trade-offs](https://github.com/umairmoinuddin/imaging-model-tradeoffs) · [Clinical quality audit](https://github.com/umairmoinuddin/clinical-quality-audit) · [Device event replay](https://github.com/umairmoinuddin/medical-device-replay)
