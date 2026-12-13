# engineering manifesto

code is cheap now. being right isn't.

none of these principles are new. what has changed is the cost of enforcing them.

we've always known that software should be simple, deterministic where possible, easy to change and cheap to verify. the work to make it that way has always competed with shipping features. ai changes that trade-off.

rather than continually teaching agents to navigate a difficult codebase, use them to make the codebase less difficult.

use intelligence to reduce the amount of intelligence the next change requires.

**the need** over the request ([1](principles.md#1-understand-the-use-not-the-request))

**one owner** over convenient copies ([2](principles.md#2-every-decision-has-one-owner))

**decided once** over judged every time ([3](principles.md#3-judgement-interprets-code-decides))

**checks** over instructions ([5](principles.md#5-make-correctness-independent-of-the-author), [7](principles.md#7-turn-failures-into-tests))

**measured outcomes** over reported intentions ([4](principles.md#4-make-correctness-cheap), [6](principles.md#6-verify-outcomes-not-intentions))

**deleting** over adding ([8](principles.md#8-reduce-the-cost-of-the-next-change))

**decisions** over progress reports ([9](principles.md#9-protect-human-attention))

that is, while there is value in the items on the right, i value the items on the left more.

## improve the system, not just the agent

```mermaid
flowchart TD
    A["difficult codebase"] --> B["add prompts, skills and context"]
    A --> C["use ai to remove structural friction"]
    B --> D["agent navigates the complexity"]
    C --> E["simpler code, stronger checks, faster feedback"]
    E --> F["every future engineer and agent benefits"]
```

both approaches have value. the second can pay off on every subsequent change, rather than only when the agent follows the instructions.

## the improvement loop

```mermaid
flowchart TD
    A["observe repeated friction"] --> B["find the cause in code or tooling"]
    B --> C["fix the system"]
    C --> D["verify the gain without weakening checks"]
    D --> E["remove superseded workarounds"]
    E --> A
```

use the [prompts](prompts.md) to find friction and the [briefs](briefs.md) to fix it. measure the same task before and after. if a less capable agent or an engineer unfamiliar with the code can now make the change reliably, that's evidence the system improved.

## try it on your repo

paste this into a coding agent at the root of a repo:

```text
Audit every file of agent-facing text (AGENTS.md, rules, skills, docs written
for agents). Classify each claim: restates the code (delete), could be a check
(convert, then delete), judgement (keep if short), or wrong (fix or delete).
Verify a sample of concrete claims against the code. Report bytes per bucket.
Read-only.
```

on one repo it identified about 40% of agent docs as candidates for removal; whether agents perform as well without them still needs a blind test. more [prompts](prompts.md).

## more

- [principles](principles.md): how to notice each one is broken, enforce it, and when to revisit it.
- [prompts](prompts.md): prompts that find where a codebase hurts.
- [briefs](briefs.md): how to hand the fix to an agent.
- [incremnt](incremnt.md): the evidence, from one app.

## license

CC BY 4.0, see [LICENSE](LICENSE).
