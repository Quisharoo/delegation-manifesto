# the delegation manifesto

execution is cheap now. attention isn't.

this started as engineering principles — code is cheap now, being right isn't — but the principles are about delegated work anywhere: agents, teams, households. engineering is the first worked example, because code gives the strongest enforcement mechanisms and therefore the clearest evidence.

none of these principles are new. the work to follow them has always competed with shipping features; what's changed is its cost: use agents to make the codebase less difficult, not to navigate it. use intelligence to reduce the intelligence the next change requires.

**the need** over the request ([1](principles.md#1-understand-the-use-not-the-request))

**one owner** over convenient copies ([2](principles.md#2-every-decision-has-one-owner))

**decided once** over judged every time ([3](principles.md#3-judgement-interprets-code-decides))

**checks** over instructions ([5](principles.md#5-make-it-effortless-for-an-agent-to-use), [7](principles.md#7-turn-failures-into-tests))

**measured outcomes** over reported intentions ([4](principles.md#4-make-correctness-cheap), [6](principles.md#6-verify-outcomes-not-intentions))

**deleting** over adding ([8](principles.md#8-reduce-the-cost-of-the-next-change))

**decisions** over progress reports ([9](principles.md#9-protect-human-attention))

that is, while there is value in the items on the right, i value the items on the left more.

## try it on your repo

ask a coding agent, at the root of a repo:

> How can we make local development 10 times faster? We want it so quick and so cheap to build with this project.

when it answers, ask: *"is this more process, or smart engineering?"* on one repo, that pair got compiler feedback on app edits down to seconds, and logic tests running without a simulator. more [prompts](prompts.md).

## more

- [principles](principles.md): how to notice each one is broken, enforce it, and when to revisit it.
- [prompts](prompts.md): prompts that find where a codebase hurts.
- [briefs](briefs.md): how to hand the fix to an agent.
- [incremnt](incremnt.md): the evidence, from one app.

## how it's made

ai agents write and maintain this repo, as they do the codebase it describes. the principles, decisions and evidence are mine; most of the words aren't. changes go through pull requests like any other code.

## license

CC BY 4.0, see [LICENSE](LICENSE).
