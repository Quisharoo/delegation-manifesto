# briefs

a [prompt](prompts.md) finds the problem; a brief hands one agent the outcome, what it owns and where it stops, and leaves the method to it. the cheapest productive sessions i measured all started this way.

## a slice

one agent, one fresh session, a few small changes.

```md
# BRIEF-<task>: <the result, in one line>

Task: <id>. Decision: <link to the decision record>. Inputs: <notes, reports>.

## outcome
1. <an end state anyone can observe, and what it unblocks>
2. <the check that proves it>

## you own
<paths or areas>. slicing and deletions are yours. several small changes.

## boundaries
- not yours: <area>, owned by <task>.
- <what must keep working>

## push back
if the decision is wrong here, argue it on the task with evidence, and carry on.

## report
changes made, what moved, open questions. findings go on the task.
```

the decision is cited, not reopened (3). done is observable (6). one owner (2). boundaries are the gates it can't weaken; inside them it decides. push back keeps the need in view (1). the report leads with decisions (9).

## an epic

the same shape over weeks. the best one i've written was for ci speed:

- **goal:** feedback on a change in under 1 minute at the median and 2 at the 95th percentile, on the machines we have, timed from the push, failures included.
- **rules:** never hide failures (no retries, wider timeouts or skips). never check less. tooling lines go down. one small change at a time, with before and after numbers.
- **measure first:** split recent runs into waiting, setup and running; fix the biggest part first.
- **budgets report, not fail:** failing on time adds red runs that product code didn't cause.
- **delete on evidence:** label every fixed test failure as a real regression or a change detector for two weeks, then delete the detectors.
- **done when:** both targets hold for two weeks, with tooling lines below where they started.

the rules matter most: they stop an agent from hitting the number by hiding failures.
