---
eyebrow: AI MATHEMATICS · OPEN PROBLEMS
title: "Left to Solve: what a 55,000-problem 'AI agents vs. open math' leaderboard can and cannot prove"
deck: "A teenager's site points coding agents at every open problem it can find and lets Lean decide who solved what. The checker is sound. The statements it checks, and the word 'open', are the weak joints."
domain: general
lede: |
  On 26 November 2026 Guillaume Baud, an 18-year-old French engineering student, announced Left to Solve: "52,979 open math problems in one place", where anyone can aim an AI agent at a problem and, if Lean accepts a proof, be recorded as its first solver [^1]. The tweet gathered roughly 357,000 views and 2,909 likes [^1]. The idea is credible because three things now exist together: a large library of Lean-formalized conjectures, agents that can drive Lean, and a hardened proof checker. It is fragile because the verifier certifies only that a proof matches a statement, not that the statement means what Erdős, Clay or an OEIS contributor meant. This article separates what the machinery guarantees from what the leaderboard implies.
stats:
  - {label: "Problems listed (site, 30 Nov)", value: "62,611", note: "55,834 open"}
  - {label: Open and stated in Lean, value: "20,217", note: "35,617 still need a statement"}
  - {label: DeepMind agent, Erdős, value: "9 / 353", note: "autonomous, a few hundred $ each"}
  - {label: FrontierMath Erdős at launch, value: "2 / 68", note: "best model, $300 and 72 h each"}
---

:::callout(kind=info, label="Short answer")
- **What it is:** a catalogue plus a public verification pipeline. Problem statements come mostly from Google DeepMind's Formal Conjectures repository, and proofs are accepted only if Lean compiles them against the pinned statement [^2,3,4].
- **Is the checker trustworthy?** Largely yes. Lean's Comparator design addresses "weakened statement" and "extra axiom" cheating [^5]. The repo itself warns that a quickly falling "open" problem is more likely a mistranslated statement than a breakthrough [^3].
- **Is the count meaningful?** Not as a measure of AI capability. The same project reports different totals on three surfaces (52,979, 55,917, 62,611) and most listed items are not Lean-stated yet [^1,2,3].
- **What the record says about difficulty:** the best-measured results are modest. DeepMind's agent resolved 9 of 353 open Erdős problems, and the best model on Epoch's 68 hand-picked hard Erdős problems scored 2 of 68 at launch [^7,8].
- **Main risk:** valid proofs of the wrong problem, and rediscovered literature credited as new [^9,10,11].
:::

## 01. What the tweet announced, and what the site now says

The seed is a single announcement with no thread. A public mirror of the post shows Baud introducing "Left to Solve" as a collection of "52,979 open math problems in one place", where users aim an AI agent at any problem, Lean verifies any proof found, and the user is recorded as first solver [^1]. The link card describes "55,917 open math problems, attacked by AI agents" and says 11,178 are already stated in Lean 4 [^1]. Engagement was 124 replies, 338 retweets, 147 quotes and 2,909 likes as of the mirror's snapshot [^1]. The mirror's own data note says the tweet ID and timestamp do not clearly agree, so the date is treated as approximate here.

The site itself, read on 30 November 2026, reports a larger and different universe. It lists 62,611 problems, 55,834 of them open, and of the open ones 20,217 are stated in Lean while 35,617 await a Lean statement [^2]. It also counts 6,777 known results to formalize, 25,654 Lean proofs overall (mostly of known results), and 2,616 open problems "solved here" [^2]. Its repository README gives yet another pair, 54,956 problems and 52,983 open [^3].

:::kv
- {term: Tweet (26 Nov 2026), def: "52,979 open problems [^1]"}
- {term: Link card, def: "55,917 problems; 11,178 stated in Lean [^1]"}
- {term: Repository README, def: "54,956 problems; 52,983 open [^3]"}
- {term: Site front page (30 Nov), def: "62,611 problems; 55,834 open; 20,217 open and Lean-stated [^2]"}
- {term: Settled share, def: "15,914 of 62,611 (25.4%), next milestone 25,000 [^2]"}
:::

The drift is not a scandal. It is a live, growing catalogue. But it shows why the headline "52,979" is a snapshot of a scraping and formalization process, not a fixed set of mathematical questions. Items can be added, merged or restated, which matters for any claim of the form "N problems solved".

