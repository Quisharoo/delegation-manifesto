# prompts

prompts that find where a codebase hurts. paste one into a coding agent at the root of a repo. each names the principle it serves and, where i've run it, what it found. the [playbook](playbook.md) says what to do with the findings; [briefs](briefs.md) say how to hand the fix to an agent.

## what makes these work

- **ask about evidence, not opinion.** "rank by how often it changed" works. "what's wrong with my code" gets generic advice.
- **separate big work from friction.** an expensive change isn't a problem if the work was big. the waste is the rest.
- **ask for the cause in the code or tooling,** not in the agent's behaviour. that is what turns a finding into a structural fix.
- **require cited evidence:** file and line, error text, counts.
- **keep it read-only, with a fixed output,** so findings compare across runs and become tasks.
- **set targets that force structural change.** a target you can hit by tuning gets tuned. a target you can't gets redesigned.

## @poteto

### ambitious targets

> make this 100x faster
> delete half the codebase without breaking anything
> turn every bug we've ever fixed into a property test
> find all implicit invariants, formally prove them or find counterexamples

[source](https://x.com/poteto/status/2126754224843473374). serves 4, 7 and 8. none of these can be met by tuning, which is the point: each forces a question about structure. not yet run here as written.

### replace agent-facing prose with checks

audit every piece of agent-facing text in the repo. classify each claim as restating the code (delete), mechanically enforceable (turn it into a lint, type or test, then delete the prose) or an irreducible judgement call (keep, if short). then, before keeping what's left, run a blinded comparison: the same real tasks with full instructions, domain-only instructions and minimal instructions, three fresh runs each, graded on the diffs alone, with the rule for what to delete written down before the runs. [the full prompt](https://x.com/poteto/status/2128595523787431957). serves 5 and the enforcement ladder.

**what it found** (classification step only, on a repo with 476 kb of agent-facing text):

- about 40% could go: text restating the code, rules a test already enforced, and claims that were wrong.
- what went wrong was descriptions. a page listing the app's structure was wrong on 22 of its 24 checkable claims. a page read in more than a hundred sessions named a formula version three behind the code and a model setting that didn't exist.
- what stayed right was reasoning. decision records were wrong on 0 of 29 claims.
- several rules already had checks, and nobody had deleted the prose that explained them.
- the cheapest check to add: every function or type named in backticks in agent docs must still exist. it would have caught about 45 of the drifts.

the blinded comparison is the expensive half, and the half i haven't run yet.

## @twostraws

### adversarial bug hunt, in three steps

> 1. Examine this project thoroughly, looking for bugs. Treat it as an adversarial review using as many subagents as you want. When an issue comes back, double-check it's correct, and add checked issues to a list.
> 2. When all agents have finished, walk me through each issue one at a time, giving me reproduction steps so I can verify.
> 3. For all bugs I report as verified, write a failing test proving the bug exists, fix the issue, check your work carefully, then run the test again to verify it's resolved.

[source](https://x.com/twostraws/status/2108180654982586413). serves 6 and 7. step 2 spends human attention only where it counts: confirming a bug is real. not yet run here.

## @kunchenguid

### nightly audit of what slowed you down

> audit my development work in the last 24h, identify bottlenecks that slowed down my velocity, and propose improvements

[source](https://x.com/kunchenguid/status/2112245086725841047). run it on a schedule, overnight. serves 4 and 8. the next prompt is the same idea with the evidence made explicit.

## mine

### where agents struggle

```text
Read the coding-agent session logs for this repo from the last 30 days. Link each
session to the merged PRs it produced. Rank the changes by cost relative to their
size. For the top 5, read the transcript and split the cost into "the work was
genuinely big" and "friction". For each kind of friction, name the cause in the
code or tooling, not the agent's behaviour, with evidence (file, error line, how
often). Then name the structural fix that would make the next similar change
cheaper. Read-only.
```

serves 8 and 9. needs the agents' logs on disk; Claude Code and Codex keep them locally, and tools such as [decant](https://github.com/dosu-ai/decant) index them.

**what it found:**

- the most expensive sessions weren't hard code. they were long-running sessions re-reading a huge context: one coordinated other agents for a day and a half, made no edits, and spent about half its calls polling.
- one "expensive" change wasn't: most of its session was unrelated work done after the PR was opened. measure cost between events, not per session.
- real friction: test waits that failed with no element named, so each failure meant searching a 22,000-line log; simulator tests that failed by the dozen on a non-canonical device without saying so; main already red, repaired inside unrelated changes; a type with two owners.

### what made the best sessions work

```text
From the same session logs, find the sessions that landed the most merged work per
unit of cost. Check whether the output was valuable or just volume (one-line
changes, file moves). For the top 4, read the opening prompt and the shape of the
work. What did they share? Cite evidence. Read-only.
```

serves 1 and 9. **what it found:** the productive sessions were set up before they started. they began from a measured baseline, worked from a written brief that cited a decision already made and defined done, kept each slice in a fresh short context, and had a check loop measured in seconds. the expensive ones made those decisions as they went, in one ever-growing context. that brief is in [briefs](briefs.md).

### second owners

```text
Find decisions that live in more than one place: duplicated types, constants,
rules, lists or explanations that could disagree. For each, show both locations,
whether they already disagree, and which one should own it. Rank by how often
both copies changed in the last 90 days. Read-only.
```

serves 2. not yet run here as written.

### failures that don't name the fix

```text
Find checks, tests and scripts whose failures don't say what to do: bare
assertions, "failed", exit codes with no message, errors that only point to a
log. Rank by how often they failed recently. For the top 5, write the failure
message that would have named the fix. Read-only.
```

serves 5. not yet run here as written.

### judgement made again every time

```text
Find places where code re-decides something already settled: regex or keyword
matching over free text, a model choosing values code could compute, the same
judgement made on every request. For each, say what would record the decision
once: data, a type, constrained output. Read-only.
```

serves 3. not yet run here as written.

## @jumperz

### rebuild it from first principles, three ways

study the project until you understand its purpose and constraints, then imagine the code never existed. design three competing replacements (radical simplicity, maximum performance, and the one you'd choose to ship and maintain), prove them with isolated experiments rather than reasoning, and compare each against what exists. the deliverable says which current decisions are necessary, which are avoidable, the highest-leverage change, and a migration that keeps everything working. it forbids changing the original project and claiming untested improvements. [the full prompt](https://x.com/jumperz/status/2128095648108970158).

serves 1 and 8 at the scale of the whole system: the only prompt here that questions the architecture rather than the code. expensive, so run it before a rewrite, not every week. not yet run here.
