# engineering manifesto

code is cheap now. being right isn't.

**the need** over the request ([1](principles.md#1-understand-the-use-not-the-request))

**one owner** over convenient copies ([2](principles.md#2-every-decision-has-one-owner))

**decided once** over judged every time ([3](principles.md#3-judgement-interprets-code-decides))

**checks** over instructions ([5](principles.md#5-make-it-effortless-for-an-agent-to-use), [7](principles.md#7-turn-failures-into-tests))

**measured outcomes** over reported intentions ([4](principles.md#4-make-correctness-cheap), [6](principles.md#6-verify-outcomes-not-intentions))

**deleting** over adding ([8](principles.md#8-reduce-the-cost-of-the-next-change))

**decisions** over progress reports ([9](principles.md#9-protect-human-attention))

that is, while there is value in the items on the right, i value the items on the left more.

## try it on your repo

paste one of these into a coding agent at the root of your repo. each one is read-only and ends in a ranked list you can act on.

```text
Find decisions that live in more than one place: duplicated types, constants,
rules, lists or explanations that could disagree. For each, show both locations,
whether they already disagree, and which one should own it. Rank by how often
both copies changed in the last 90 days. Read-only.
```

```text
Find checks, tests and scripts whose failures don't say what to do: bare
assertions, "failed", exit codes with no message, errors that only point to a
log. Rank by how often they failed recently. For the top 5, write the failure
message that would have named the fix. Read-only.
```

```text
Audit every file of agent-facing text (AGENTS.md, rules, skills, docs written
for agents). Classify each claim: restates the code (delete), could be a check
(convert, then delete), judgement (keep if short), or wrong (fix or delete).
Verify a sample of concrete claims against the code. Report bytes per bucket.
Read-only.
```

the third one, run on a real repo, found 40% of the agent docs could go. more in [prompts](prompts.md).

## more

- [principles](principles.md): each one with how to notice it's broken, how to enforce it, an example, and when to revisit it.
- [prompts](prompts.md): prompts that find where a codebase hurts, mine and other people's, with what they found.
- [playbook](playbook.md): what you notice, which principle it breaks, and the strongest fix.
- [briefs](briefs.md): how to hand the fix to an agent.
- [incremnt](incremnt.md): how these principles rearchitected a training app in one week.

## license

CC BY 4.0, see [LICENSE](LICENSE).
