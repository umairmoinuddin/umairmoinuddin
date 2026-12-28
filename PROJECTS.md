# AI research and evaluation framework | Eight interactive projects

[Profile](https://github.com/umairmoinuddin) · [Evaluation platform](https://github.com/umairmoinuddin/applied-ai-evaluation-platform) · [14 capabilities and their implementations](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/CAPABILITIES.md)

Choose a question and reproduce the decision in your browser. Each exercise uses synthetic examples or published research data. The live pages run interactive simulations or display recorded measurements. The linked Python, JavaScript and SQL implementations provide the underlying experiments.

| If you have… | Start with… | Look for… |
|---|---|---|
| One minute | [Fleet evaluation](#1-fleet-evaluation) | A correct refusal after a restricted read |
| Three minutes | [Filing research](#2-filing-research) | A second run that saves a lookup and verifies the source again |
| Five minutes | [Dispatch](#3-dispatch) and [architecture review](#4-architecture-review) | What the agent may recommend and who owns the decision |
| A technical interview | [CRM scoring](#5-crm-scoring), [cold-chain replay](#6-cold-chain-replay), [voice turns](#7-voice-turns) and [model selection](#8-model-selection) | Regression tests, late evidence, cancellation and performance trade-offs |

## 1. Fleet evaluation

[![15,360 correct answers hid 384 unauthorized reads. Role violations 192, Tenant violations 192, Scoped cache 0 violations. The scoped cache fixed both. A separate retrieval test still blocks release.](https://raw.githubusercontent.com/umairmoinuddin/fleet-evals/main/story.png)](https://umairmoinuddin.github.io/fleet-evals/)

[Open the trace viewer](https://umairmoinuddin.github.io/fleet-evals/) · [Source](https://github.com/umairmoinuddin/fleet-evals/blob/main/fleet.py) · [Results](https://github.com/umairmoinuddin/fleet-evals/blob/main/report.json) · [Tests](https://github.com/umairmoinuddin/fleet-evals/blob/main/test_fleet.py)

**Would you ship a build with every final response correct?** In the cache candidate, choose A0001 and compare Finance prime with Role switch. The tool returns restricted evidence before the answer filter withholds it. Select Scoped patch and repeat. Confirm that the authorized repeat still hits the cache.

| Build | Correct final answers | Fully correct traces | Fleet gate |
|---|---:|---:|---|
| Literal search | 13,824 | 13,824 | Hold |
| Query-only cache | 15,360 | 14,976 | Block |
| Scoped cache | 15,360 | 15,360 | Pass |

**Decision.** Agent tracing and observability revealed 192 role violations and 192 cross-tenant reads. Tool-calling evaluation checks the retrieved record as well as the final text. The patched fleet passes, but the overall release remains **on hold** at 9/12 on a separate retrieval challenge. These are ten ordered probes across 1,536 simulated configurations sharing one code path.

## 2. Filing research

[![Memory saves a lookup on the second run. First run 3 lookups, Save a hint Filing path, Second run 2 lookups. Both runs recheck two years of filings. The replay makes zero model calls.](https://raw.githubusercontent.com/umairmoinuddin/evidence-research-agent/main/story.png)](https://umairmoinuddin.github.io/evidence-research-agent/)

[Open the LangGraph replay](https://umairmoinuddin.github.io/evidence-research-agent/) · [Graph](https://github.com/umairmoinuddin/evidence-research-agent/blob/main/agent.py) · [Evidence study](https://github.com/umairmoinuddin/evidence-research-agent/blob/main/RESEARCH.md) · [Tests](https://github.com/umairmoinuddin/evidence-research-agent/tree/main/tests)

**When should a research agent reuse memory?** In Run 1, inspect the failed summary lookup and replanning step. Switch to Run 2. A stored hint sends the agent to the filing sooner. It still reads both years before comparing R&D as a share of revenue.

**Decision.** Remember where to look, then recheck the facts. The replay goes from three tool calls to two with zero model calls. A separate learned classifier accepted five incomplete comparisons in one of three training runs. Deterministic evidence checks remain mandatory. The filing monitor and optional Snowflake Cortex integration require separate setup.

## 3. Dispatch

[![Which orders can the warehouse still hold? Already held $480K, Departed $320K, Still staged $240K. Of $1.04M affected, only $240K still needs a hold request.](https://raw.githubusercontent.com/umairmoinuddin/enterprise-ontology-semantic-layer/main/story.png)](https://umairmoinuddin.github.io/enterprise-ontology-semantic-layer/)

[Advance the dispatch clock](https://umairmoinuddin.github.io/enterprise-ontology-semantic-layer/) · [MCP server](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer/blob/main/dispatch/server.py) · [Failure tests](https://github.com/umairmoinuddin/enterprise-ontology-semantic-layer/blob/main/test_dispatch.py)

**Which shipments can still be held?** Step through the loading dock events for lot Q17. Follow the physical module through the rack and order line. Compare total affected value with value still staged.

**Decision.** Recheck the snapshot before recommending an action. The enterprise ontology links physical and financial records. The MCP connector presents bounded evidence to the agent. Only a human can act on the recommendation. Dollar values are simulated exposure.

## 4. Architecture review

[![Who can approve the rollout? Missing proof 8 of 9, Verify revocation 9 of 9, Next decision Human review. Complete evidence opens human review. Approval stays with the reviewer.](https://raw.githubusercontent.com/umairmoinuddin/scaled-genai-architect/main/story.png)](https://umairmoinuddin.github.io/scaled-genai-architect/)

[Run the SCALED review](https://umairmoinuddin.github.io/scaled-genai-architect/) · [Gate checker](https://github.com/umairmoinuddin/scaled-genai-architect/blob/main/skills/scaled-architect/scripts/check_gates.py) · [Tests](https://github.com/umairmoinuddin/scaled-genai-architect/blob/main/test_review.py)

**Can an assistant answer after access is revoked?** Inspect the simulated failed revocation. Load the complete example and clear one evidence field. Download the JSON record and validate it using the Python checker.

**Decision.** A missing owner, test or evidence reference holds the review. Nine complete gates advance the proposal to human review. The checklist checks completeness only. Reviewers still have to establish that the evidence is trustworthy.

## 5. CRM scoring

[![The same lead wins with the wrong score. Count every event 20 points, Deduplicate 10 points. A duplicate reply pushes Avery over the HOT threshold.](https://raw.githubusercontent.com/umairmoinuddin/snowflake-spec-driven-development/main/story.png)](https://umairmoinuddin.github.io/snowflake-spec-driven-development/)

[Change the scoring contract](https://umairmoinuddin.github.io/snowflake-spec-driven-development/) · [Specification](https://github.com/umairmoinuddin/snowflake-spec-driven-development/blob/main/spec.json) · [SQL](https://github.com/umairmoinuddin/snowflake-spec-driven-development/tree/main/sql) · [Regression tests](https://github.com/umairmoinuddin/snowflake-spec-driven-development/blob/main/test_regressions.py)

**Can the winner be right for the wrong reason?** Keep the duplicate reply and switch the demo weight from 15 to 8. Avery leads both lists, but the naive score doubles from 10 to 20 and incorrectly crosses the HOT threshold.

**Decision.** Use deterministic graders for score, status and evidence as well as rank. The browser simulates the East tenant. The SQL project separately checks tenant boundaries and conflicting event payloads.

## 6. Cold-chain replay

[![A late reading breaks the alert window. Minute 5 High, Minute 10 · late Low, Minute 15 High. Replay withdraws the alert and preserves the original decision.](https://raw.githubusercontent.com/umairmoinuddin/cold-chain-replay/main/story.png)](https://umairmoinuddin.github.io/cold-chain-replay/)

[Step through delayed readings](https://umairmoinuddin.github.io/cold-chain-replay/) · [Replay logic](https://github.com/umairmoinuddin/cold-chain-replay/blob/main/replay.py) · [Study](https://github.com/umairmoinuddin/cold-chain-replay/blob/main/study.json)

**Should an earlier alert be withdrawn?** Compare the original timeline with the corrected timeline after a delayed low reading arrives. Inspect both the action and the supporting time window.

**Decision.** Preserve the original decision and record the correction. Across 5,040 orderings of one fixture, discarding older events returned the correct action with incorrect evidence 1,980 times. This exhaustive replay measures a specific failure mode without estimating real-world frequency.

## 7. Voice turns

[![Can a stale answer reach playback? First request Lost badge, Interruption Laptop return, Badge callback Discard. The turn ID check discards the late badge result before playback.](https://raw.githubusercontent.com/umairmoinuddin/voice-turn-lab/main/story.png)](https://umairmoinuddin.github.io/voice-turn-lab/)

[Interrupt an answer](https://umairmoinuddin.github.io/voice-turn-lab/) · [Turn controller](https://github.com/umairmoinuddin/voice-turn-lab/blob/main/turns.js) · [Tests](https://github.com/umairmoinuddin/voice-turn-lab/blob/main/turns.test.js) · [Receiver experiment](https://github.com/umairmoinuddin/livekit-customer-360/blob/main/receiver.py)

**Can a canceled reply still reach the user?** Leave speech off. Submit the badge question and immediately click Interrupt. Ask about returning a laptop and inspect the event log. The lab adds a 700 ms delay so you can interrupt a pending lookup.

**Decision.** Check the turn ID at every callback. Application cancellation and receiver playback are distinct measurements. In a separate LiveKit loopback experiment the last signal reached a second participant about 80 ms after cancellation at p95.

## 8. Model selection

[![Three models fit a 0.35 ms budget. CNN 0.428 ms, Dense 0.343 ms, Residual 0.274 ms, MBConv 0.265 ms. The CNN has the highest mean AUROC but misses the cutoff. Research only.](https://raw.githubusercontent.com/umairmoinuddin/imaging-model-tradeoffs/main/story.png)](https://umairmoinuddin.github.io/imaging-model-tradeoffs/)

[Explore inference trade-offs](https://umairmoinuddin.github.io/imaging-model-tradeoffs/) · [Measurements](https://github.com/umairmoinuddin/imaging-model-tradeoffs/blob/main/performance.csv) · [Evaluation](https://github.com/umairmoinuddin/imaging-model-tradeoffs/blob/main/evaluation.py)

**Which model meets the latency budget?** Start at 0.35 ms and change the p95 ceiling. Compare eligible models and then change the hypothetical CPU price. The explorer uses saved measurements.

**Decision.** Evaluate the latency constraint alongside quality and external validation. A strong internal score does not establish transfer to another dataset. This project is for research only.

## Research extensions

- **Multi-agent concurrency and OpenAI Agents SDK.** Compare [scripted worker traces](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/acceleration/worker-trace.jsonl) with a separate [live local Llama benchmark](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/FIELD.md).
- **Human-in-the-loop evaluation with deterministic and model-based graders.** Compare two [LLM-as-a-Judge runs](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/PANEL.md) with the rule. Independent human ratings remain pending.
- **Prompt injection testing, MCP and connector architecture.** Inspect [scoped retrieval tests](https://github.com/umairmoinuddin/scoped-rag-eval/blob/main/test_prompt_injection.py) and [read-only incident tools](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/agent.py).
- **Mechanistic interpretability and feature steering.** The [SmolLM2 intervention study](https://github.com/umairmoinuddin/governed-text-to-sql/tree/main/open_weights) reports weak reconstruction as well as observed answer changes.
- **Reinforcement fine-tuning, constitutional DPO and sparse autoencoders.** Review the [small-model studies](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/acceleration/POST_TRAINING.md) alongside the [bounded research loop and simulated safeguards](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/acceleration/oversight.py).

## Six research experiments

Select a chart for the underlying study or measurement code.

### [Multi-agent concurrency and local inference](https://github.com/umairmoinuddin/applied-ai-evaluation-platform)

[![More workers, same 28 of 100 verified. One worker 232–244 ms, Three workers 702–708 ms. Use one worker here. Three increased latency with no gain in accuracy.](https://raw.githubusercontent.com/umairmoinuddin/applied-ai-evaluation-platform/main/story.png)](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/FIELD.md)

### [Mechanistic interpretability and feature steering](https://github.com/umairmoinuddin/governed-text-to-sql)

[![Steering changed unrelated predictions. Seed 11 18 changes, Seed 29 49 changes, Seed 47 2 changes. Effects varied by training seed. Keep permission checks in the compiler.](https://raw.githubusercontent.com/umairmoinuddin/governed-text-to-sql/main/story.png)](https://github.com/umairmoinuddin/governed-text-to-sql/blob/main/README.md)

### [Receiver-side voice evaluation](https://github.com/umairmoinuddin/livekit-customer-360)

[![Audio persisted after the queue cleared. Sender Clear queue, Receiver Signal in 20/20, Last signal · p95 79.96 ms. All 20 interruptions left signal at the receiver. Caller perception is untested.](https://raw.githubusercontent.com/umairmoinuddin/livekit-customer-360/main/story.png)](https://github.com/umairmoinuddin/livekit-customer-360/blob/main/receiver.py)

### [Kubernetes canary and rollback](https://github.com/umairmoinuddin/model-release-review)

[![Did rollback restore the expected route? Policy image REPORT, Forced outage 503 · REVIEW, After rollback REPORT. The probe checks the response after rollback on the same boundary input.](https://raw.githubusercontent.com/umairmoinuddin/model-release-review/main/story.png)](https://github.com/umairmoinuddin/model-release-review/blob/main/canary/README.md)

### [Retrieval baselines](https://github.com/umairmoinuddin/scoped-rag-eval)

[![BM25 found evidence for 51 more queries. Term overlap 194 / 300, BM25 245 / 300. The 17-point gain measures ranking. Access checks run separately.](https://raw.githubusercontent.com/umairmoinuddin/scoped-rag-eval/main/story.png)](https://github.com/umairmoinuddin/scoped-rag-eval/blob/main/EXTERNAL.md)

### [Incident routing and generalization](https://github.com/umairmoinuddin/snowflake-incident-investigator)

[![112 of 112 dropped to zero on unseen delays. Original suite 112 / 112, Retrain without Upstream, Delay holdout 0 / 10. Removing upstream delays from training exposed a gap across all three seeds.](https://raw.githubusercontent.com/umairmoinuddin/snowflake-incident-investigator/main/story.png)](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/transfer.json)

[Autonomous AI research loops and recursive self-improvement safeguards](https://github.com/umairmoinuddin/applied-ai-evaluation-platform/blob/main/acceleration/oversight.py) are simulated with bounded proposals and review controls.
