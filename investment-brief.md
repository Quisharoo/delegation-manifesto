# where to spend intelligence

pick one recent piece of work. follow it from the request to the moment someone knew it had worked. include the steps an experienced person took without thinking.

## what did the work ask of you?

- **judgement.** two reasonable people could disagree. give them time to decide.
- **knowledge.** somebody already knew the answer. put it where the question comes up.
- **coordination.** two copies had to agree. find out who can change the answer and whether both copies could come from there.
- **verification.** somebody had to establish a fact. make the evidence easy to get.
- **compensation.** somebody worked around a limitation. what would it take to remove it?

the same step can do several jobs. before you remove a review, find out who learns from it.

## the brief

a few lines will do. use them if the choice is difficult.

1. what outcome matters, and whose judgement does it need?
2. where does the work get difficult? what have you seen, how often, and what are you guessing?
3. what's the smallest change worth trying? compare its upkeep with carrying on as you are.
4. how will you repeat the work and check the outcome? whose work might get harder?
5. if it works, what can you stop doing?

if you decide to go ahead, [hand over the work](briefs.md).

## a worked example

looking back at [one decision in the incremnt workout logger](incremnt.md#what-changed):

1. **outcome.** an engineer changing the rule needs to know whether it still gives the expected answer. deciding what the answer ought to be takes judgement.
2. **recurring cost.** checking that answer took 34.23 seconds on a warm machine. the test had to build and launch the app even though the rule used no interface. the case study doesn't say how often the test ran.
3. **choice.** live with the wait or move the rule into the shared package. the move leaves an obligation to check that the app still uses the rule correctly.
4. **proof.** the same decision took 3.10 seconds to check in the package. that measures one feedback loop. we still need the cost of the move to work out when it pays for itself.
5. **what went away.** launching the app to check the rule in isolation. we still need to test the app.

[the next experiment](incremnt.md#the-next-experiment) asks whether someone unfamiliar with the change can do the whole job more cheaply.
