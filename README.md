# the delegation manifesto

## a thought experiment

imagine that six months from today, every software change in your organisation will be made autonomously.

every feature. every bug fix. every migration. every refactor.

you have six months to prepare.

what would have to be true about your system for you to feel comfortable with that?

what would you invest in immediately?

what would have to change for you to delete every skill, prompt and instruction file you've accumulated?

what evidence would give you confidence in a change, regardless of who or what produced it?

which decisions would you make impossible to get wrong? which would you make independently verifiable? which would you reserve for human judgement?

take a moment to consider what you'd build.

now imagine that autonomous software engineering never arrives.

**which of those investments would you regret making?**

## the opportunity

we've known how to build better software for decades.

we've also made perfectly reasonable decisions to live with duplicated logic, implicit dependencies, slow feedback loops and knowledge that lives exclusively in people's heads.

the cost of removing a problem has often exceeded the cost of working around it.

that calculation is changing.

we now have extraordinary capacity to investigate, restructure, simplify and verify our systems.

we can spend that capacity navigating complexity or removing it.

**how much are we investing in the latter?**

## the cost of delegation

a change that takes five minutes to produce can take two hours to understand, review and verify.

as execution becomes cheaper, we risk transferring an increasing proportion of the work to the people with the deepest understanding of our systems.

the very people best equipped to improve them.

if we consume all of their available capacity reviewing today's output, we leave them little opportunity to improve tomorrow's conditions.

the cost of delegation includes everyone involved in establishing a trustworthy outcome.

**the rate at which we increase autonomy should be governed by our ability to establish confidence in the resulting changes.**

## how to spend intelligence

every time an agent completes a meaningful piece of work, it has learned something about the system in which it operates.

it has discovered what was difficult to find, what was difficult to change, what was difficult to verify and what required unnecessary judgement.

we usually take the implementation and discard the experience.

what if we used that intelligence twice?

once to complete the work.

once to improve the conditions under which the work is performed.

before closing your next substantial session, ask the agent:

> - what made this codebase unnecessarily difficult to understand or change?
> - what made verifying your changes unnecessarily slow?
> - what did you have to discover that should have been immediately obvious?
> - what did you have to remember that the system could have enforced?
> - where did you exercise judgement about something that had already been decided?
> - which skills, prompts or instructions could better software design make redundant?
> - what would you change today to make this task significantly easier for your successor?
>
> ground your answers in evidence from this session. distinguish inherent complexity from accidental complexity. recommend the smallest worthwhile interventions, including their ongoing cost. you may conclude that nothing warrants changing.

ask the same questions of the people who reviewed the work.

then use that intelligence to investigate and implement the improvements worth making.

## the thesis

some work inherently requires intelligence. understanding a customer, interpreting ambiguity, weighing competing interests.

other work requires intelligence because of how we've designed our systems. remembering exceptions, reconciling implementations, rediscovering dependencies, manually verifying established rules.

we should know the difference.

traditional software engineering gives us the mechanisms to remove many of these demands. artificial intelligence changes what we can afford to investigate and implement.

**use intelligence to reduce the intelligence the next change requires.**

[the nine principles of delegation](principles.md) · [putting it into practice](principles.md#putting-it-into-practice)

## six months from now

imagine you've spent six months consolidating decisions, enforcing constraints, shortening feedback loops, improving verification and removing unnecessary demands on human attention.

then somebody tells you autonomous software engineering is still ten years away.

you still have the same team.

the same customers.

the same responsibility for the software you produce.

**would you want your old system back?**

---

[the incremnt case study and its limitations](incremnt.md#what-the-evidence-supports) · [the attention manifesto](attention.md) · [CC BY 4.0](LICENSE)
