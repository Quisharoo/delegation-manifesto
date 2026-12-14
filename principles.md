# the principles behind it

my job is to shape systems so that any engineer (me, a colleague, an agent with no memory) can find the right change, make it in one place and know within seconds whether it worked.

start with the [investment brief](investment-brief.md) if you're deciding where to spend the effort. these nine principles describe how i apply the manifesto in software.

## 1. understand the use, not the request

understand what someone is trying to achieve before deciding what to build.

- **notice:** the spec describes a solution, not a need. the work shipped and nobody can say who it helped.
- **enforce it by:** judgement. write the need down before the solution, where the work is tracked.
- **example:** the request was a video renderer for exercise demos. the need was demos that look polished and scale to hundreds of exercises, which a renderer doesn't give you.
- **revisit if:** asking why delays more work than it redirects. **instead:** build what's asked and measure whether it gets used.

## 2. every decision has one owner

each decision has one place where you'd change your mind. explanations come from the same rule.

- **notice:** the same type, constant or list in two places. a fix shipped twice. an explanation that disagrees with the value it explains.
- **enforce it by:** making a second owner impossible (types, one api) or pointless (copies generated from the owner, with a check that fails when they're stale). write explanations from the rule's own data.
- **example:** exercise animations kept their own list of muscles beside the catalog's. the deadlift lit up the quads while the catalog said hamstrings.
- **revisit if:** changes wait on the owner more often than copies drift. **instead:** let copies diverge on purpose, with a test that they agree where it matters.

## 3. judgement interprets; code decides

use intelligence where meaning is ambiguous. once it's agreed, decide deterministically.

- **notice:** keyword or regex matching decides what someone meant. a model writes a number code could compute. the same judgement is made on every request.
- **enforce it by:** recording each judgement once, as data the code reads. the model chooses from typed options; code computes the values. deterministic isn't correct: test the rules themselves against outcomes judged by someone who didn't write them.
- **example:** whether a paused squat moves like a squat is decided once, in exercise identity. code picks its animation from that.
- **revisit if:** the rules keep needing exceptions that judgement would have handled. **instead:** keep judgement in the loop, record each call and its outcome, and turn the recurring ones into rules.

## 4. make correctness cheap

measure the time from edit to reliable verdict, and keep the tests that prove the parts work together.

- **notice:** a logic change with no ui needs the app built and launched to verify. tests fail on one device and pass on another.
- **enforce it by:** keeping ui-free logic in the package whose tests run in seconds. refuse to run on the wrong device, or fail naming the right one.
- **example:** the same logger decision took 34 seconds to verify in the app and 3 in the shared package.
- **revisit if:** most bugs live where components meet, so fast verdicts on the pieces buy false confidence. **instead:** make the integration loop fast.

## 5. make it effortless for an agent to use

the next user is usually an agent with no memory and nobody watching. make the right change easy and the wrong one hard. prefer a check to an instruction, and an error that names the fix to one that says no. keep reasoning in prose; put descriptions in code, or generate them from it.

- **notice:** a failure says "assertion failed" and the agent searches a long log. a rule in prose keeps being broken. a doc names code that's gone, or lists files and counts.
- **enforce it by:** failure messages that name the fix. a check that every name a doc mentions still exists. deleting prose once a test enforces the rule.
- **example:** in one repo, about 40% of the agent docs were flagged for removal ([not yet blind-tested](incremnt.md#what-the-evidence-supports)). decision records were wrong on 0 of 29 claims; pages describing the code were wrong on 11 of 26.
- **revisit if:** agents reliably follow the prose, and it stays accurate without upkeep. **instead:** keep it, and test it blind against less of it.

## 6. verify outcomes, not intentions

"saved" is reported by the thing that saved it, not the thing that asked.

- **notice:** "done" comes from whoever did the work. "merged" is claimed without fetching main.
- **enforce it by:** taking confirmation from the system: the fetched main branch, the uploaded build, a measurement.
- **example:** a 3d squat looked right on screen. measuring the mesh showed the bar inside the back for the whole rep.
- **revisit if:** confirmations almost never disagree, and getting them costs more than the occasional miss. **instead:** spot-check a sample.

## 7. turn failures into tests

reproduce the conditions that caused a failure; don't wait for it to happen again.

- **notice:** a bug fixed twice. a flaky test retried. main already red before your change.
- **enforce it by:** fixing every miss with the check that would have caught it. every scheduled check has an owner who is alerted.
- **example:** a barbell passing through the body became a contact test sampled at 161 points through the rep.
- **revisit if:** the reproduction takes longer than the fix, and those bugs don't come back. **instead:** record the failure, and write the test the second time.

## 8. reduce the cost of the next change

every addition says what it removes, replaces or justifies keeping.

- **notice:** one change costs far more than similar ones. the old path stays beside the new one.
- **enforce it by:** deleting the old path in the same change. generating what would be maintained by hand. when a change is expensive, read the session, find the friction and fix it in the code; never set a budget.
- **example:** replacing hotlinked exercise photos also deleted the image prefetcher, the photo-flip code and their tests.
- **revisit if:** the code is meant to be thrown away, and learning fast matters more than changing cheaply. **instead:** build the spike fast, then delete it.

## 9. protect human attention

decisions first, evidence linked. people decide only what only a person can.

- **notice:** you ask "how's it going?" to learn something merged. an agent polls other agents for hours inside a huge context.
- **enforce it by:** reporting each outcome unprompted, decision first. workers announce when they're done; each slice gets a fresh session.
- **example:** the most expensive agent sessions i measured made no edits; about half their calls were polling.
- **revisit if:** mistakes reach users that a person reading the change would have caught. **instead:** put a person back on that kind of change, and record what they catch.

## enforcing them

first ask whether the work still needs doing. if it does, use the strongest mechanism that fits, and delete the weaker ones it replaces:

1. **make it impossible:** types, one api.
2. **generate it:** copies come from the owner; a check fails when they're stale.
3. **test behaviour,** with a failure that names the fix.
4. **review,** for judgement calls only.
5. **prose,** for reasoning only, deleted once something stronger covers it.

if a check needs a regex over source code, the design is wrong, not the check. when a breach slips through, its fix adds the check that would have caught it.

## using them in a repo

add this to the repo's agent instructions:

```md
Delegation principles: [the delegation manifesto](https://github.com/Quisharoo/delegation-manifesto).
Enforce them with the strongest mechanism that fits (types, generated copies, behaviour tests), never a regex over source.
When a breach slips through, the fix adds the check that would have caught it, and that check's failure names the principle and the fix.
```

and to review guidelines: a new second owner of an existing decision is a blocking finding.

## tensions i haven't resolved

- **the cost of a workaround.** cheaper execution helps both sides. how often would we have to repeat the work to justify changing the system? whose work gets harder if we do?
- **prevention vs flexibility.** which legitimate exceptions would a new rule make impossible? who could challenge it?
- **deletion vs verification.** how do we know a regression test that looks redundant isn't still protecting us?
- **agent autonomy.** what evidence should an agent produce before it ships without me?
- **delegation vs understanding.** review spreads knowledge as well as catching mistakes. if people only make the decisions reserved for them, how do they keep the understanding those decisions need?
- **measuring without targeting.** agent cost per change finds friction. as a budget, it teaches agents to skip verification.
- resolved: **one owner vs offline use.** share the implementation where platforms allow it; elsewhere share the definition and generate the rest.

## history

- 2026-12: renamed from engineering manifesto to delegation manifesto. the principles are about delegated work anywhere; engineering is the first worked example.
- 2026-12: "revisit if … instead" replaced "wrong if", which mostly described a principle done badly. added "notice". principle 5 now separates reasoning from descriptions, after an [audit of agent docs](incremnt.md#what-the-session-logs-showed). the readme states the thesis: ai changes the cost of enforcing these, not the principles.

these are working beliefs, not laws. they change when the evidence does.
