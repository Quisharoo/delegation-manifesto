# delegation manifesto

execution is cheap now. attention isn't.

## a thought experiment
imagine that six months from today, every software change in your organisation will be made autonomously. every feature. every bug fix. every migration. every refactor.<br><br>**you have six months to prepare.**

- what would have to be true about your system for you to feel comfortable with that? what would you invest in immediately?
- what would have to change for you to delete every skill, prompt and instruction file you've accumulated?
- what evidence would give you confidence in a change, regardless of who or what produced it?
- which decisions would you make impossible to get wrong?
- which would you make independently verifiable?
- which would you reserve for human judgement?

take a moment to consider what you'd build. now imagine that autonomous software engineering never arrives.

**which of those investments would you regret making?**
## the opportunity
we've known how to build better software for decades. we've also made perfectly reasonable decisions to live with duplicated logic, implicit dependencies, slow feedback loops and knowledge that lives exclusively in people's heads.<br><br>the cost of removing a problem has often exceeded the cost of working around it.<br><br>that calculation is changing. we now have extraordinary capacity to investigate, restructure, simplify and verify our systems. we can spend that capacity navigating complexity or removing it.

**how much are we investing in the latter?**
## the cost of delegation
a change that takes five minutes to produce can take two hours to understand, review and verify.<br><br>as execution becomes cheaper, we risk transferring an increasing proportion of the work to the people with the deepest understanding of our systems. the very people best equipped to improve them.<br><br>if we consume all of their available capacity reviewing today's output, we leave them little opportunity to improve tomorrow's conditions. the cost of delegation includes everyone involved in establishing a trustworthy outcome.

**the rate at which we increase autonomy should be governed by our ability to establish confidence in the resulting changes.**
## how to spend intelligence
every time an agent completes a meaningful piece of work, it has learned something about the system in which it operates. it has discovered what was difficult to find, what was difficult to change, what was difficult to verify and what required unnecessary judgement.<br><br>we usually take the implementation and discard the experience.<br><br>what if we used that intelligence twice?<br><br>once to complete the work.<br>once to improve the conditions under which the work is performed.

before closing your next substantial session, ask the agent what was hardest and whether it's worth fixing. if it needs prompting, these questions can help. answer the ones that matter, not all of them:
> - what made this codebase unnecessarily difficult to understand or change?
> - what made verifying your changes unnecessarily slow?
> - what did you have to discover that should have been immediately obvious?
> - what did you have to remember that the system could have enforced?
> - where did you exercise judgement about something that had already been decided?
> - which skills, prompts or instructions could better software design make redundant?
> - what would you change today to make this task significantly easier for your successor?
>
> ground every answer in evidence you observed in this session, not remembered. for anything you'd change, say what already handles it, how often the problem occurs and who would bear the cost of changing it. distinguish inherent complexity from accidental complexity. recommend the smallest worthwhile interventions, including their ongoing cost. concluding that nothing warrants change is a legitimate answer. say why.

ask the same questions of the people who reviewed the work. then use that intelligence to investigate and implement the improvements worth making.
## the thesis
some work inherently requires intelligence. understanding a customer, interpreting ambiguity, weighing competing interests.<br><br>other work requires intelligence because of how we've designed our systems. remembering exceptions, reconciling implementations, rediscovering dependencies, manually verifying established rules. we should know the difference.<br><br>traditional software engineering gives us the mechanisms to remove many of these demands. artificial intelligence changes what we can afford to investigate and implement.

**use intelligence to reduce the intelligence the next change requires.**
## the principles of delegation
these are the principles i would apply during those six months. none of them depend on autonomous software engineering becoming a reality.<br><br>they are for recurring work, not single incidents. before applying any of them, establish what already handles the problem, how often it occurs and who owns it. the evidence required scales with the cost of the change and the obligations it adds. a cheap, reversible fix to something you own needs only one observed occurrence. for anything larger, if you can't put a number on how often, describe what you found and stop there. leaving the system alone is often right. say why when you do.
### 1. judgement interprets. code decides.
> what if you only had to exercise judgement when you encountered something genuinely new?