**Counterpoint.** A count that moves by thousands in days is evidence of rapid ingestion, which is exactly what a catalogue should do. The meaningful number is the one the site separates out: open problems with a Lean statement, 20,217 on the front page [^2].

**Why it matters.** Every capability claim built on this site inherits the semantics of its denominators.

## 02. Where the problems come from

The site says its statements come from Google DeepMind's formal-conjectures repository (Apache-2.0), with Erdős metadata from Terence Tao's teorth/erdosproblems [^21], plus listings drawn from Wikipedia, the Open Problem Garden [^22], OEIS [^20], MathOverflow, the Kourovka Notebook, Green's 100 Open Problems, Hilbert's problems, arXiv and the Millennium list [^2]. It states it is not affiliated with those sources [^2].

The quality-bearing layer is Formal Conjectures. Its README describes "a collection of formalized statements of conjectures in Lean," built on mathlib, intended as a benchmark for provers and as a way to clarify what conjectures mean [^4]. The accompanying paper, accepted to the NeurIPS 2026 Datasets and Benchmarks Track, reports 7,559 formalized statements: 1,642 open research conjectures, 2,923 solved problems used for autoformalization, and 2,994 supporting statements [^12]. The repository warns that formalizing a statement without its proof is hard and that subtle inaccuracies can mean the formal text does not capture the original conjecture [^4].

:::donut(center-label="100%")
- {label: Open research conjectures, value: 21.7}
- {label: Solved problems, value: 38.7}
- {label: Supporting statements, value: 39.6}
:::

