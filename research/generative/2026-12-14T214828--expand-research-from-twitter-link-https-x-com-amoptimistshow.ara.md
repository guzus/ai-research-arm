---
eyebrow: REPORT · AGENTIC SOFTWARE · SPAWN
domain: software
title: "10 humans, 2,000 agents, $3M a month: what Spawn's numbers show, and what only its founder can see"
deck: A ten-person game startup says agents ship thousands of changes a day straight to production. Every number comes from one founder, and some of them disagree with each other.
lede: |
  On December 14, 2026 the @AmOptimistShow account posted a 28-minute interview in which Joe Lonsdale and Zach White question the founder of Spawn about a company of 10 humans, up to 2,000 agents and more than $3 million a month in token spend.[^1] The headline numbers trace to a single founder essay from October and a single interview from December, and no outside audit exists.[^2,7] This report separates what is documented from what is claimed, recomputes the arithmetic, and tests the central claim, that removing human review is safe at this speed, against independent evidence on revert rates, delivery stability and model-supply risk.
stats:
  - {label: Humans, value: "10", note: "five hands-on with agents"}
  - {label: Token spend, value: "$3.1M", note: "30 days to late Oct 2026"}
  - {label: Changes in 30 days, value: "77,000", note: "self-defined 'substantial'"}
  - {label: Agents per day, value: "1,000-2,000", note: "founder, Dec 2026"}
---

## 01. The short answer

The seed post is a pointer to a video, not a data source: it names the guests, lists the headline figures and links a 1,681-second recording.[^1] Everything quantitative downstream of it is Spawn's own reporting, relayed by Simon Willison, trade write-ups and an interview recap.[^3,4,7] The claims split cleanly into three tiers: what is checkable today, what is internally inconsistent, and what is unfalsifiable without Spawn's logs.

:::kv
- {term: "Verified by an outsider", def: "Simon Willison used the product on his phone and prompted a castle and a rideable dragon; he also wrote that he would struggle to picture the method in high-stakes software.[^3]"}
- {term: "Documented context", def: "Anthropic launched Fable 5 on June 9, 2026, suspended it June 12 under a US export-control directive, and restored it from July 1.[^16,17]"}
- {term: "Self-reported, plausible", def: "10 people, $3.1M of tokens in 30 days, 77,000 'substantial' changes, a full test suite every 15 minutes.[^4,8]"}
- {term: "Self-reported, inconsistent", def: "Revert rate 0.85% (1,055 of 123,548) in the essay versus 0.05% in the interview; 2,567 changes a day versus 7,000.[^6,7]"}
- {term: "Not disclosed", def: "Revenue, margin, retention, a cloud bill, and any like-for-like model comparison.[^6]"}
:::

:::callout(kind=info, label="How to read this report")
Spawn's engineering claims may well be true. The point of the tiering is that almost none of them can be tested from outside, and the few that can be tested by arithmetic do not fully reconcile.
:::

## 02. What the tweet and the interview actually claim

**Thesis: the claims are consistent in direction and inconsistent in magnitude.** The seed post says 10 humans and 2,000 agents spend over $3M a month,[^1] while the interview recap has Sansbury saying Spawn ships about 7,000 changes a day with 10 employees, and plans a ceiling of 12 or 13 humans against 1,000 to 2,000 agents active on a given day.[^7] The October essay describes the fleet differently: permanent named agents with memory and permissions that each own an area, spawning helper swarms, and "births 1,000s" a day.[^8] "2,000 agents" is therefore a count of helpers and owners together, and the definition of an agent is never fixed.

The founder's own essay, posted October 29, 2026, was previewed as ten people, roughly 30 times payroll in tokens, and 77,000 substantial changes in 30 days, about 108 an hour.[^2] Explainx notes that "substantial" is Spawn's own label, and the AI Bacon summary says it means engine or game-logic work rather than HTML tweaks.[^4,8]

### Reconciling the throughput numbers

