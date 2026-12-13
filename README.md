# engineering manifesto

code is cheap now. being right isn't.

none of these principles are new. we've always known how to make software easier to change, but the work to do so competes with shipping features.

what's changed is the cost of enforcing them: use agents to make the codebase less difficult, not just to navigate it. use intelligence to reduce the intelligence the next change requires.

**the need** over the request ([1](principles.md#1-understand-the-use-not-the-request))

**one owner** over convenient copies ([2](principles.md#2-every-decision-has-one-owner))

**decided once** over judged every time ([3](principles.md#3-judgement-interprets-code-decides))

**checks** over instructions ([5](principles.md#5-make-correctness-independent-of-the-author), [7](principles.md#7-turn-failures-into-tests))

**measured outcomes** over reported intentions ([4](principles.md#4-make-correctness-cheap), [6](principles.md#6-verify-outcomes-not-intentions))

**deleting** over adding ([8](principles.md#8-reduce-the-cost-of-the-next-change))

**decisions** over progress reports ([9](principles.md#9-protect-human-attention))

that is, while there is value in the items on the right, i value the items on the left more.

## try it on your repo

paste this into a coding agent at the root of a repo:

```text
Audit every file of agent-facing text (AGENTS.md, rules, skills, docs written
for agents). Classify each claim: restates the code (delete), could be a check
(convert, then delete), judgement (keep if short), or wrong (fix or delete).
Verify a sample of concrete claims against the code. Report bytes per bucket.
Read-only.
```

on one repo it flagged 40% of the agent docs for removal. more [prompts](prompts.md).

## more

- [principles](principles.md): how to notice each one is broken, enforce it, and when to revisit it.
- [prompts](prompts.md): prompts that find where a codebase hurts.
- [briefs](briefs.md): how to hand the fix to an agent.
- [incremnt](incremnt.md): the evidence, from one app.

## license

CC BY 4.0, see [LICENSE](LICENSE).
