# incremnt: a case study

how i rearchitected a training app in one week in december 2026, and what each principle looked like in the code.

## the app

[incremnt](https://www.incremnt.app/) is a strength training app for iPhone and Apple Watch. it writes your programme, tells you what to lift next, and has a coach you can talk to. i build it alone, with ai agents writing most of the code. the repo had over ten thousand commits when this started.

## what was wrong

agents made code cheap, and the codebase had grown the way cheap code grows: fast, and in two places at once.

- **two training engines.** the phone generated plans in swift. the coach generated plans in node. same rules, written twice, drifting apart. an athlete could get a different plan depending on which door they walked through.
- **the model was deciding.** the coach's language model read the athlete's message and then chose the plan values, asked the questions and decided when to build. when it got something wrong, nothing caught it.
- **fixes that didn't generalise.** in 30 days, coach code took 884 commits. one file changed 162 times. five separate fixes each passed their scripted test three times out of three, then failed again with people the tests had never seen.

the number that ended it: i ran 60 journeys with synthetic athletes the builders had never seen. 11 of them hit a p1, meaning the athlete got a wrong plan or got stuck. in 12 of the 29 findings the athlete's request was already wrong before the generator saw it. the generator then built a valid plan from bad inputs.

## what changed

**judgement interprets; code decides.** the model now only translates. it turns the athlete's words into typed operations: add this exercise, set this day, log this workout. code owns everything else: accepted state, the next question, every number. for new edits the model can't even send a value. code numbers the athlete's words and the model points at word ranges, so its answer can't contain a name, a number or a quote. measured over 500 live runs on two sets of phrasings, it drafted 17 of 18 and 30 of 36 plain requests with no wrong field.

**every decision has one owner.** one training engine, in a swift package that runs on the phone, the mac and the server. progression moved first: logger and plan now pass evidence in and get one decision back. the node phase resolver was deleted. every recommendation now carries the versioned rule that produced it, so "why 3×8 at 40 kg?" is answered by the rule itself, not by an explanation written separately that can disagree with it.

**understand the use, not the request.** i wanted chat-first onboarding. a second blind round tested it against the plain questionnaire: about as safe and useful, but 20 p1 journeys against none, and a third of athletes stalled before they had a plan. onboarding became the questionnaire, with the coach for edits afterwards. the request was mine, and the evidence said no.

**verify outcomes, not intentions.** scripted tests had been passing for weeks. blind rounds with athletes nobody had seen became the bar, and every reversed decision went into a short decision record with what would make me revisit it.

**make correctness cheap.** a logger change used to need the app built and launched to get a test verdict: 34.23 seconds on a warm machine. the same decision, moved into the shared package, gets its verdict in 3.10. most edits are now judged in seconds.

**reduce the cost of the next change.** one cleanup removed 34,646 lines and 173 files of dead code, unused dependencies and retired flags, with no change in behaviour. ci workflows that duplicated each other were merged. the payoff came a day after the engine decision: running plans arrived as a new set of named rules in the same engine (base, build, peak, taper; weekly distance up by at most 10%), not as a third generator.

## what the session logs showed

a week later i pointed the principles at the agents themselves: linked each session log to the merged changes it produced, and read the outliers. the [prompts](prompts.md) are reusable.

- **the cost was context, not code.** the most expensive sessions had grown huge and re-read everything on every turn. one coordinated other agents for a day and a half, made no edits, and spent about half its calls polling. one "expensive" change wasn't: most of its session was unrelated work after the change shipped, so cost has to be measured between events, not per session.
- **the friction that was real:** test waits that failed without naming the missing element, so each failure meant searching a 22,000-line log. simulator tests that failed by the dozen on the wrong device without saying so. main already red, repaired inside unrelated changes. a type with two owners.
- **the productive sessions were set up before they started:** a measured baseline, a [brief](briefs.md) citing a decision already made, a fresh context per slice, a check loop measured in seconds. one measured production latency before touching code, found "10x faster everywhere" wasn't achievable, and turned it into three specific gaps.
- **two fifths of the agent docs could go.** of 476 kb, about 40% restated the code, repeated a rule a test already enforced, or was wrong. decision records, which hold reasoning, were wrong on 0 of 29 claims. pages describing the code were wrong on 11 of 26, and agents had read one of them in over a hundred sessions.
- **the author breaks them too.** the agent instructions say "never a regex over source"; the tests guarding them are regexes over source. the first draft of this manifesto kept symptoms, prompts and findings each in two places.

## what isn't done

- the node generator still exists. it goes once the coach calls the shared engine, and until then a fix to a training value in node needs the matching fix in swift, or a test proving they agree.
- a review while writing this found load rounding written twice in node, beside the engine's own. one owner is a direction, not a state you reach once.
- the model still judges things code can't check: whether a sentence asks to add an exercise or only mentions it, or which workout "leg day" means. each is shown to the athlete before anything changes.

## what the evidence supports

| claim | evidence so far |
| --- | --- |
| separating ui-free logic makes verification faster | measured on the same logger decision |
| duplicate decision owners cause drift | observed in the training engines and exercise catalog |
| obsolete code can be removed without changing intended behaviour | reported cleanup; ongoing regression coverage still matters |
| reducing agent-facing prose improves agent performance | hypothesis; blind comparison not yet run |
| structural improvements reduce the cost of later changes | preliminary session evidence; needs matched before/after tasks |
| the same approach scales to enterprise teams | not tested in this case study |

the logger verification loop, on a warm machine:

```mermaid
xychart-beta
    title "time to a test verdict (seconds)"
    x-axis ["app", "shared package"]
    y-axis "seconds" 0 --> 40
    bar [34.23, 3.10]
```

that's about 11x faster for this decision, not a measure of whole-app correctness or overall delivery speed.

## the next experiment

take a real task that was difficult before a structural fix. run it against the before and after revisions in fresh sessions, with the same task, independent acceptance checks and several repetitions. include a less capable model. record correctness, time, cost and human interventions, including failed attempts. keep the acceptance checks fixed across revisions.

if the weaker model can now do the job reliably, without weakening verification, that's evidence we've reduced the intelligence required for the change. if not, investigate what friction remains. this experiment has not yet been run.

## what i took from it

when code is cheap, the expensive thing is not knowing which copy is right. most of the week was deleting second owners, not writing new code.