Seventy-seven thousand changes in 30 days averages 2,567 a day. The interview figure of 7,000 a day is 2.7 times that average.[^4,7] One reconciliation is available: the fleet's daily output rose from about 1,000 to 7,250 on October 10, the day after the judge system went live, so a late-peak day could sit near 7,000 while the monthly average stays lower; the 7,250 peak comes from a single secondary source relaying Spawn's own figure.[^8] The recap, however, presents 7,000 as the standing rate, and it says six months earlier the rate was about 14 a day.[^7] Both cannot describe the same quantity over the same window.

:::bars
- {label: "Essay: 30-day average (changes/day)", value: "2,567", pct: 37}
- {label: "Essay: peak day, Oct 10", value: "7,250", pct: 100}
- {label: "Interview: stated daily rate", value: "7,000", pct: 97}
- {label: "Essay: week before the judges", value: "~1,000", pct: 14}
- {label: "Interview: six months earlier", value: "~14", pct: 1}
:::

:::note
Bars are scaled to the 7,250 peak. All values are Spawn's own; the 2,567 average is ARA arithmetic on 77,000 over 30 days. Figures as of the dates the sources were published (Oct 29 and Dec 14, 2026).
:::

The per-head arithmetic Sansbury uses is 7,000 changes across 10 people, or 700 a person, against his own estimate of about 10 per head at Anthropic, which he puts at roughly 30,000 changes a day across a few thousand staff.[^7] That Anthropic figure is also his own, and Anthropic has not published it. Only five of Spawn's ten people work hands-on with the modified Claude Code, so a per-engineer figure would be double.[^4,6]

## 03. The cost side: $3.1M, and how to read "30x payroll"

**Thesis: the cost is the best-supported number in the story, and it supports a strategic bet more than a business result.** Spawn says it spent $3.1 million on tokens in the 30 days before the essay, about 30 times payroll.[^4,3] Dividing out, 30x implies monthly payroll near $103,000, or roughly $10,000 a month per person, which is plausible for a ten-person team and gives the ratio some internal credibility.[^4]

Spread across 77,000 changes, $3.1M is about $40 a change, which matches the figure in the interview recap, where Sansbury says cost per change fell from thousands of dollars fully human to about $40.[^4,7] The AI Bacon summary warns this is probably an overstatement of engineering cost, because part of the spend funds creators' usage, and says Spawn would rank in Anthropic's top 250 customers even without the free Opus 5.5 given to creators.[^8]

The annualization is less consistent. At $3.1M a month the run-rate is $37.2M a year, while the Creator Economy writeup cites about $32M a year, which would imply closer to $2.7M a month.[^5,4] That gap may simply be rounding or a different month, but it shows how loosely the headline spend travels between outlets.

:::stats
- {label: Token spend, value: "$3.1M", note: "30 days to Oct 29, 2026"}
- {label: Implied payroll, value: "~$103K", unit: "/month", note: "ARA arithmetic on 30x"}
- {label: Cost per change, value: "~$40", note: "spend / 77,000"}
- {label: Annualized, value: "$37.2M", note: "vs ~$32M reported"}
:::

One more datapoint on cost per unit: a write-up lists Fable 5 at $10 input and $50 output per million tokens against $4 and $20 for Opus 5.5, a 2.5x premium.[^6] That price sheet is single-sourced and ARA could not confirm it on Anthropic's own pricing page, so treat the ratio as indicative.

The counterpoint is that no revenue, margin or retention figure is disclosed. The platform is free to build and play, with monetization planned through status purchases, in-game ads and product placement, so cost efficiency per change says nothing yet about cost efficiency per dollar earned.[^7,6] Spawn also says usage has doubled weekly since early September and that it reached 1,000 concurrent players two months after launch,[^7] but concurrent users are not revenue.

## 04. The architecture: no pull requests, hourly sync, judges

