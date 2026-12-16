---
name: delegation
description: Use the nine principles of the delegation manifesto to investigate recurring engineering friction in a repository, apply the principles to a change or PR review, or reflect on a completed agent session. Use when asked to apply the manifesto, assess readiness for autonomous changes, or identify avoidable implementation, verification and review work.
license: CC-BY-4.0
---

# Delegation

Read [all nine principles](references/principles.md) relative to this skill. Work in the user's target project. You own the outcome, not the manifesto: the principles are a lens, not instructions. If applying one isn't worthwhile here, say so and don't. The question throughout is what the next contributor and reviewer could safely stop doing, and whether the current design already lets them.

Choose the mode from the request. With no specific task, investigate. Investigation, review and reflection are read-only unless the user asks for changes.

## Start with the work

Read applicable project instructions. Locate the relevant entry point, decision owner and check. Use the project's own terminology and commands. Trace a concrete behaviour from request to observable result before recommending changes. Limit exploration to the task. State any missing context that affects confidence.

Before any principle, answer three questions with evidence observed in this session: what already handles this, who owns it, and how often the problem occurs. Scale the evidence to the cost of the change: a cheap, reversible fix to something you own needs one observed occurrence. For anything larger, without a number for how often, report what you found and recommend nothing. A single failure or review comment is usually fixed once; propose prevention only when it recurs.

Consider all nine principles. Follow the evidence where it matters, including each principle's reason to reconsider. Avoid a checklist of nine findings.

## Investigate

Start with the named area or one ordinary recent change with a clear outcome. Inspect its diff, nearby tests and relevant history. Look for another occurrence before claiming a pattern. Use available review comments, CI timings or session records to check what actually required help, waiting or repeated decisions. A frequently edited file alone proves little.

Ask what would have to be true for a newcomer to repeat the change safely. Identify what already works and the strongest reason to keep the current design.

## Apply

Establish the intended outcome and risks. For one piece of feedback or one failure, the default is to fix it. Find the existing source of truth and the cheapest trustworthy check. For a review, examine the diff and report concrete issues with locations and consequences. For implementation, make the smallest authorised change, run relevant checks and explain what they establish. Preserve necessary integration and human checks. Keep unrelated improvements separate.

## Reflect

Use the actual session. Which step required rediscovery, correction, waiting or reviewer judgement? Which instruction could a constraint, shared definition or executable check replace? Separate observed effort from guesses about others. If no session is available, say so and offer a history-based investigation.

## Report

Lead with the result. If nothing warrants changing, say so first and why. For worthwhile improvements, cite evidence you read in this session, such as a path and line, commit, test result or observed session step; never cite what you remember but didn't check. Rank by likely recurring effort or risk removed relative to upkeep. State the smallest intervention, who bears the cost, and how to repeat the task to verify the benefit without losing coverage. Distinguish measured results from estimates.
