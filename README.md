# how i engineer

code is cheap now. being right isn't.

my job is to shape systems so that any engineer (me, a colleague, an agent with no memory) can find the right change, make it in one place and know within seconds whether it worked.

## principles

### 1. understand the use, not the request

understand what someone is trying to achieve before deciding what to build. give engineers the context and authority to solve the actual problem.

- **enforce it by:** judgement. write the need down before the solution, where the work is tracked.
- **example:** the request was a video renderer for exercise demos. the need was demos that look polished and scale to hundreds of exercises, which a renderer doesn't give you.
- **wrong if:** people usually already know what they need, and asking why mostly slows them down.

### 2. every decision has one owner

each decision has one place where you'd change your mind. explanations come from the same rule, not a separate interpretation of it.

- **enforce it by:** making a second owner impossible (types, one api that answers the question) or pointless (copies generated from the owner, with a check that fails when they're stale).
- **example:** exercise animations kept their own list of muscles beside the catalog's. the deadlift lit up the quads while the catalog said hamstrings.
- **wrong if:** separate copies rarely drift in practice, or the owner becomes a queue every change waits behind.

### 3. judgement interprets; code decides

use intelligence where meaning is ambiguous. once the meaning is agreed, enforce it deterministically. don't keep spending intelligence on a problem that's already solved.

- **enforce it by:** recording each judgement once, as data the code reads. let the model choose from typed options rather than write values.
- **example:** whether a variant like a paused squat moves the same way as a squat is decided once, in exercise identity. after that, code picks its animation.
- **wrong if:** the rules keep needing exceptions that judgement would have handled.

### 4. make correctness cheap

measure the time from edit to reliable verdict. move decisions to where they can be tested in seconds. keep the tests that prove the components work together.

- **enforce it by:** keeping logic with no ui in the package whose tests run in seconds, with a check that sends ui-free code there.
- **example:** the same logger decision took 34 seconds to verify in the app and 3 seconds in the shared package.
- **wrong if:** the fast tests pass while the system breaks.

### 5. make it effortless for an agent to use

the next user is usually an agent with no memory and nobody watching. prefer a check over an instruction, an error that names the fix over one that just says no, and a missing value that fails over a prompt that waits. keep the reason next to the thing it protects. a person should still be able to read it; they just aren't the first reader any more.

- **enforce it by:** failure messages that name the principle and the fix. agents read errors and skim docs.
- **example:** "screen did not settle" says no. naming the view that kept changing, and how to make it still, says what to do.
- **wrong if:** most check failures are false alarms, or people can no longer follow what the tools are doing.

### 6. verify outcomes, not intentions

"saved" is reported by the thing that saved it. verify what actually happened, not what was requested or attempted.

- **enforce it by:** taking confirmation from the system that did the work: the fetched main branch, the build that was uploaded, a measurement.
- **example:** a 3d squat looked right on screen. measuring the mesh showed the bar sat inside the back for the whole rep, so 3d was ruled out for now.
- **wrong if:** the confirmations never disagree with what was requested.

### 7. turn failures into tests

reproduce the conditions and order of events that caused a failure. don't rely on it happening again by chance.

- **enforce it by:** fixing every miss with the check that would have caught it. a flaky test is a bug, not a rerun.
- **example:** a barbell passing through the body became a contact test sampled at 161 points through the rep.
- **wrong if:** building the reproduction regularly takes longer than the fix, and those kinds of bug don't come back.

### 8. reduce the cost of the next change

remove the slow dependency before speeding up the fast part. every addition should say what it removes, replaces or justifies keeping.

- **enforce it by:** deleting the old path in the same change as the new one, and generating what would otherwise be maintained by hand.
- **example:** replacing hotlinked exercise photos also deletes the image prefetcher, the photo-flip code and their tests.
- **wrong if:** you're making changes cheap in places nobody changes.

### 9. protect human attention

put decisions first and link the evidence. reserve human judgement for decisions only a person can make.

- **enforce it by:** judgement. report each outcome unprompted, decision first, in a few lines.
- **example:** nobody should have to ask "how's it going?" to learn that something merged.
- **wrong if:** mistakes reach users that a person reading the change would have caught.

## enforcing them

use the strongest mechanism that fits, and delete the weaker ones it replaces:

1. **make it impossible:** types, one api.
2. **generate it:** copies come from the owner; a check fails when they're stale.
3. **test behaviour,** with a failure that names the fix.
4. **review,** for judgement calls only.
5. **prose,** last, and deleted once something stronger covers it.

if a check needs a regex over source code, the design is wrong, not the check. when a breach slips through, its fix adds the check that would have caught it.

## using them in a repo

add this to the repo's agent instructions (AGENTS.md, CLAUDE.md or similar):

```md
Engineering principles: [how i engineer](https://github.com/Quisharoo/how-i-engineer).
Enforce them with the strongest mechanism that fits (types, generated copies, behaviour tests), never a regex over source.
When a breach slips through, the fix adds the check that would have caught it, and that check's failure names the principle and the fix.
```

and to the code review guidelines: a new second owner of an existing decision is a blocking finding.

## tensions i haven't resolved

- **deletion vs verification.** how do we know whether a regression test that looks redundant is still protecting us?
- **agent autonomy.** what evidence should an agent produce before it can merge and ship without me?
- resolved: **one owner vs offline use.** share the implementation in one package wherever the platforms allow it. where they don't, share the definition and generate the rest from it.

these are working beliefs, not laws. they should change when the evidence says so.

## in practice

[incremnt](incremnt.md): how these principles rearchitected a training app in one week.

## license

CC BY 4.0, see [LICENSE](LICENSE).
