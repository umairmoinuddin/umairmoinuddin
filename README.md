## Hi, I’m Umair Moinuddin 👋

I work on **applied AI architecture** for enterprise teams. I’m interested in the decisions that determine whether an assistant can be trusted with a real workflow. Which records can it read? When should it withhold an answer? What happens when new evidence arrives?

`Applied AI architecture` · `Forward-deployed engineering` · `Snowflake` · `Evaluation and governance`

### How I approach a deployment

- **Start with a decision.** Define who acts on the answer and what a wrong answer would cost.
- **Make access explicit.** Scope retrieval and SQL to the user’s permissions before returning evidence.
- **Test what changes.** Recheck assumptions when a policy changes, an approval expires or a model sees a new population.

### Selected projects

#### Agents and Snowflake

| [Claude Agent SDK incident investigator](https://github.com/umairmoinuddin/snowflake-incident-investigator) | [Customer 360 voice support](https://github.com/umairmoinuddin/livekit-customer-360) |
| --- | --- |
| [![Claude Agent SDK incident investigator](previews/snowflake-incident-investigator.png)](https://github.com/umairmoinuddin/snowflake-incident-investigator) | [![Customer 360 voice support](previews/livekit-customer-360.png)](https://github.com/umairmoinuddin/livekit-customer-360) |
| A source is three minutes old and its report is 55 minutes old. Two scoped tools help decide who should investigate. All six SQL cases matched in Snowflake. | A LiveKit worker checks consent and delivery freshness before speaking. Try changing tenants or interrupting an answer. |

| [Spec-driven development in Snowflake](https://github.com/umairmoinuddin/snowflake-spec-driven-development) | [Governed text-to-SQL](https://github.com/umairmoinuddin/governed-text-to-sql) |
| --- | --- |
| [![Spec-driven development in Snowflake](previews/snowflake-spec-driven-development.png)](https://github.com/umairmoinuddin/snowflake-spec-driven-development) | [![Governed text-to-SQL](previews/governed-text-to-sql.png)](https://github.com/umairmoinuddin/governed-text-to-sql) |
| A duplicate CRM reply changes the first sales call. Run two scoring policies and two deliberate failures in a single worksheet. | Gross revenue is $320 and net revenue is $290. The compiler asks which one the user means before executing a scoped query. |

#### Healthcare and model evaluation

| [Medical imaging inference benchmark](https://github.com/umairmoinuddin/medical-imaging-inference-benchmark) | [Imaging model trade-offs](https://github.com/umairmoinuddin/imaging-model-tradeoffs) |
| --- | --- |
| [![Medical imaging inference benchmark](previews/medical-imaging-inference-benchmark.png)](https://github.com/umairmoinuddin/medical-imaging-inference-benchmark) | [![Imaging model trade-offs](previews/imaging-model-tradeoffs.png)](https://github.com/umairmoinuddin/imaging-model-tradeoffs) |
| The same chest X-ray CNN scored 0.960 AUROC internally and 0.571 externally. Inspect the frozen-model comparison and its limitations. | Explore 4,000 CPU measurements across eight model and dataset combinations. Change the latency target to see which models fit. |

| [Clinical quality audit](https://github.com/umairmoinuddin/clinical-quality-audit) | [Medical device replay](https://github.com/umairmoinuddin/medical-device-replay) |
| --- | --- |
| [![Clinical quality audit](previews/clinical-quality-audit.png)](https://github.com/umairmoinuddin/clinical-quality-audit) | [![Medical device replay](previews/medical-device-replay.png)](https://github.com/umairmoinuddin/medical-device-replay) |
| One correction changes a denominator from 100 to 40. See how the SQL handles duplicate submissions and conflicting revisions. | A message arriving 16 seconds late was out of order. A 40-second delay was in order. Replay both sequences. |

*Research only. The X-ray preview enlarges PneumoniaMNIST test image 0. [Yang et al. and original data credits](https://github.com/umairmoinuddin/medical-imaging-inference-benchmark/blob/main/DATA.md) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

#### Reliability and governance

| [Enterprise policy retrieval](https://github.com/umairmoinuddin/scoped-rag-eval) | [Model release review](https://github.com/umairmoinuddin/model-release-review) |
| --- | --- |
| [![Enterprise policy retrieval](previews/scoped-rag-eval.png)](https://github.com/umairmoinuddin/scoped-rag-eval) | [![Model release review](previews/model-release-review.png)](https://github.com/umairmoinuddin/model-release-review) |
| Five vocabulary mappings recover three missed answers while preserving all seven required abstentions in a 16-case suite. | One simulated disclosure blocks a canary despite 15 correct decisions out of 16. Inspect approval and withdrawal rules. |

| [Cold-chain incident replay](https://github.com/umairmoinuddin/cold-chain-replay) | [Voice turn lab](https://github.com/umairmoinuddin/voice-turn-lab) |
| --- | --- |
| [![Cold-chain incident replay](previews/cold-chain-replay.png)](https://github.com/umairmoinuddin/cold-chain-replay) | [![Voice turn lab](previews/voice-turn-lab.png)](https://github.com/umairmoinuddin/voice-turn-lab) |
| A late reading retracts an alert. Replay the timeline across 100 shuffled sequences. | Interrupt a browser assistant and see how it prevents an old response from playing after the question changes. |

These independent projects use synthetic fixtures or public research datasets. They contain no customer records. The imaging studies are unsuitable for clinical use.