we are increasingly writing instructions for intelligent agents to perform work that could be expressed deterministically in software. a skill that explains how to validate a change. a prompt that describes an architectural constraint. an agent that checks whether two implementations agree.<br><br>before teaching intelligence how to perform a task, ask whether the task still requires intelligence. encode established decisions in types, rules and functions. constrain available actions to valid operations. reserve intelligence for ambiguity, interpretation and judgement.<br><br>**revisit if** maintaining the rules becomes more expensive or less reliable than exercising judgement.
### 2. design for a contributor with no memory
> what would have to be true about your system for you to delete every skill, prompt and instruction file tomorrow?

every instruction is an opportunity to examine the system that made it necessary.<br>"always update both files" suggests a duplicated decision.<br>"never use this api" suggests an operation that shouldn't be available.<br>"remember to run these checks" suggests missing automation.<br><br>make the correct path discoverable, the incorrect path difficult and failures self-explanatory. preserve reasoning. generate descriptions. enforce constraints.<br><br>**revisit if** a short, reliable instruction handles an infrequent situation more economically than a permanent mechanism.
### 3. make correctness cheap
> what if every contributor could establish whether their change worked within seconds?

the cost of verification influences how frequently we verify, how much we change between checks and how quickly we discover mistakes.<br><br>measure the time between an edit and trustworthy feedback. make relevant checks discoverable, reliable and fast. isolate what can be verified independently. retain the tests that prove the components work together. the cost of obtaining confidence is an architectural concern.<br><br>**revisit if** isolated checks create misplaced confidence. invest in making integration feedback equally accessible.
### 4. make confidence independent of authorship
> what if you weren't allowed to know who produced a change?

imagine reviewing a change without knowing whether it came from your most trusted principal engineer, a graduate or an autonomous agent. what evidence would you require?<br><br>establish acceptance criteria independently of the implementation. verify observable outcomes. demonstrate that regression tests catch the original failure. identify what remains unverified. continually increase the proportion of confidence you can derive from evidence.<br><br>**revisit if** the evidence fails to capture risks that experienced contributors consistently identify. understand what they're seeing.
### 5. every decision has one owner
> what if changing your mind required changing exactly one thing?

every independent representation of a decision creates an obligation to maintain agreement. we frequently delegate that obligation to people's memories, code reviews, documentation and increasingly, agents. remove the obligation wherever possible, once you've shown it costs something: two copies cost only when they drift, so show both locations and when they last disagreed.<br><br>give each decision one authoritative definition. derive alternative representations from it. generate copies where sharing an implementation is impractical. explanations should come from the same rules that produce the behaviour.<br><br>in a shared codebase, the owner may be another team. consolidating then means coordinating with them, and that cost belongs in the decision.<br><br>**revisit if** coordination becomes more expensive than deliberate divergence.
### 6. make failures improve the system
> what if every recurring mistake caught in code review was the last time a human had to catch it?

a failure reveals something about what the system currently permits. most failures happen once: fix them, record them and move on. build prevention the second time. when a failure recurs, ask:<br>• could we eliminate the underlying condition?<br>• could we make the invalid state impossible to represent?<br>• could we detect the entire category of failure automatically?<br>• what would still require human judgement?<br><br>share responsibility for prevention. identifying a problem shouldn't automatically make somebody responsible for solving it.<br><br>**revisit if** prevention introduces disproportionate complexity or restricts legitimate behaviour.
### 7. reduce the cost of the next change
> what if every piece of work left the system easier to change?

every abstraction, dependency, configuration option, test and instruction creates an ongoing commitment. cheap implementation makes those commitments particularly easy to acquire.<br><br>investigate expensive changes. remove obsolete paths. establish what each addition replaces and what it obliges future contributors to maintain. keep improvements independently reviewable.<br><br>**revisit if** the implementation is genuinely disposable and the immediate objective is learning.
### 8. understand the use, not the request
> what if you could deliver everything you were asked for by tomorrow morning? how confident are you that you'd be building the right things?<br><br>as execution becomes cheaper, understanding what deserves execution becomes increasingly valuable.<br><br>establish the desired outcome. involve relevant expertise before committing to an approach. give whoever owns the work enough context and authority to challenge the proposed solution.<br><br>**revisit if** delivering a reversible solution and observing its use is the cheapest way to understand the problem.
### 9. protect human attention
> what if your organisation produced one hundred times as many changes tomorrow, with exactly the same number of people available to review them?