**Thesis: Spawn replaced per-change review with three substitutes, and the design is coherent even if its evidence is thin.** Agents edit live code directly instead of opening pull requests, because messaging overhead grew quadratically with fleet size; Sansbury calls the replacement stigmergy, coordination through the shared environment.[^4,8] The AI Daily Brief episode adds that agent-to-agent chatter ballooned until pull requests were eliminated, and that a fixer agent is spawned when something breaks.[^9]

The three substitutes are these.

1. **A fixed sync point.** Messy intermediate states are tolerated, janitor agents clean up, and everything must reconcile hourly. An hour without a ship counts as a SEV-0.[^8,3]
2. **Fast, narrow rollback.** Rollback is reported at about 30 seconds and scoped to the broken piece. For one incident the sources agree on the stages (about 8 minutes of player impact before declaration, a fix live roughly 11 minutes later, stable about 4 minutes after that) but word the clock start differently.[^4,6,9]
3. **A big test environment.** The full suite runs against the latest code every 15 minutes on about 5,000 vCPUs, 17 TB of RAM and 150 GPUs, and helper agents that did not write a change try to break it before it lands.[^8]

:::timeline
- {date: "2026-06-09", headline: "Fable 5 launches", body: "Anthropic releases Fable 5 and Mythos 5.[^16]"}
- {date: "2026-06-12", headline: "US export directive", body: "Anthropic suspends both models for all users.[^16,17]"}
- {date: "2026-07-01", headline: "Fable 5 returns", body: "Access restored globally after controls were lifted June 30.[^16,18]"}
- {date: "2026-10-06", headline: "AI judges go live", body: "First eight days: 7,296 decided, 2,213 sent back, 1,863 held.[^8]"}
- {date: "2026-10-29", headline: "Founder essay", body: "77,000 changes, $3.1M tokens, 10 people.[^2]"}
- {date: "2026-12-14", headline: "Lonsdale interview posted", body: "7,000 changes a day, 1,000-2,000 agents.[^1,7]"}
:::

### The judges are the most interesting subsystem

Sansbury woke to about 700 open questions, mostly ones he had already answered, so Spawn built per-person principles and judges from two years of recorded calls. A judge either rules and cites the earlier answer, sends a flawed question back, or holds it for a human.[^8] In the first eight days from October 6, the judges decided 11,372 questions in total, and Sansbury personally decided 27.[^8]

:::donut(center-label="100%")
- {label: "Decided from precedent (7,296)", value: 64.2}
- {label: "Sent back to agents (2,213)", value: 19.5}
- {label: "Held for a human (1,863)", value: 16.4}
:::

About 64% of questions were resolved by precedent, 19% bounced and 16% escalated, a pattern that fits a system where most decisions are repeats.[^8] The interview recap adds that a decision agent handles about 90% of the roughly 700 decisions a day waiting on the founder, and the context engine behind it captures every Slack message, call and meeting since founding.[^7] That is a large data-governance surface, and its growth is a real risk the sources flag rather than quantify.

The counterpoint is survivorship: the judges apply the founder's past rulings, so they scale consistency, not correctness. A bad principle gets replicated 7,296 times in eight days. Sansbury himself says agents struggle to notice when they have drifted off course for days and will not propose radical ambition on their own.[^9]

## 05. Quality: three revert numbers that do not match

**Thesis: the revert rate is the claim that most needs scrutiny, and Spawn's own figures disagree by an order of magnitude.** The essay reports 1,055 of 123,548 changes reverted over the past year, a rate of about 0.85%, and the AI Daily Brief recap rounds this to about 1,000 of 123,000.[^6,9] In the interview recap, Sansbury cites a reversion rate of 0.05%, against under 2% for what he calls elite human teams.[^7] At 0.05%, the same 123,548 changes would have produced about 62 reverts, so the reported 1,055 is about 17 times higher.[^6,7]

There are charitable readings: the 0.05% could be a recent window rather than the year, or a different definition of revert (full reverts only). But the interview recap does not give a window, so the numbers cannot be reconciled from outside.