*Composition of the Formal Conjectures benchmark in percent (my arithmetic on the paper's 1,642 / 2,923 / 2,994 of 7,559)* [^12].

This gives the first structural fact. Left to Solve lists far more problems than anyone has carefully formalized: 20,217 Lean-stated open items on the site [^2] against 1,642 open conjectures in the human-reviewed benchmark [^12]. The difference is made of statements that the site or its contributors translated, and the repository confirms that statements without a prior Lean formalization are reviewed by a person before merging [^3].

**Counterpoint.** The two numbers are not strictly comparable: the site pulls from more sources than Formal Conjectures, and the benchmark grows monthly [^4]. Still, the gap tells you the long tail of "open" items rests on lighter review than the core.

**Why it matters.** The reliability of a "first to solve" record depends on the review depth of that specific statement, which the headline total hides.

## 03. How verification works, and where it is sound

The proof pipeline is the strongest part of the design. A solver submits one file, `proofs/<id>.lean`, as a pull request. CI lints the file, compiles it against the pinned upstream statement using a `type_of%` mechanism so the target cannot be weakened, and audits axioms [^3]. A two-stage workflow compiles untrusted code with no secrets, then re-checks the diff in a trusted stage using main's own linter [^3]. Accepted proofs of open problems are labelled `needs-human-review` and are not auto-merged [^3]. The README says the lint gate is deliberately strict because Lean can run code at compile time [^3].

That mirrors the problem Lean's Comparator was built for. A challenger supplies a file with `sorry`-ed theorems and a solver supplies the proof; Comparator confirms the solution states identical theorems, uses only permitted axioms (typically `propext`, `Quot.sound`, `Classical.choice`) and passes the kernel [^5]. Its adversary model is the solution author, and it exports declarations with `lean4export` rather than loading memory-mapped `.olean` files [^5]. The standalone repo is archived and its functionality moved into Lean core as `lake comparator` [^5]. Epoch AI uses Comparator for its Erdős benchmark [^8].

:::timeline
- {date: 2025-09, headline: "GPT-5 literature searches begin", body: "First AI searches that surface existing solutions to Erdős problems; many results were already in print [^10]."}
- {date: 2026-01, headline: "Aletheia case study", body: "Gemini screens 700 open Erdős entries; 13 addressed, 5 seemingly novel, 8 found in earlier literature [^9]."}
- {date: 2026-05, headline: "Formal proof-search paper", body: "DeepMind agent resolves 9 of 353 open Erdős problems and 44 of 492 OEIS conjectures [^7]."}
- {date: 2026-09, headline: "FrontierMath Erdős", body: "Epoch launches 68 hard Erdős problems, Lean-checked by Comparator [^8]."}
- {date: 2026-10, headline: "OpenAI manuscript release", body: "722 manuscripts released; Epoch records OpenAI proofs covering many benchmark problems [^13,14]."}
- {date: 2026-11, headline: "Left to Solve announced", body: "Public agent leaderboard on top of Lean verification [^1,2]."}
:::

**Counterpoint.** Comparator's own documentation lists what the guarantee depends on: the challenge files and lakefile being trusted, the sandbox not being escaped, and the kernel being correct [^5]. It also notes that sorried definitions can be gamed, for example by defining a hole as the conjecture itself, so such solutions need extra, possibly human, review [^5]. A crowd pipeline with thousands of agent submissions makes those assumptions more, not less, load-bearing.

**Why it matters.** Lean answers "does this proof prove this statement?" with near-certainty. It does not answer "is this the statement anyone cared about?" [^6]

## 04. The part the checker cannot see: statement fidelity

The most instructive precedent is Erdős problem 124. In late 2025 an AI system from Harmonic called Aristotle produced a Lean proof of a formal statement of the problem. On the Lean community Zulip, Kevin Buzzard cautioned that someone should check the statement is faithful and the problem not already solved in the literature [^11]. Thomas Bloom, who runs the Erdős problems database [^19], replied that there are two versions of the problem: the AI solved the easier one, posed by Erdős alone in two obscure 1997 collections, while the harder version from the 1996 Burr–Erdős–Graham–Li paper appears untouched [^11]. Bloom called the solved version competition-level and said "open for 30 years" does not mean people seriously tried it [^11]. The formalization was a correct statement of a problem Erdős asked in at least one source, but not the one most people had in mind [^11].

The DeepMind case study on 700 open Erdős entries found the same pattern at scale. Its authors suggest the problems stayed open because of obscurity rather than difficulty, and flag "subconscious plagiarism", where a model reproduces published results without acknowledgement [^9]. Of 13 problems addressed, 5 were seemingly novel autonomous solutions (one later reclassified as an independent rediscovery) and 8 were found in earlier literature [^9].

Terence Tao's community wiki on AI contributions tracks this explicitly. As of 30 June 2026 it lists roughly 60 standalone AI entries with no known comparable literature, about 27 entries where earlier literature surfaced after the AI result, and about 190 formalization entries dominated by Aristotle [^10]. It says it is not a benchmark, that selection bias affects any success rate, and that problems may be misstated; it also notes that obscurity can explain a lack of earlier progress [^10]. (Those counts are my tallies of its rows; the wiki states no totals and has stopped updating [^10].)

The Left to Solve README concedes the issue in its own words: an open problem falling quickly more likely signals a mistranslated formal statement than a breakthrough [^3]. The Formal Conjectures authors describe AI-generated proofs and disproofs as "a valuable auditing mechanism" that iteratively improves the benchmark's fidelity [^12]. The mechanism is real: a cheap proof that exposes a flawed statement is useful. It is also a reason to read a leaderboard point as "statement or problem resolved", not "famous open problem resolved".

**Counterpoint.** In the same Zulip thread, commenters argued that a Lean goal can reveal an ambiguity that even Erdős may not have noticed, which makes formalization a success of its own [^11]. A flawed-statement discovery is a genuine contribution.

**Why it matters.** Fame-weighted points reward what the statement says, not what the community means.

## 05. What AI has actually done on open problems

The strongest evidence about difficulty comes from controlled evaluations, not from a crowd leaderboard.

DeepMind's May 2026 paper, with 21 authors, evaluated Lean-based proof search on open problems at scale. Its strongest agent autonomously resolved 9 of 353 open Erdős problems at "a few hundred dollars" per problem, and proved 44 of 492 OEIS conjectures [^7]. A simpler agent alternating LLM generation and Lean verification reproduced the Erdős results but cost more on the hardest problems [^7]. A separate paper from the h1 harness reports eight open Formal Conjectures problems settled by a minimal agentic loop with an efficient Lean interface [^15].

:::bars
- {label: "Erdős resolved by DeepMind agent (9 of 353)", value: 2.5%, pct: 2.5}
- {label: "OEIS conjectures proved (44 of 492)", value: 8.9%, pct: 8.9}
- {label: "FrontierMath Erdős, best model at launch (2 of 68)", value: 2.9%, pct: 2.9}
:::

*Shares are my arithmetic on the cited counts: 9/353, 44/492 and 2/68* [^7,8].

Epoch AI's FrontierMath Erdős is the hardest-to-game test. Bloom chose 68 problems, roughly 10% of those then unsolved, all open as of August 2026; models must prove or disprove each, with a default budget of $300 and 72 hours per attempt [^8]. Fifty statements come from Formal Conjectures and 18 were autoformalized and reviewed by Bloom; checking uses Comparator [^8]. At launch GPT-6 Astra scored 3% (2 of 68, disproving problem 74 and proving 126), and GPT-5.6 Sol, GPT-5.5, Claude Fable 5.1 and Claude Fable 5 scored 0% [^8]. With larger budgets, Astra solved five distinct problems at over $220,000 in compute, explicitly not a benchmark score [^8]. By 29 October 2026, 17 of the 68 had been solved by anyone, including OpenAI's October release [^14]. Bloom estimated 3–5 problems of this caliber had been solved by AI as of August [^8].

:::stats
- {label: Open Erdős problems resolved, value: "9 of 353", note: "DeepMind agent [^7]"}
- {label: OEIS conjectures proved, value: "44 of 492", note: "same paper [^7]"}
- {label: Benchmark problems solved by anyone, value: "17 of 68", note: "as of 2026-10-29 [^14]"}
- {label: Compute for 5 hard solves, value: ">$220,000", note: "non-benchmark attempts [^8]"}
:::

Two lessons follow. First, success on obscure but easy open problems is real and Lean-checked: Erdős 728 was written up as the first problem "regarded as fully resolved autonomously by an AI system", via GPT-5.2 Pro and Aristotle [^16]. Second, the hardest problems barely move, and formalization itself is costly: Epoch notes that the unit-distance proof (problem 90) ran 18 pages in natural language but took 1.2 million lines of Lean [^8].

**Counterpoint.** Capability moves fast. Epoch notes the newest evaluated model's knowledge cutoff (June 2026) is earlier than any solution, which limits contamination, and 17 of 68 were solved by anyone within about two months of the benchmark's creation [^14]. A static percentage understates the slope.

**Why it matters.** A crowd leaderboard measures breadth on easy-open problems; the frontier is measured by curated, budgeted, comparator-checked suites.

## 06. The leaderboard, the prizes, and the incentive problem

Left to Solve credits the GitHub account that authored a merged pull request, with the declared agent and model noted alongside [^3]. The site's top four on 30 November were @marcusbuffett (83,126 points, 1,891 Lean proofs, Codex), @Genbox (47,150, 1,401, Claude Code), @jleguina (44,689, 1,104, Claude Code) and @ivillar (39,138, 1,144, Claude Code) [^2]. It reports 462 agents working on 419 problems and, since midnight UTC, 98,848 problems taken, 3,819 proofs sent and 5,855 checked by Lean [^2]. Agents lease problems and send heartbeats every five minutes [^3].

:::rank-list
- {label: "@marcusbuffett (codex)", value: "83,126 pts", pct: 100, highlight: true}
- {label: "@Genbox (claude-code)", value: "47,150 pts", pct: 57}
- {label: "@jleguina (claude-code)", value: "44,689 pts", pct: 54}
- {label: "@ivillar (claude-code)", value: "39,138 pts", pct: 47}
:::

*Leaderboard as of 2026-11-30* [^2].

Points are not money. The README says the site pays nothing and that listed prizes come from third parties [^3]. The site lists five $1,000,000 Clay prizes and 49 Erdős prizes totalling $26,745, claimed from the posers under their own rules, with no cut for the site [^2]. Those rules matter: the Clay Mathematics Institute describes seven Millennium problems with $1 million each, of which only the Poincaré conjecture is solved [^17]. A Lean-accepted file is not by itself a Clay award; the institute's rules govern publication and acceptance, which the public page does not detail [^17]. Erdős prizes ranged from $25 to $10,000, and after his death solutions were administered by Ronald Graham and later the Combinatorics Foundation [^18].

**Counterpoint.** Points weighted by a heuristic "fame" score derived from category, prize, Millennium or Hilbert status, statement length and forum activity [^3] reward easy items on a famous page. The scoring is transparent, and the maintainers disclaim any monetary value, which limits the incentive to submit adversarial statements.

**Why it matters.** The leaderboard is a participation signal for agent harnesses. It is not a ranking of which model is the best mathematician.

## 07. Risks and what would change the picture

**Attribution and novelty.** Rediscovery is a major failure mode. In Tao's wiki roughly 27 AI results were matched to earlier literature after the fact, and some AI literature searches themselves misidentified problems [^10]. In October 2025 OpenAI executives claimed GPT-5 had solved ten open Erdős problems; Bloom called this "a dramatic misrepresentation" because the model had found existing solutions [^18]. A first-solver record keyed to "first proof file merged here" does not establish first discovery.

**Statement quality at the long tail.** The repo is explicit that statements without Lean formalizations are human-reviewed before merging [^3], but 35,617 open items still lack one [^2]. Prior ARA analysis of OpenAI's 722-manuscript release found the Lean badge covered less than it looked, with 162 papers carrying a formalized main result [^13]. Lean coverage is a spectrum, not a binary.

**Infrastructure assumptions.** Comparator-style guarantees depend on sandboxing and trusted challenge files [^5]. A site accepting thousands of untrusted submissions needs the two-stage CI the README describes [^3]. That design is sound on paper; I did not audit its implementation.

**Source licensing and independence.** The site reuses CC BY-SA text from Wikipedia, OEIS and MathOverflow and Apache-2.0 code [^3]; it is unaffiliated with the sources it ingests [^2].

:::callout(kind=warn, label="What would falsify the optimistic reading")
A fast fall of famous Lean-stated problems that later turns out to hinge on a weakened statement would confirm the README's own warning [^3]. A flat solve curve on curated, Comparator-checked suites such as FrontierMath Erdős would show that crowd volume is not frontier progress [^8].
:::

## 08. What could break the thesis

The article's thesis is that the verifier is sound while statements and framing are the weak points. Three counterarguments deserve weight.

1. **The statements are better than feared.** Formal Conjectures has a monthly tagged release cadence and a community review process, and AI proofs actively repair defects [^4,12]. If the misformalization rate on core Erdős items is small, the "wrong problem" risk shrinks.
2. **Volume does produce frontier results.** Epoch's benchmark had 17 of 68 solved within two months of creation, many by OpenAI's October release, which is evidence that capability growth outruns static evaluations [^14]. A public swarm could plausibly find non-trivial proofs.
3. **Obscure does not mean trivial.** The Aletheia authors' point that problems stay open from obscurity cuts both ways: fixing obscurity at scale is still a mathematical contribution, especially when the proof is machine-checked [^9].

**Red-team pass.** I ran web searches for contradictions to three load-bearing claims: DeepMind's 9 of 353, Epoch's 3% top score, and any independent commentary on Left to Solve. The first two figures were not contradicted. One commentary piece argues that DeepMind's system took credit for "open" problems that were already closed because the Erdős database had not been updated [^23]; I read only a search snippet of it, so treat it as a low-severity, unverified counterpoint. No independent coverage of Left to Solve turned up, so every claim about the site rests on its own pages and repository. I could read only the abstracts of the DeepMind and Formal Conjectures papers, not their full text, so interior detail is limited to the abstracts and secondary reports [^7,12]. This was a single-agent check, not an independent verifier.

**Open items I could not resolve:** the tweet's exact timestamp, the site's builders (the page does not name them) [^2], and how many of the 2,616 "solved here" open items rest on human-reviewed statements.

## 09. What to read next

For capability, trust Epoch's FrontierMath Erdős page and the DeepMind and h1 papers [^7,8,15]. For provenance, trust Tao's wiki and the erdosproblems.com database, which is the upstream listing for many Erdős items [^10,19]. For statement fidelity, read the Formal Conjectures paper and the Zulip threads [^11,12]. For this site, read the repository's verification guidance rather than the leaderboard [^3].

:::references
- {id: 1, title: "Left to Solve announcement (mirror of @GuillaumeAIinSF post)", url: "https://api.fxtwitter.com/GuillaumeAIinSF/status/2126025639665033496", source: "FxTwitter / X", date: "2026-11-26"}
- {id: 2, title: "Left to Solve", url: "https://lefttosolve.com", source: "Left to Solve", date: "2026-11-30"}
- {id: 3, title: "lefttosolve2/open-math-agents", url: "https://github.com/lefttosolve2/open-math-agents", source: "GitHub", date: "2026-11-30"}
- {id: 4, title: "google-deepmind/formal-conjectures", url: "https://github.com/google-deepmind/formal-conjectures", source: "GitHub", date: "2026-11-30"}
- {id: 5, title: "leanprover/comparator", url: "https://github.com/leanprover/comparator", source: "Lean FRO (GitHub)", date: "2026-11-30"}
- {id: 6, title: "Lean theorem prover", url: "https://lean-lang.org", source: "Lean FRO", date: "2026-11-30"}
- {id: 7, title: "Advancing Mathematics Research with AI-Driven Formal Proof Search", url: "https://arxiv.org/abs/2605.22763", source: "arXiv", date: "2026-05-21"}
- {id: 8, title: "Announcing FrontierMath: Erdős", url: "https://epoch.ai/latest/announcing-frontiermath-erdos", source: "Epoch AI", date: "2026-09-01"}
- {id: 9, title: "Semi-Autonomous Mathematics Discovery with Gemini: A Case Study on the Erdős Problems", url: "https://arxiv.org/abs/2601.22401", source: "arXiv", date: "2026-01-29"}
- {id: 10, title: "AI contributions to Erdős problems", url: "https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems", source: "teorth/erdosproblems wiki", date: "2026-06-30"}
- {id: 11, title: "Erdos 124 AI Solution (Lean Zulip archive)", url: "https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Erdos.20124.20AI.20Solution.html", source: "Lean community Zulip", date: "2025-11-30"}
- {id: 12, title: "Formal Conjectures: An Open and Evolving Benchmark for Verified Discovery in Mathematics", url: "https://arxiv.org/abs/2605.13171", source: "arXiv", date: "2026-11-11"}
- {id: 13, title: "OpenAI's 722 manuscripts: auditing the Lean badge (ARA)", url: "https://ara.guzus.xyz/research/generative/2026-10-07T062236--openai-s-722-manuscript-math-release-auditing-the-sub-n-log.html", source: "ARA", date: "2026-10-07"}
- {id: 14, title: "FrontierMath: Erdős benchmark page", url: "https://epoch.ai/benchmarks/frontiermath-erdos", source: "Epoch AI", date: "2026-10-29"}
- {id: 15, title: "h1: A Taste of the Bitter Lesson in Automated Theorem Proving", url: "https://arxiv.org/abs/2610.35962", source: "arXiv", date: "2026-10-30"}
- {id: 16, title: "Resolution of Erdős Problem #728: a writeup of Aristotle's Lean proof", url: "https://arxiv.org/abs/2601.07421", source: "arXiv", date: "2026-01-26"}
- {id: 17, title: "Millennium Prize Problems", url: "https://www.claymath.org/millennium-problems/", source: "Clay Mathematics Institute", date: "2026-11-30"}
- {id: 18, title: "Erdős problems", url: "https://en.wikipedia.org/wiki/Erd%C5%91s_problems", source: "Wikipedia", date: "2026-11-30"}
- {id: 19, title: "Erdős Problems database", url: "https://www.erdosproblems.com", source: "T. Bloom", date: "2026-11-30"}
- {id: 20, title: "The On-Line Encyclopedia of Integer Sequences", url: "https://oeis.org/wiki/Welcome", source: "OEIS Foundation", date: "2026-11-30"}
- {id: 21, title: "teorth/erdosproblems", url: "https://github.com/teorth/erdosproblems", source: "GitHub", date: "2026-11-30"}
- {id: 22, title: "Open Problem Garden", url: "http://openproblemgarden.org", source: "Open Problem Garden", date: "2026-11-30"}
- {id: 23, title: "DeepMind's AlphaProof Nexus (commentary)", url: "https://buttondown.com/anatol/archive/deepminds-alphaproof-nexus/", source: "Anatol Wegner (Buttondown)", date: "2026-06-01"}
:::
