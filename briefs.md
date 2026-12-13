# briefs

how to hand a fix to an agent. a [prompt](prompts.md) finds the problem; a brief gives one agent the outcome, what it owns and where it stops. the method is left to the agent.

the cheapest productive agent sessions i measured all started this way: a decision already made, an outcome that could be observed, and a fresh session per slice. the expensive ones made those decisions as they went.

## a slice

one agent, one session, a few small changes.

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
- <what must keep working, e.g. released apps>
- <the evidence rule, e.g. list every changed output as a fix or intended>

## push back
if the decision is wrong here, argue it on the task with evidence, and carry on.

## report
changes made, what moved, open questions. findings go on the task.
```

why each part is there:

- **decision** points at a record instead of reopening it (3).
- **outcome** is observable, so done is a fact, not a report (6).
- **you own** gives one owner (2) and leaves the method to the agent.
- **boundaries** are the gates it can't weaken. everything inside them is its call.
- **push back** keeps "understand the need" alive inside a brief (1).
- **report** is decision first (9).

## an epic

the same shape, scaled to weeks. the strongest one i've written was for ci speed:

- **goal, with a definition:** feedback on a change in under 1 minute at the median and 2 at the 95th percentile, on the machines we already have, timed from the push, failures included.
- **rules for every change:** never hide failures (no retries, wider timeouts or skipped tests); never check less; tooling lines go down, or the change says what it replaces; one small change at a time, with before and after numbers from real runs.
- **measure first:** add the number to the weekly scoreboard, then split recent runs into waiting, setup and running, and fix the biggest part first.
- **budgets that report, not fail:** a job over budget opens a task; failing on time would add red runs that product code didn't cause.
- **delete on evidence:** for two weeks, label every fixed test failure as a real regression or a test that only detected change, then delete the change detectors.
- **done when:** both targets hold for two weeks in a row, with tooling lines below where they started.

every principle shows up: the need (1), measured outcomes (4, 6), checks that can't be weakened (5, 7), deleting (8). the rules section is the part that matters most: it's what stops an agent from hitting the number by hiding failures.