:::rank-list
- {label: "GitHub Copilot agentic PRs (MSR 2026)", value: "7.6%", pct: 100}
- {label: "All agentic PRs, 33,580 sampled (MSR 2026)", value: "2.66%", pct: 35}
- {label: "'Elite human teams' (Sansbury's claim)", value: "<2%", pct: 26}
- {label: "Spawn, essay (1,055 / 123,548)", value: "0.85%", pct: 11, highlight: true}
- {label: "OpenAI Codex agentic PRs (MSR 2026)", value: "0.7%", pct: 9}
- {label: "Spawn, interview", value: "0.05%", pct: 1, highlight: true}
:::

:::note
The populations differ and are not comparable like-for-like: the MSR study counts pull requests containing at least one reverting commit across open-source GitHub repositories, while Spawn counts changes without PRs. Rank order is illustrative, not a ranking of quality. Sources: MSR 2026 Mining Challenge; Spawn figures from the essay and interview recaps.
:::

The independent benchmark is an MSR 2026 Mining Challenge study of 33,580 agentic pull requests from five agents (Claude, Copilot, Cursor, Devin and Codex), which found that 2.66% contain at least one reverting commit, ranging from 0.7% for Codex to 7.6% for Copilot.[^11] In a manual analysis of 500 reverting commits, the authors found the leading causes were unintended side effects and overengineering (22.33%) and functional incorrectness (22.13%), and concluded agents struggle more with scope and context than with raw defects.[^11] The study's abstract gives no human baseline, so the 2.66% cannot by itself say whether agents revert more or less than people do; a red-team search surfaced a reported human baseline of 4.68% in the full paper that ARA could not confirm, and if accurate it would make the agent rate look better, not worse.[^11] A companion study on failed agentic PRs uses the same AIDev subset of over 33,000 pull requests.[^12]

Why a low revert rate may mean less than it seems:

- **Fix-forward hides defects.** Spawn's stated practice is to put fixes on top of imperfect changes rather than roll back, which reduces counted reverts without reducing defects.[^4]
- **Reverts need a detector.** A bug no one notices is never reverted. For a game whose users are tolerant of glitches, the detection bar is lower than for payments software.[^3]
- **Denominators differ.** Counting small, fast changes inflates the denominator relative to PR-based studies, so a per-change rate and a per-PR rate are not the same unit.

### Independent evidence on speed and stability

The 2025 DORA report, retitled the State of AI-assisted Software Development, found the 2024 negative link between AI and throughput had turned positive, but that AI adoption "is currently associated with increasing instability."[^13] DORA's explanation is that acceleration exposes weak downstream controls, so without strong automated testing, version control and fast feedback, more change volume produces more instability.[^15,13] Spawn is, in effect, a bet that its test farm and rollback machinery are the controls DORA says are missing elsewhere. RedMonk's reading is that stability, not speed, remains the defining metric.[^13]

:::callout(kind=warn, label="What is missing")
The essay reports no user-visible regression rate, uptime, support-ticket volume or retention. Throughput plus revert counts is the weakest possible evidence of quality, and DORA's own finding is that throughput gains and instability coexist.[^13]
:::

## 06. Model dependency: the single point of failure

**Thesis: Spawn's strongest claim is also its most fragile, because it says only one vendor's frontier model works.** Sansbury says the approach only worked with Anthropic's Fable models and that Opus 5.5 does not quite hack it.[^4,3] The documented supply event is real: Anthropic launched Fable 5 and Mythos 5 on June 9, 2026, and on June 12 a US export-control directive barred access for any foreign national, which Anthropic could not verify in real time, so it suspended both models for all users.[^16,17] The controls were lifted June 30 after Anthropic agreed to security commitments, and Fable 5 began returning globally on July 1.[^16,18,20]

That is a 19-day window, from June 12 to July 1, during which the model Spawn depends on was unavailable to everyone. Spawn has not published its change counts for the period, so the effect of the outage on its output cannot be checked.[^4]

Three tensions in the model story deserve scrutiny:

