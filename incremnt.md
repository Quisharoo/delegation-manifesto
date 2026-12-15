# incremnt: a case study

how i rearchitected a training app in one week in december 2026, and what each principle looked like in the code.

## the app

[incremnt](https://www.incremnt.app/) is a strength training app for iPhone and Apple Watch. it writes your programme, tells you what to lift next, and has a coach you can talk to. i build it alone, with ai agents writing most of the code. the repo had over ten thousand commits when this started.

## what was wrong

agents made code cheap, and the codebase had grown the way cheap code grows: fast, and in two places at once.

none of these mistakes are new. agents made them faster than i'd have made them alone, and then fixed them faster too.

- **two training engines.** the phone generated plans in swift. the coach generated plans in node. same rules, written twice, drifting apart. an athlete could get a different plan depending on which door they walked through.
- **the model was deciding.** the coach's language model read the athlete's message and then chose the plan values, asked the questions and decided when to build. when it got something wrong, nothing caught it.
- **fixes that didn't generalise.** in 30 days, coach code took 884 commits. one file changed 162 times. five separate fixes each passed their scripted test three times out of three, then failed again with people the tests had never seen.

the number that ended it: i ran 60 journeys with synthetic athletes the builders had never seen. 11 of them hit a p1, meaning the athlete got a wrong plan or got stuck. in 12 of the 29 findings the athlete's request was already wrong before the generator saw it. the generator then built a valid plan from bad inputs.

## what changed

**judgement interprets; code decides.** the model now only translates. it turns the athlete's words into typed operations: add this exercise, set this day, log this workout. code owns everything else: accepted state, the next question, every number. for new edits the model can't even send a value. code numbers the athlete's words and the model points at word ranges, so its answer can't contain a name, a number or a quote. measured over 500 live runs on two sets of phrasings, it drafted 17 of 18 and 30 of 36 plain requests with no wrong field.

**every decision has one owner.** one training engine, in a swift package that runs on the phone, the mac and the server. progression moved first: logger and plan now pass evidence in and get one decision back. the node phase resolver was deleted, and a week later the whole node generator went with it. every recommendation now carries the versioned rule that produced it, so "why 3×8 at 40 kg?" is answered by the rule itself, not by an explanation written separately that can disagree with it.

**understand the use, not the request.** i wanted chat-first onboarding. a second blind round tested it against the plain questionnaire: about as safe and useful, but 20 p1 journeys against none, and a third of athletes stalled before they had a plan. onboarding became the questionnaire, with the coach for edits afterwards. the request was mine, and the evidence said no.

**verify outcomes, not intentions.** scripted tests had been passing for weeks. blind rounds with athletes nobody had seen became the bar, and every reversed decision went into a short decision record with what would make me revisit it.

**make correctness cheap.** a logger change used to need the app built and launched to get a test verdict: 34.23 seconds on a warm machine. the same decision, moved into the shared package, gets its verdict in 3.10. most edits are now judged in seconds.

**reduce the cost of the next change.** one cleanup removed 34,646 lines and 173 files of dead code, unused dependencies and retired flags, with no change in behaviour. ci workflows that duplicated each other were merged. the payoff came a day after the engine decision: running plans arrived as a new set of named rules in the same engine (base, build, peak, taper; weekly distance up by at most 10%), not as a third generator.

## what we used

strategies first; the tools are examples, and will change.

| strategy | what we used |
| --- | --- |
| keep logic with no ui where its tests run in seconds | a swift package: 3 seconds against 34 in the app |
| get compiler feedback without a simulator | type-check only the changed files |
| run only the checks a change can affect | a map from paths to the checks they need |
| share machines by queueing, not contention | a lock around xcode builds, and leased simulators |
| never let the model write values | schema-constrained output that points at word ranges in the athlete's message |
| find friction in what agents spend | [decant](https://github.com/dosu-ai/decant), plus a script linking sessions to merged changes |
| a fresh agent and a written brief per slice | brief files, with findings on a shared task tracker |
| catch docs that name code that's gone | a check that every name a doc mentions still exists |

## what the session logs showed

a week later i pointed the principles at the agents themselves: linked each session log to the merged changes it produced, and read the outliers. the [prompts](prompts.md) are reusable.

- **the cost was context, not code.** the most expensive sessions had grown huge and re-read everything on every turn. one coordinated other agents for a day and a half, made no edits, and spent about half its calls polling. one "expensive" change wasn't: most of its session was unrelated work after the change shipped, so cost has to be measured between events, not per session.
- **the friction that was real:** test waits that failed without naming the missing element, so each failure meant searching a 22,000-line log. simulator tests that failed by the dozen on the wrong device without saying so. main already red, repaired inside unrelated changes. a type with two owners.
- **the productive sessions were set up before they started:** a measured baseline, a [brief](briefs.md) citing a decision already made, a fresh context per slice, a check loop measured in seconds. one measured production latency before touching code, found "10x faster everywhere" wasn't achievable, and turned it into three specific gaps.
- **two fifths of the agent docs could go.** of 476 kb, about 40% restated the code, repeated a rule a test already enforced, or was wrong. decision records, which hold reasoning, were wrong on 0 of 29 claims. pages describing the code were wrong on 11 of 26, and agents had read one of them in over a hundred sessions.
- **the author breaks them too.** the agent instructions say "never a regex over source"; the tests guarding them are regexes over source. the first draft of this manifesto kept symptoms, prompts and findings each in two places.

## what isn't done

- load rounding is still written twice in node, beside the engine's own. one owner is a direction, not a state you reach once.
- the model still judges things code can't check: whether a sentence asks to add an exercise or only mentions it, or which workout "leg day" means. each is shown to the athlete before anything changes.

## what the evidence supports

| claim | evidence so far |
| --- | --- |
| separating ui-free logic makes verification faster | measured on the same logger decision |
| duplicate decision owners cause drift | observed in the training engines and exercise catalog |
| obsolete code can be removed without changing intended behaviour | reported cleanup; ongoing regression coverage still matters |
| reducing agent-facing prose improves agent performance | hypothesis; blind comparison not yet run |
| structural improvements reduce the cost of later changes | [one paired diagnosis](replay.md) saved investigation for one model. whole tasks remain untested |
| blind rounds are independent verification | partly: testers and graders were fresh agents, judged against a bar i set; independent of the builders, not of models |
| the simplification is sustained, not a one-off cleanup | not yet measured; needs complexity tracked over months |
| the same approach scales to enterprise teams | not tested in this case study |

the logger's 11x faster verdict is for one decision, not whole-app correctness or delivery speed.

## the first replay

[what did the error save?](replay.md) reports twelve fresh attempts at the same screenshot failure. one model stopped opening files. the other gave a better rerun command without improving its score. the question and the scoring rule disagreed about what “no” meant.

next i'd repeat the whole task through verification, including the cost of the fix and any human help. the investment has to earn its keep over subsequent changes.

the examples here are the ones i chose to report, so read them as evidence the approach can work, not that it usually does.

## what i took from it

when code is cheap, the expensive thing is not knowing which copy is right. most of the week was deleting second owners, not writing new code.
