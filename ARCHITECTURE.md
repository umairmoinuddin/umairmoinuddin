# Two enterprise AI decisions

[Profile](https://github.com/umairmoinuddin) · [Working routing lab](https://umairmoinuddin.github.io/applied-ai-evaluation-platform/)

These accounts describe my responsibilities at a high level. The linked tests are independent public demonstrations. I omit customer identifiers, internal designs and customer performance figures.

## Sales assistant | How should the same question yield different answers?

**Decision.** A rep asking “What’s in my pipeline?” should get only the accounts they can access. I designed the identity flow and the territory filtering controls. The customer rolled out the assistant. I recommended staging further expansion against questions gathered from the field.

**Trade-off.** Passing more account context to the model could make ambiguous requests easier to interpret, but it would expose records before authorization. I kept the permission decision in the data access path. The implication for operations is that a missing identity must stop the lookup, even if that means an extra verification step.

**How I would review a release.** Replay the same question under two identities with different territories. Reconcile totals against a trusted report with the same time window. Change the entitlement and repeat without clearing caches. Block expansion if any unauthorized record appears. Record the identity decision and reference IDs without logging sensitive rows. Track adoption, unanswered questions and reconciliation errors separately.

**Public evidence.** The [scoped retrieval tests](https://github.com/umairmoinuddin/scoped-rag-eval) cover role, tenant and revision boundaries. The [SQL compiler](https://github.com/umairmoinuddin/governed-text-to-sql/blob/main/semantic.py) rejects unauthorized metrics before execution. Its synthetic context must come from a trusted identity service in a deployment.

## Agent governance | Who can use the tool, and what can it read?

**Decision.** I led an access review across an expanding agent inventory and worked with customer teams on remediation. We separated permission to create or run an agent from permission to read the records reachable through its tools.

**Trade-off.** Disabling an entire agent is a fast containment option. A narrower fix preserves permitted workflows but requires understanding the identity at every hop. I prioritized paths where tool access could extend a user's effective permissions.

**How I would verify the fix.** Start with a permitted request, then run the same operation as a different principal. Test an expired credential, a credential for a different service and a downstream outage. Require the caller to receive a safe failure. Correlate gateway and service traces. If results diverge after an update, stop promotion and restore the previous version before retrying.

**Public evidence.** The [two-service deployment](https://github.com/umairmoinuddin/model-release-review/tree/main/canary) exercises workload credentials and service recovery. The [MCP example](https://github.com/umairmoinuddin/snowflake-incident-investigator/blob/main/agent.py) keeps incident scope outside model-controlled arguments. These tests do not establish a customer's identity federation or adoption figures.