- **Opus 5.5 is doing real work at Spawn.** The same company says Opus 5.5 does not quite hack it for the fleet, yet explainx reports that Savi, the in-game agent, ran on Opus 5.5 when it coordinated over 10,000 agents for three days at about $100,000 on a 15-minute launch video, and the AI Bacon summary says creators get free Opus 5.5 usage.[^4,8] These claims are self-reported, the Opus 5.5 detail is unconfirmed outside that account, and "agent" is undefined.[^4]
- **The comparisons are anecdotes.** The GPT-6 Astra story, where asked to fix security issues it "made the insecure things secure by turning them off," is vivid, but it is one team's experience on one workload, not a benchmark.[^3,4] The AI Bacon summary notes Sansbury is a heavy Anthropic customer who compared models on one unusual workload.[^8]
- **Vendor concentration is a business risk, not just a technical one.** A change in price, policy or availability flows directly into the cost line that is already 30 times payroll.[^8,16]

:::slope(left-label="Opus 5.5", right-label="Fable 5", unit="$/Mtok")
| Price per million tokens | Opus 5.5 | Fable 5 |
|---|---|---|
| Input | 4 | 10 |
| Output | 20 | 50 |
:::

:::note
Prices are from a single secondary write-up (Magica, Oct 29, 2026) and are not confirmed against Anthropic's pricing page; treat as indicative.
:::

## 07. The Spawn 7 engine story and the limits of single-source claims

**Thesis: the newest claims are the least verified.** An aggregator reports that Spawn's engine is about 7 million lines of code maintained by agents, rewritten five times in a few weeks, with an unreleased Spawn 7 running 900 times faster than its predecessor.[^10] That story rests on one source, a Chinese-language InfoQ item, and offers no benchmark methodology or definition of what 900x measures.[^10] It also carries the claim that the engine is maintained with no human code review, which is the aggregator's summary, not a direct quote.[^10]

The same site records Sansbury's own caveat that agents do well at local optimization but struggle with global architectural decisions, so humans set architecture and agents implement it.[^10] That matches the essay, where one agent spent two days and $100,000 on 1 to 3% improvements until a human prompt about loading a huge world on a phone produced the renderer rewrite that yielded about 25x efficiency in six days.[^8] The implication is that the human contribution is concentrated in a few high-leverage decisions, which the per-head throughput metric does not capture.

The Creator Economy podcast page lists a quote, "Our agents do about 1,000 people's worth of work," and a claim of 70,000+ PRs shipped in a month, against the essay's 77,000 changes, plus a $32M annual Claude bill.[^5] Most of that page is paywalled, so ARA could not verify context for any of these.

## 08. What this implies, and for whom

**Thesis: the transferable ideas do not depend on Spawn's exact numbers.** The AI Bacon and Explainx summaries both distill the same list: make production observable to agents, put hard gates only on irreversible actions such as payments, shrink change size and ship interval when rollback is fast, and measure outcomes rather than change counts.[^8,4] The AI Daily Brief host's skeptical angle is that this is hard to copy: retrofitting an old company is difficult, and most products lack the real-time loop in which users' agents file bug reports that fixer agents resolve within the hour.[^9]

Where it is least likely to transfer:

- **High-stakes domains.** Willison struggles to imagine the style working where failures are costly, and a game is a forgiving testbed.[^3]
- **Regulated change control.** Settings that require documented human approval cannot adopt a no-PR model as is.
- **Low token budgets.** At 30x payroll, the model assumes a spend most startups cannot fund.[^4]
- **Dependence on one vendor's best model.** If Sansbury is right that only Fable works, the method inherits Anthropic's availability and pricing.[^16]

:::compare
- {role: LOWEST, name: "Spawn essay revert rate", value: "0.85%"}
- {role: HIGHEST, name: "Copilot agentic PRs", value: "7.6%"}
- {role: SUBJECT, name: "All agentic PRs (MSR)", value: "2.66%"}
:::

## 09. What could break the thesis

