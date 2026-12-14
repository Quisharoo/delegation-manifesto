# prompts

prompts that find where a codebase hurts. paste one into a coding agent at the root of a repo. findings from the ones i've run are in [incremnt](incremnt.md#what-the-session-logs-showed); [briefs](briefs.md) hand the fix to an agent.

what makes them work:

- **evidence, not opinion.** "rank by how often it changed" beats "what's wrong with my code".
- **the cause in the code or tooling,** not the agent's behaviour, so the fix is structural.
- **cited evidence and a fixed output,** read-only, so findings become tasks.
- **targets that can't be met by tuning,** like 10x, so they force a question about structure.
- **room to conclude nothing should change.** ask what's ugly but justified; an audit that recommends doing nothing can be the right answer.
- **a follow-up that names the trap,** like "is this more process?", does as much as the opener.

## @poteto

### ambitious targets

> make this 100x faster
> delete half the codebase without breaking anything
> turn every bug we've ever fixed into a property test
> find all implicit invariants, formally prove them or find counterexamples

[source](https://x.com/poteto/status/2126754224843473374). principles 4, 7, 8. not yet run here.

### replace agent-facing prose with checks

classify every claim in the agent-facing text as restating the code (delete), enforceable (make it a lint, type or test, then delete the prose) or judgement (keep if short). then test what's left blind: the same real tasks with full, domain-only and minimal instructions, three fresh runs each, graded on the diffs, with the deletion rule written down first. [full prompt](https://x.com/poteto/status/2128595523787431957). principle 5.

found: 40% of 476 kb of agent docs could go; reasoning stayed accurate, descriptions didn't. the blind test is the expensive half, not yet run.

## @twostraws

### adversarial bug hunt

> 1. Examine this project thoroughly, looking for bugs. Treat it as an adversarial review using as many subagents as you want. When an issue comes back, double-check it's correct, and add checked issues to a list.
> 2. When all agents have finished, walk me through each issue one at a time, giving me reproduction steps so I can verify.
> 3. For all bugs I report as verified, write a failing test proving the bug exists, fix the issue, check your work carefully, then run the test again to verify it's resolved.

[source](https://x.com/twostraws/status/2108180654982586413). principles 6, 7. a person confirms each bug before anything is fixed. not yet run here.

## @kunchenguid

### nightly audit

> audit my development work in the last 24h, identify bottlenecks that slowed down my velocity, and propose improvements

[source](https://x.com/kunchenguid/status/2112245086725841047). principles 4, 8. run it overnight. the next one adds the evidence.

## mine

the ones that changed the most in a week. they're short, ambitious and conversational; the follow-ups did as much work as the opener.

### 10x faster to build

> How can we make local development, especially when we need to use things like simulators or Xcode, 10 times faster? We want it so quick and so cheap to build with this project.

then: *"is this more process, or smart engineering?"* and *"yes, without adding more process or unnecessary over-engineering."* principles 4, 8.

found: compiler feedback on app edits came down to seconds, and logic moved out of the app so its tests run without launching a simulator. an unreachable code path was deleted on the way.

### 10x faster to use

> Make every app interaction 10x faster, and smoother, and 10x more enjoyable to use.

then: *"forget the owners, assume nothing is being done about it"* and *"any measurements missing that make this harder to achieve?"* principles 1, 4.

found: it measured before it touched anything, added real-device hang and launch reporting, then made six focused fixes: the coach's answer starts streaming sooner, social actions apply locally first, feed cards stop re-rendering on unrelated changes.

### rebuild it with no status quo bias

> Assume a weaker model wrote most of this code and made poor architecture, implementation and product calls. Audit it, critique it, and design the optimal greenfield approach with zero status quo bias.

then: *"how do we get there?"* and *"do 1 now."* principles 2, 8. a short, provocative version of @jumperz's rebuild below.

found: the second training-plan generator had no reason to exist. its replacement moved plan generation into the shared engine and deleted the old generator.

### what's half finished?

> big changes in the codebase this week, anything left half finished?

then: *"you own this, proceed."* principles 8, 9.

found: a feature that had landed in pieces. seven changes finished it end to end, with a test harness to see it working.

### take stock

> Take stock of today, what would you do?

then: *"do that. let's get back to 100% health."* principle 9. run it at the end of a busy day; it finds what's red, stuck or orphaned.

### where agents struggle

```text
Read the coding-agent session logs for this repo from the last 30 days. Link each
session to the merged changes it produced. Rank the changes by cost relative to
their size. For the top 5, read the transcript and split the cost into "the work
was genuinely big" and "friction". For each kind of friction, name the cause in
the code or tooling, with evidence, and the structural fix. Read-only.
```

principles 8, 9. needs the agents' logs on disk; [decant](https://github.com/dosu-ai/decant) indexes them. found: the cost was huge contexts re-read, not hard code.

### follow-ups that earn their place

- *"what here looks wrong but is right?"* balances a prompt that assumes the code is bad.
- *"is this more process, or smart engineering?"* stops an agent answering a speed problem with a checklist.
- *"forget the owners, assume nothing is being done"* stops it deferring to work that may never happen.
- *"any measurements missing that make this harder?"* makes it measure before it fixes.
- *"is this worth it?"* makes it weigh the cost of its own plan.
- *"you own this, proceed."* hands over the decision, not just the task.

## @jumperz

### rebuild it three ways

imagine the code never existed. design three replacements (radical simplicity, maximum performance, the one you'd ship and maintain), prove them with isolated experiments, and compare each against what exists. deliver which decisions are necessary, the highest-leverage change, and a migration that keeps everything working. [full prompt](https://x.com/jumperz/status/2128095648108970158).

principles 1, 8, at the scale of the system. run it before a rewrite, not weekly. not yet run here.

## where to spend intelligence

try these on one recent piece of work. these are new prompts, without measured results yet.

### follow the work

> trace one ordinary task from the request to the evidence that it worked. cite the steps where someone had to remember an exception, reconcile two answers, wait or ask for help. which steps needed judgement? where are you guessing?

### question the instructions

> pick an instruction people or agents use repeatedly. what does it protect? what would have to change for us to delete it? give the strongest reason to keep it.

### reconsider an old decision

> find an improvement we previously decided was too expensive. cite the original reason. compare what it costs today to make and maintain the change with what it costs to keep working around the problem. whose work gets harder?

if there's a promising candidate, ask for a short [investment brief](investment-brief.md#the-brief). leave room to recommend doing nothing.

> have we made the system easier to work with, or have we made ourselves better at working around it?
