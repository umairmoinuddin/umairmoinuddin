## Hi, I’m Umair Moinuddin 👋

I work on **applied AI architecture** for enterprise teams. I’m interested in the decisions that determine whether an assistant can be trusted with a real workflow. Which records can it read? When should it withhold an answer? What happens when new evidence arrives?

`Applied AI architecture` · `Forward-deployed engineering` · `Snowflake` · `Evaluation and governance`

### How I approach a deployment

- **Start with a decision.** Define who acts on the answer and what a wrong answer would cost.
- **Make access explicit.** Scope retrieval and SQL to the user’s permissions before returning evidence.
- **Test what changes.** Recheck assumptions when a policy changes, an approval expires or a model sees a new population.

### Selected projects

| Project | What you can inspect |
| --- | --- |
| [Enterprise policy retrieval](https://github.com/umairmoinuddin/scoped-rag-eval) | Two tenants use the same policy names. Five vocabulary mappings recover three missed answers on a 16-case synthetic suite while preserving all seven expected abstentions. |
| [Governed text-to-SQL](https://github.com/umairmoinuddin/governed-text-to-sql) | A constrained compiler asks for clarification on “revenue” and keeps the tenant out of the prompt. Includes local SQLite tests and an optional Snowflake adapter. |
| [Medical imaging evaluation](https://github.com/umairmoinuddin/medical-imaging-inference-benchmark) | A frozen chest X-ray model scored 0.960 AUROC on a screened benchmark and 0.571 on an external dataset. The analysis explores what that drop means for deployment. |
| [Model release review](https://github.com/umairmoinuddin/model-release-review) | One simulated disclosure blocks a canary even with 15 correct decisions out of 16. Explore the approval and withdrawal logic. |
| [Cold-chain incident replay](https://github.com/umairmoinuddin/cold-chain-replay) | An out-of-order reading changes an earlier alert. Replay the events and compare final assessments across 100 shuffled sequences. |
| [Voice turn lab](https://github.com/umairmoinuddin/voice-turn-lab) | Interrupt a browser assistant mid-request and see how it prevents an old answer from playing after the question changes. |

**Where to start** — Follow the [retrieval results](https://github.com/umairmoinuddin/scoped-rag-eval/blob/main/results.json) into the [release policy](https://github.com/umairmoinuddin/model-release-review/blob/main/review.py). The first project measures which answers improved. The second asks whether that evidence justifies a limited rollout.

These are independent portfolio experiments. Five use synthetic examples. The imaging benchmark uses public research datasets and is unsuitable for clinical use.