**Thesis: three independent lines of evidence could falsify the "no review, still stable" claim, and none has been run.**

1. **An external incident audit.** Spawn reports one worked incident and a leaked API key caught by spend-anomaly detection within 15 minutes.[^4] Published counts of SEV-0, SEV-1 and user-visible incidents per month would turn anecdote into a rate.
2. **A model swap test.** The claim that only Fable works could be tested by running the fleet on Opus 5.5 for a fixed window and publishing change counts and reverts. Magica's list of what would settle it asks for exactly this: token volume by model, infrastructure costs, revenue and retention, incident rates, and performance with a cheaper model.[^6]
3. **Revenue and retention.** Spawn says top-quartile creators and players spend over 40 hours a week on it and that Roblox took five years to reach 1,000 concurrent players, but gives no revenue, and monetization is still planned.[^7]

Counter-arguments in favor of Spawn deserve equal weight. The cost per change is low if the counts are right, the architecture directly addresses the DORA instability finding by investing in tests and rollback, and the product exists and works well enough that an experienced outside observer enjoyed it.[^3,13] The founder has also published enough figures that the inconsistencies above are visible at all.

Red-team pass: the three load-bearing claims were attacked with fresh searches. The Fable 5 dates and the DORA instability finding drew no contradicting source; the MSR figures held, with one low-severity caveat that a reported human revert baseline of 4.68% may sit in the full paper and was not confirmed.[^11,16,13]

:::position(confidence=medium, horizon="2027-H1")
stance: Spawn is a credible high-spend, high-throughput experiment on a forgiving product, but not yet evidence that review-free shipping is safe. Treat its numbers as upper bounds on throughput and lower bounds on cost until audited.
consensus: Commentators mostly accept the headline figures as directionally right and focus on how to copy the method.
resolves: An external audit publishing incident, revert and regression rates, plus a fleet run on a cheaper model for a fixed window.
:::

