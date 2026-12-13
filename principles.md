# the principles behind it

my job is to shape systems so that any engineer (me, a colleague, an agent with no memory) can find the right change, make it in one place and know within seconds whether it worked.

each principle has the same parts:

- **notice:** what you see when it's being broken.
- **enforce it by:** the strongest mechanism that fits.
- **example:** where it came from.
- **revisit if:** something you could observe that would make it wrong, and what to do **instead**.

## 1. understand the use, not the request

understand what someone is trying to achieve before deciding what to build. give engineers the context and authority to solve the actual problem.

- **notice:** the spec describes a solution, not a need. the work shipped and nobody can say who it helped.
- **enforce it by:** judgement. write the need down before the solution, where the work is tracked.
- **example:** the request was a video renderer for exercise demos. the need was demos that look polished and scale to hundreds of exercises, which a renderer doesn't give you.
- **revisit if:** asking why delays more work than it redirects. **instead:** build what's asked, and measure whether it gets used.

## 2. every decision has one owner

each decision has one place where you'd change your mind. explanations come from the same rule, not a separate interpretation of it.

- **notice:** two files change together in most commits. the same fix ships twice. an explanation disagrees with the value it explains.
- **enforce it by:** making a second owner impossible (types, one api that answers the question) or pointless (copies generated from the owner, with a check that fails when they're stale).
- **example:** exercise animations kept their own list of muscles beside the catalog's. the deadlift lit up the quads while the catalog said hamstrings.
- **revisit if:** changes wait on the owner more often than copies drift. **instead:** let copies diverge on purpose, with a test that proves they agree where it matters.

## 3. judgement interprets; code decides

use intelligence where meaning is ambiguous. once the meaning is agreed, enforce it deterministically. don't keep spending intelligence on a problem that's already solved.

- **notice:** keyword or regex matching over free text decides what someone meant. a model picks a number that code could compute. the same judgement is made again on every request.
- **enforce it by:** recording each judgement once, as data the code reads. let the model choose from typed options rather than write values.
- **example:** whether a variant like a paused squat moves the same way as a squat is decided once, in exercise identity. after that, code picks its animation.
- **revisit if:** the rules keep needing exceptions that judgement would have handled. **instead:** keep judgement in the loop, record each call and its outcome, and turn the ones that recur into rules.

## 4. make correctness cheap

measure the time from edit to reliable verdict. move decisions to where they can be tested in seconds. keep the tests that prove the components work together.

- **notice:** a change to logic with no ui needs the app built and launched before anything says whether it worked. agents wait on simulators.
- **enforce it by:** keeping logic with no ui in the package whose tests run in seconds, with a check that sends ui-free code there.
- **example:** the same logger decision took 34 seconds to verify in the app and 3 seconds in the shared package.
- **revisit if:** most of your bugs live where components meet, so fast verdicts on the pieces mostly buy false confidence. **instead:** spend the effort making the integration loop fast.

## 5. make it effortless for an agent to use

the next user is usually an agent with no memory and nobody watching. prefer a check over an instruction, an error that names the fix over one that just says no, and a missing value that fails over a prompt that waits. keep the reasoning in prose; put descriptions in code, or generate them from it.

- **notice:** a failure says "assertion failed" and the agent searches a 22,000-line log. a rule lives in prose and keeps being broken. a doc describes code that's gone.
- **enforce it by:** failure messages that name the principle and the fix. agents read errors and skim docs.
- **example:** in one repo, about 40% of the agent docs could go. decision records stayed accurate (0 of 29 claims wrong); pages describing the code were wrong on 11 of 26.
- **revisit if:** agents reliably follow the prose, and it stays accurate without upkeep. **instead:** keep it, and test it blind against less of it.

## 6. verify outcomes, not intentions

"saved" is reported by the thing that saved it. verify what actually happened, not what was requested or attempted.

- **notice:** "done" comes from whoever did the work, not the system it was done to. "merged" is claimed without fetching main.
- **enforce it by:** taking confirmation from the system that did the work: the fetched main branch, the build that was uploaded, a measurement.
- **example:** a 3d squat looked right on screen. measuring the mesh showed the bar sat inside the back for the whole rep, so 3d was ruled out for now.
- **revisit if:** confirmations almost never disagree, and getting them costs more than the occasional miss. **instead:** spot-check a sample.

## 7. turn failures into tests

reproduce the conditions and order of events that caused a failure. don't rely on it happening again by chance.

- **notice:** the same bug gets fixed twice. a flaky test gets retried. main was already red before your change.
- **enforce it by:** fixing every miss with the check that would have caught it. a flaky test is a bug, not a rerun.
- **example:** a barbell passing through the body became a contact test sampled at 161 points through the rep.
- **revisit if:** building the reproduction takes longer than the fix, and those bugs don't come back. **instead:** record the failure, and write the test the second time it happens.

## 8. reduce the cost of the next change

remove the slow dependency before speeding up the fast part. every addition should say what it removes, replaces or justifies keeping.

- **notice:** one change costs far more than similar ones. the old path stays beside the new one.
- **enforce it by:** deleting the old path in the same change as the new one, and generating what would otherwise be maintained by hand.
- **example:** replacing hotlinked exercise photos also deleted the image prefetcher, the photo-flip code and their tests.
- **revisit if:** the code is meant to be thrown away, and learning fast matters more than changing cheaply. **instead:** build the spike fast, then delete it rather than harden it.

## 9. protect human attention

put decisions first and link the evidence. reserve human judgement for decisions only a person can make.

- **notice:** you have to ask "how's it going?" to learn that something merged. an agent polls all night inside a huge context. a report leads with what was done rather than what was decided.
- **enforce it by:** judgement. report each outcome unprompted, decision first, in a few lines.
- **example:** the most expensive agent sessions i measured made no edits; about half their calls were polling other agents.
- **revisit if:** mistakes reach users that a person reading the change would have caught. **instead:** put a person back on that kind of change, and keep a record of what they catch.

## enforcing them

use the strongest mechanism that fits, and delete the weaker ones it replaces:

1. **make it impossible:** types, one api.
2. **generate it:** copies come from the owner; a check fails when they're stale.
3. **test behaviour,** with a failure that names the fix.
4. **review,** for judgement calls only.
5. **prose,** last, for reasoning only, and deleted once something stronger covers it.

if a check needs a regex over source code, the design is wrong, not the check. when a breach slips through, its fix adds the check that would have caught it.

this is hard to follow even when you wrote it. the repo these came from says "never a regex over source" in its agent instructions, and the tests that guard those instructions are regexes over source.

## using them in a repo

add this to the repo's agent instructions (AGENTS.md, CLAUDE.md or similar):

```md
Engineering principles: [engineering manifesto](https://github.com/Quisharoo/engineering-manifesto).
Enforce them with the strongest mechanism that fits (types, generated copies, behaviour tests), never a regex over source.
When a breach slips through, the fix adds the check that would have caught it, and that check's failure names the principle and the fix.
When something is slow, confusing or keeps breaking, look it up in the playbook.
```

and to the code review guidelines: a new second owner of an existing decision is a blocking finding.

## tensions i haven't resolved

- **deletion vs verification.** how do we know whether a regression test that looks redundant is still protecting us?
- **agent autonomy.** what evidence should an agent produce before it can merge and ship without me?
- **measuring without targeting.** agent cost per change finds friction well. the moment it becomes a budget, agents skip verification to look cheap. how do you keep a number useful without anyone aiming at it?
- resolved: **one owner vs offline use.** share the implementation in one package wherever the platforms allow it. where they don't, share the definition and generate the rest from it.

## history

- 2026-12: added "notice" and "revisit if" to every principle, replacing "wrong if", which mostly described a principle done badly. principle 5 now separates reasoning (prose) from descriptions (code), after an audit of one repo's agent docs. added the tension on measuring without targeting.

these are working beliefs, not laws. they change when the evidence says so, and the history says when.
