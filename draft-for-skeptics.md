# spend intelligence differently

if you're skeptical about ai writing code, you're probably right about some of it.

it produces plausible changes faster than anyone can check them. a five-minute change can take two hours to understand and review, and that cost lands on the people who know the system best. if "adopting ai" means those people spend their days reviewing more output, resisting it is the sensible response.

this isn't asking you to trust it more.

## what you've always wanted

every team has the same list. each decision lives in one place. tests tell you in seconds whether a change worked. nobody has to remember "always update both files". the runbook is unnecessary because the system won't let you get it wrong.

we've known how to build these for decades. we didn't, because removing a problem cost more than living with it. so we hired careful people, wrote things down, and relied on someone remembering. a lot of what holds your systems up is your own care.

that trade-off has moved. investigating, restructuring and verifying are now cheap enough to spend on the system itself, not just on the next feature.

## the idea

**use intelligence to reduce the intelligence the next change requires.**

every time an agent works in your codebase it finds out what's hard: what was difficult to find, to change, to check, what it had to remember. we usually keep the diff and throw that away. use it twice. once to do the work, once to make the next piece of work need less judgement, from anyone.

## try it, on your terms

pick a codebase you know well. paste this into any agent:

> read this codebase as a new contributor with no memory who has to make a typical change. don't edit anything. tell me where the work asks for more intelligence than it should: things you'd have to remember, copies of one decision that must stay in sync, checks that are slow or manual, rules that live in docs instead of code. for each, point to evidence in the repo, say whether the difficulty is inherent or accidental, and propose the smallest fix and what it costs to maintain. prefer the strongest mechanism: remove it, make it impossible, generate it, automate the check, and only then document it. rank by future effort saved. say what you're unsure about. concluding that nothing is worth changing is a fine answer.

you're the judge. it only reads and proposes. what it gets wrong tells us something too.

## what the prompt is looking for

it isn't magic. it checks for five things, and you may disagree with any of them.

1. **one owner per decision.** if changing your mind means editing three places, the system is relying on someone's memory.
   *revisit if* coordinating one owner costs more than letting copies diverge on purpose.

2. **decided things get enforced, not remembered.** rules belong in types, checks and generators, not in docs people have to recall. judgement is for the genuinely new.
   *revisit if* maintaining the rules costs more than exercising judgement.

3. **checking is fast and doesn't depend on who wrote the change.** you should get a trustworthy answer in seconds, and review should weigh evidence, not reputation.
   *revisit if* fast checks give false confidence, or the evidence misses what experienced reviewers keep catching.

4. **a failure should fix the system, not just the code.** the mistake caught in review should be the last one a human has to catch.
   *revisit if* preventing it adds more complexity than the failure costs.

5. **attention is the scarce thing.** anything that spends senior people's time establishing facts a machine could establish is a cost. so is anything that makes the next change harder.
   *revisit if* reducing people's involvement starts eroding the understanding they need to judge well.

## how we'd know it helped

give someone unfamiliar with the system the same task before and after a change. did they need less help? less to remember? did anyone's work get harder? if we can't show that, we stop.