which responsibilities would you automate? which would you preserve? what would you want your most experienced engineers thinking about?<br><br>automate the establishment of facts. surface uncertainty, competing priorities and consequential decisions. preserve opportunities for mentorship and shared understanding. protect the capacity of the people improving the system, even when doing so temporarily reduces delivery.<br><br>**revisit if** reducing involvement erodes the understanding people need to exercise good judgement.
## putting it into practice
### the order of preference
when you encounter a recurring demand on intelligence, these are the questions worth asking, roughly from the strongest mechanism to the weakest. start by describing what already exists.

| | mechanism | question |
|---|---|---|
| 0 | **keep** | what already handles this, who owns it, and what evidence shows it isn't enough? |
| 1 | **eliminate** | does this work need to exist? |
| 2 | **constrain** | can we make the mistake impossible? |
| 3 | **derive** | can we generate the answer from something we already know? |
| 4 | **compute** | can we express the decision deterministically? |
| 5 | **verify** | can we establish correctness automatically? |
| 6 | **instruct** | would additional context reliably resolve it? |
| 7 | **exercise judgement** | what genuinely requires intelligence? |

choose the strongest mechanism justified by its cost. often that's the one already in place. remove the obligations it replaces.
### the investment decision
making something easier to delegate has a cost. so does continuing to work around it.<br><br>how frequently does this work occur? answer with a count from evidence, not an impression. what would it cost to remove the difficulty? what new obligations would we introduce? who owns what we'd change, and whose work would become easier or harder?<br><br>ai reduces the cost of both removing problems and working around them. reconsider the economics of each.
### evidence before principles
a principle applies only when its evidence is attached, observed rather than remembered. two copies of a decision: both locations, and when they last disagreed. a recurring failure: how many times it happened. slow verification: the measured time from edit to verdict. an instruction that keeps being broken: the instances. a failure that doesn't explain itself: the failure, quoted.<br><br>without the evidence, report what you saw. for anything beyond a cheap, reversible fix, leave the system alone and say why.
### the test
give the same task to somebody unfamiliar with the system. can they discover what matters, make the change and establish that it worked? can somebody else confidently review the outcome?<br><br>how much assistance, judgement and attention did the entire process consume? repeat the exercise after your investment.

**measure what the system now requires of everyone involved.**
## six months from now
imagine you've spent six months consolidating decisions, enforcing constraints, shortening feedback loops, improving verification and removing unnecessary demands on human attention.<br><br>then somebody tells you autonomous software engineering is still ten years away.<br><br>you still have the same team. the same customers. the same responsibility for the software you produce.

**would you want your old system back?**
## use the manifesto with an agent
copy [the delegation folder](.agents/skills/delegation) into `.agents/skills/` in a project, or into `~/.agents/skills/` for all your local Codex projects. keep its `references/` folder alongside `SKILL.md`.<br><br>give the agent the outcome to own, not the manifesto to apply. it works best when it may conclude that no principle is worth acting on.
- `$delegation investigate` traces a recent change and finds the most worthwhile improvement, if there is one.
- `$delegation apply` uses the nine principles on the task or diff you specify.
- `$delegation reflect` reviews the session you just completed.

<!-- After editing the principles, run python3 scripts/sync_principles.py and commit the generated reference. Verify with --check. -->
## changes
- 2026-12: added **keep** as the first step, a frequency gate before the principles and an evidence table. principle 6 now waits for a failure to recur. applied to a codebase i don't own, the manifesto led an agent to propose two changes that weren't needed. existing checks and ownership already handled one; the other case had come up a handful of times. both times it matched a principle to the situation without asking what already existed or how often it happened. the skill now gives the agent ownership of the outcome, including permission to set the manifesto aside.
- 2026-12: scaled the evidence bar to the cost of the change, so a cheap, reversible fix needs one observed occurrence. the order of preference and the reflection questions are now questions to ask, not a procedure. "leave the system alone" now needs a reason, like any other answer. an agent applying the manifesto followed the list step by step and shelved a five-line fix with no ongoing cost, because it couldn't put a number on how often the problem occurred.
## license
[CC BY 4.0](LICENSE)
