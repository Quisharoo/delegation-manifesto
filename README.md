# how i engineer

code is cheap now. being right isn't.

my job is to shape systems so that any engineer (me, a colleague, an agent with no memory) can find the right change, make it in one place and know within seconds whether it worked.

**1. understand the use, not the request**
understand what someone is trying to achieve before deciding what to build. give engineers the context and authority to solve the actual problem.
*wrong if:* people usually already know what they need, and asking why mostly slows them down.

**2. every decision has one owner**
each decision has one place where you'd change your mind. explanations come from the same rule, not a separate interpretation of it.
*wrong if:* separate copies rarely drift in practice, or the owner becomes a queue every change waits behind.

**3. judgement interprets; code decides**
use intelligence where meaning is ambiguous. once the meaning is agreed, enforce it deterministically. don't keep spending intelligence on a problem that's already solved.
*wrong if:* the rules keep needing exceptions that judgement would have handled.

**4. make correctness cheap**
measure the time from edit to reliable verdict. move decisions to where they can be tested in seconds. keep the tests that prove the components work together.
*wrong if:* the fast tests pass while the system breaks.

**5. make it effortless for an agent to use**
the next user is usually an agent with no memory and nobody watching. prefer a check over an instruction, an error that names the fix over one that just says no, and a missing value that fails over a prompt that waits. keep the reason next to the thing it protects. a person should still be able to read it; they just aren't the first reader any more.
*wrong if:* most check failures are false alarms, or people can no longer follow what the tools are doing.

**6. verify outcomes, not intentions**
"saved" is reported by the thing that saved it. verify what actually happened, not what was requested or attempted.
*wrong if:* the confirmations never disagree with what was requested.

**7. turn failures into tests**
reproduce the conditions and order of events that caused a failure. don't rely on it happening again by chance.
*wrong if:* building the reproduction regularly takes longer than the fix, and those kinds of bug don't come back.

**8. reduce the cost of the next change**
remove the slow dependency before speeding up the fast part. every addition should say what it removes, replaces or justifies keeping.
*wrong if:* you're making changes cheap in places nobody changes.

**9. protect human attention**
put decisions first and link the evidence. reserve human judgement for decisions only a person can make.
*wrong if:* mistakes reach users that a person reading the change would have caught.

## tensions i haven't resolved

- **one owner vs offline use.** the phone needs to run the rule locally. do we share the implementation or just the definition?
- **deletion vs verification.** how do we know whether a regression test that looks redundant is still protecting us?
- **agent autonomy.** what evidence should an agent produce before it can merge and ship without me?

these are working beliefs, not laws. they should change when the evidence says so.

## in practice

[incremnt](incremnt.md): how these principles rearchitected a training app in one week.

## license

CC BY 4.0, see [LICENSE](LICENSE).
