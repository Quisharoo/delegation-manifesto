# playbook

what you notice, which [principle](principles.md) it breaks, and the strongest fix. every row came from a real repo. look up the symptom when something is slow, confusing or keeps breaking; the fix is a direction, not a recipe.

## ownership and decisions

| you notice | principle | strongest fix |
|---|---|---|
| the same type, constant or list in two places | 2 | delete one; the other imports or re-exports it |
| the same fix shipped twice, once per copy | 2 | one owner that both callers use; until then, a test that the copies agree |
| an explanation disagrees with the value it explains | 2 | write the explanation from the rule's own data |
| a status table in a doc beside the task tracker | 2 | keep the facts in the doc and the status in the tracker |
| keyword or regex matching decides what someone meant | 3 | constrained output: the model picks from typed options |
| a model writes a number that code could compute | 3 | code computes it; the model points at the input |
| a rule lives in prose and keeps being broken | 3, 5 | a check whose failure names the rule and the fix, then delete the prose |

## verification

| you notice | principle | strongest fix |
|---|---|---|
| a logic change with no ui needs the whole app built to verify | 4 | move the logic into the package whose tests run in seconds |
| tests fail by the dozen on one device and pass on another | 4, 5 | refuse to run on the wrong device, or fail naming the right one; pin the clock |
| a failure says "assertion failed" and you search a long log | 5 | one helper whose failure prints what was missing and what was there |
| an error says no but not what to do | 5 | the error names the fix |
| "done" is reported by the thing that did it | 6 | take the confirmation from the system: fetched main, the uploaded build, a measurement |
| main was already red before your change | 7 | every scheduled check has an owner who is alerted when it fails |
| a test is retried until it passes | 7 | treat the retry as a bug; reproduce the conditions |
| a bug comes back after being fixed | 7 | the fix adds the test that reproduces the original conditions |

## agent-facing text

| you notice | principle | strongest fix |
|---|---|---|
| a doc names a function or type that no longer exists | 5 | a check that every name in backticks still exists |
| a doc lists files, counts or structure | 5 | generate it from the code, or delete it |
| prose explains a rule that a test already enforces | 5 | delete the prose; the test's failure message carries the reason |
| a changelog in the agent's instructions | 5 | delete it; the history is in version control |
| a doc never opened in a month of sessions | 5 | delete it |

## cost and attention

| you notice | principle | strongest fix |
|---|---|---|
| one change costs far more than similar ones | 8 | read the session, find the friction, fix it structurally; never set a budget |
| the old path kept beside the new one | 8 | delete it in the same change |
| an agent polls other agents or ci for hours | 9 | workers send a completion event; the coordinator wakes on it |
| one session keeps growing until it's re-reading a huge context every turn | 9 | one slice per session; hand off with notes before the context gets large |
| you ask "how's it going?" to find out something merged | 9 | report each outcome unprompted, decision first |
| a report leads with what was done | 9 | lead with what was decided and what needs a person |

## adding a row

add a row only when you've seen the symptom and the fix worked. if the fix was prose, it isn't a row yet.
