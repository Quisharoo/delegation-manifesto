# prompts

prompts that find where a codebase hurts. paste one into a coding agent at the root of a repo. findings from the ones i've run are in [incremnt](incremnt.md#what-the-session-logs-showed); [briefs](briefs.md) hand the fix to an agent.

what makes them work:

- **evidence, not opinion.** "rank by how often it changed" beats "what's wrong with my code".
- **the cause in the code or tooling,** not the agent's behaviour, so the fix is structural.
- **cited evidence and a fixed output,** read-only, so findings become tasks.
- **targets that can't be met by tuning,** so they force a question about structure.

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

### where agents struggle

```text
Read the coding-agent session logs for this repo from the last 30 days. Link each
session to the merged changes it produced. Rank the changes by cost relative to
their size. For the top 5, read the transcript and split the cost into "the work
was genuinely big" and "friction". For each kind of friction, name the cause in
the code or tooling, with evidence, and the structural fix. Read-only.
```

principles 8, 9. needs the agents' logs on disk; [decant](https://github.com/dosu-ai/decant) indexes them. found: the cost was huge contexts re-read, not hard code. measure cost between events, not per session.

### what made the best sessions work

```text
From the same logs, find the sessions that landed the most merged work per unit
of cost. Discard volume that isn't value (one-line changes, file moves). For the
top 4, read the opening prompt and the shape of the work. What did they share?
Read-only.
```

principles 1, 9. found: a measured baseline, a brief citing a decision already made, a fresh context per slice.

### second owners

```text
Find decisions that live in more than one place: duplicated types, constants,
rules or explanations that could disagree. Show both locations, whether they
already disagree, and which should own it. Rank by how often both changed in
the last 90 days. Read-only.
```

principle 2. not yet run here as written.

### failures that don't name the fix

```text
Find checks, tests and scripts whose failures don't say what to do: bare
assertions, "failed", errors that only point to a log. Rank by how often they
failed recently. For the top 5, write the message that names the fix. Read-only.
```

principle 5. not yet run here as written.

### judgement made every time

```text
Find code that re-decides something already settled: regex or keyword matching
over free text, a model choosing values code could compute. For each, say what
would record the decision once: data, a type, constrained output. Read-only.
```

principle 3. not yet run here as written.

## @jumperz

### rebuild it three ways

imagine the code never existed. design three replacements (radical simplicity, maximum performance, the one you'd ship and maintain), prove them with isolated experiments, and compare each against what exists. deliver which decisions are necessary, the highest-leverage change, and a migration that keeps everything working. [full prompt](https://x.com/jumperz/status/2128095648108970158).

principles 1, 8, at the scale of the system. run it before a rewrite, not weekly. not yet run here.