:::references
- {id: 1, title: "American Optimist (@AmOptimistShow): 10 Humans, 2,000 AI Agents, >$3M Per Month in Tokens", url: "https://x.com/AmOptimistShow/status/2132565410411163920", source: "X / Twitter", date: "2026-12-14"}
- {id: 2, title: "jacob (@jsnnsa): How I Built the Most AI-Pilled Company in the World", url: "https://x.com/jsnnsa/status/2115623382721126826", source: "X / Twitter", date: "2026-10-29"}
- {id: 3, title: "Simon Willison: How I Built the Most AI-Pilled Company in the World (link post)", url: "https://simonwillison.net/2026/Oct/29/how-i-built-the-most-ai-pilled-company-in-the-world/", source: "simonwillison.net", date: "2026-10-29"}
- {id: 4, title: "Explainx: Spawn AI agent fleet, 77,000 changes, $3.1M tokens, claimed vs verified", url: "https://explainx.ai/blog/spawn-ten-person-company-ai-agent-fleet-3-million-tokens-77000-changes-30-days-no-pull-requests-claimed-vs-verified-2026", source: "explainx.ai", date: "2026-12-03"}
- {id: 5, title: "Creator Economy: How I Built the Most AI-Pilled Company in the World (Jacob Sansbury)", url: "https://creatoreconomy.so/p/how-i-built-the-most-ai-pilled-company-jacob-sansbury", source: "creatoreconomy.so", date: "2026-12-06"}
- {id: 6, title: "Magica: Spawn's $3.1 million monthly AI-token bill", url: "https://magica.com/news/spawn-3-million-monthly-autonomous-agents", source: "magica.com", date: "2026-10-29"}
- {id: 7, title: "StartupHub.ai: Sansbury, 10 humans, 7,000 code changes a day", url: "https://www.startuphub.ai/ai-news/artificial-intelligence/2026/sansbury-10-humans-7-000-code-changes-a-day", source: "startuphub.ai", date: "2026-12-14"}
- {id: 8, title: "AI Bacon: Spawn, a 10-person game startup, spends $3.1M a month on agents that ship hourly", url: "https://aibacon.net/posts/spawn-ten-person-game-startup-3-1m-month-claude-fable-agent-fleet-77000-changes-30-days-ai-judges-30x-payroll.html", source: "aibacon.net", date: "2026-10-29"}
- {id: 9, title: "The AI Daily Brief: How the Most AI-Pilled Company in the World Works", url: "https://aidailybrief.ai/e/2026-10-30", source: "aidailybrief.ai", date: "2026-10-30"}
- {id: 10, title: "Today for AI: Spawn rewrites 7M-line game engine with agents for 900x speedup", url: "https://todayforai.com/en/story/story-cde530c7-176", source: "todayforai.com", date: "2026-12-08"}
- {id: 11, title: "When AI Code Doesn't Stick: reverted changes introduced by AI coding agents (MSR 2026 Mining Challenge)", url: "https://2026.msrconf.org/details/msr-2026-mining-challenge/27/", source: "MSR 2026", date: "2026-04-13"}
- {id: 12, title: "Where Do AI Coding Agents Fail? An Empirical Study of Failed Agentic Pull Requests in GitHub", url: "https://arxiv.org/abs/2601.15195", source: arXiv, date: "2026-01"}
- {id: 13, title: "RedMonk: DORA 2025, State of AI-assisted Software Development", url: "https://redmonk.com/rstephens/2025/12/18/dora2025/", source: RedMonk, date: "2025-12-18"}
- {id: 14, title: "DORA: 2025 State of AI-assisted Software Development (PDF)", url: "https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf", source: "Google Cloud DORA", date: "2025"}
- {id: 15, title: "Google: How are developers using AI? Inside our 2025 DORA report", url: "https://blog.google/innovation-and-ai/technology/developers-tools/dora-report-2025/", source: "Google Blog", date: "2025"}
- {id: 16, title: "VentureBeat: Anthropic is bringing back Claude Fable 5 globally after US lifts export control order", url: "https://venturebeat.com/2026/07/01/anthropic-is-bringing-back-claude-fable-5-globally-after-us-lifts-export-control-order-where-can-enterprises-access-it/", source: VentureBeat, date: "2026-07-01"}
- {id: 17, title: "Greenberg Traurig: Anthropic suspends access to Claude Fable 5 and Mythos 5 following US export control directive", url: "https://www.gtlaw.com/es/insights/2026/6/ai-company-anthropic-suspends-access-to-claude-fable-5-claude-mythos-5-following-us-export-control-directive", source: "Greenberg Traurig", date: "2026-06"}
- {id: 18, title: "Axios: Trump administration lifts restrictions on Anthropic's Fable 5", url: "https://www.axios.com/2026/06/30/trump-anthropic-ai-model-fable-restrictions", source: Axios, date: "2026-06-30"}
- {id: 19, title: "TechRadar: Anthropic's Fable 5 is back after US shutdown it called 'a misunderstanding'", url: "https://techradar.com/ai-platforms-assistants/claude/anthropics-fable-5-is-back-after-us-shutdown-it-called-a-misunderstanding", source: TechRadar, date: "2026-07"}
- {id: 20, title: "The Next Web: US lifts export controls on Anthropic's Fable 5, clearing the model's return", url: "https://thenextweb.com/news/anthropic-fable-5-export-controls-lifted", source: "The Next Web", date: "2026-06-30"}
- {id: 21, title: "CIO: US reverses export restrictions on Anthropic's Fable 5, Mythos 5 AI models", url: "https://www.cio.com/article/4191550/us-reverses-export-restrictions-on-anthropics-fable-5-mythos-5-ai-models.html", source: CIO, date: "2026-07"}
- {id: 22, title: "Engadget: US government allows Anthropic to redeploy its Mythos and Fable AI models", url: "https://engadget.com/2205599/anthropic-redeploy-mythos-fable-ai-models/", source: Engadget, date: "2026-06-30"}
:::
