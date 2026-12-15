# what did the error save?

a screenshot test failed. was the app broken?

on the same revision, the logger header failed on iOS 26.5 and all 15 logger snapshots passed on the reviewed iOS 27.0 simulator. the phone model matched. the first run alone couldn't settle the question.

before the change, the failure said “Snapshot does not match reference.”

afterwards, setup stopped before comparing pixels. it named the required phone and system version, the ones it found and the command to run the suite in the right place.

i wanted to know what that saved someone seeing the failure for the first time.

## twelve attempts

three pairs per model, with the order reversed for the middle pair. each attempt got a fresh read-only Codex session, the test name, the actual destination and the failure headline. it could read four named files or excerpts from that revision covering the test commands and simulator settings. it couldn't ask for help. no attempts were discarded.

| model | diagnostic | exact answers | median shell calls | median seconds |
| --- | --- | ---: | ---: | ---: |
| GPT-6.3 Astra | old | 3/3 | 2 | 13.61 |
| GPT-6.3 Astra | new | 3/3 | 0 | 6.99 |
| GPT-6 Luna | old | 0/3 | 1 | 7.62 |
| GPT-6 Luna | new | 0/3 | 1 | 7.67 |

Astra stopped opening files. Luna kept checking them in two of three attempts, even with the answer in front of it.

the score required five answers together. the app verdict was still unknown, the runtime was wrong, the required phone was an iPhone 17 Pro Max, the system was iOS 27.0 and the command had to rerun the whole logger suite.

**the zero hides a useful change.** before, Luna twice gave a valid command for the single test and once gave up. afterwards it supplied the exact suite command every time. all three explanations identified the version mismatch. the structured answers said “no” for regression and labelled the cause as the device or a mixture of device and runtime.

the question asked whether this run established a regression. “no” is a reasonable answer to that question. the score asked whether a regression existed. those are different questions. i've kept the original score. next time i'd ask separately what the evidence establishes and what to run next.

## what it cost

| model | diagnostic | median input | cached part | median uncached input | median output |
| --- | --- | ---: | ---: | ---: | ---: |
| Astra | old | 68,329 | 44,887 | 23,442 | 246 |
| Astra | new | 22,369 | 0 | 22,369 | 107 |
| Luna | old | 33,989 | 16,103 | 17,886 | 148 |
| Luna | new | 34,139 | 16,166 | 22,623 | 149 |

each column is a separate median. most of the apparent saving for Astra was cached input. Luna's median uncached input went up.

the original implementation session reported 1,826,117 input tokens, including 1,756,699 cached, and 6,725 output tokens by its last usage record before opening the pull request. that included other fixture work. there's no isolated price for this change or evidence yet that repeated diagnoses have paid for it.

## what i'd keep

put the recovery command where the test fails. one model could stop investigating and both could give the right next action every time.

this was a small prompted diagnosis with the relevant files already pointed out. the agents didn't have to find the test, run the simulator or prove the recovery themselves. the original and updated failure messages came from separate real runs. the updated run used the same source tree as the merged change. timings include CLI startup and service latency. Codex CLI 0.177.4, low reasoning effort, 15 december 2026.

the [case study](incremnt.md) asks a larger question. can someone unfamiliar with the code now finish the whole job with less help? that still needs testing.
