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

a week later i pointed the same principles at the agents themselves. their session logs were already on disk, so i linked each session to the merged changes it produced and read the outliers. the prompts are in [prompts](prompts.md).

- **the cost was context, not code.** the most expensive sessions weren't working on hard code. they had grown huge and re-read all of it on every turn. one coordinated other agents for a day and a half, made no edits, and spent about half its calls polling them. the fix is attention (9): workers announce when they're done, and each slice gets a fresh session.
- **the productive sessions were set up before they started.** they began from a measurement, worked from a brief that cited a decision already made, and had a check loop measured in seconds. one measured production latency before touching code, found "10x faster everywhere" wasn't achievable, and turned it into three specific gaps. the brief they shared is in [briefs](briefs.md).
- **two fifths of the agent docs were wrong or redundant.** auditing 476 kb of agent-facing text found about 40% could go. decision records, which hold reasoning, were wrong on 0 of 29 claims checked. pages that described the code were wrong on 11 of 26. agents had been reading one of them in over a hundred sessions. that split, reasoning in prose and descriptions in code, is now part of principle 5.
- **the principles were broken by their author.** the agent instructions say "never a regex over source"; the tests that guard those instructions are regexes over source. a new second owner, of task status, had grown in a doc beside the tracker.

## what isn't done

- the node generator still exists. it goes once the coach calls the shared engine, and until then a fix to a training value in node needs the matching fix in swift, or a test proving they agree.
- a review while writing this found load rounding written twice in node, beside the engine's own. one owner is a direction, not a state you reach once.
- the model still judges things code can't check: whether a sentence asks to add an exercise or only mentions it, or which workout "leg day" means. each is shown to the athlete before anything changes.

## what i took from it

when code is cheap, the expensive thing is not knowing which copy is right. most of the week was deleting second owners, not writing new code.
