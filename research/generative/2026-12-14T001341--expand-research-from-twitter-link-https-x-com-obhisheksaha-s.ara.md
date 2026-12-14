---
eyebrow: REPORT · AI MATHEMATICS · NUMBER THEORY
domain: general
title: "Two machine proofs, one hypothesis: what OpenAI's ERH manuscript and the Alpöge–Claude GRH proof do and do not establish"
deck: A mathematician's "psychedelic dream" remark sent us to the primary record. The Lean checks are strong. The human understanding is thin. The two proofs may have little in common.
lede: |
  On 13 December 2026, QMUL number theorist Abhishek Saha described a long flight spent reading OpenAI's new preprint on the Extended Riemann Hypothesis (ERH). He contrasted it with the earlier Alpöge–Claude proof of the Generalized Riemann Hypothesis (GRH). His verdict was that the first is "a psychedelic dream conjured up by a superhuman AI" and the second a human-guided journey through familiar mathematics.[^1] This article tests that framing against the repositories, the independent Lean audits and the commentary available as of 2026-12-14. It could not read the OpenAI PDF itself, so every statement about that paper's method is second-hand.
stats:
  - {label: OpenAI ERH preprint, value: "145 pp.", note: "dated 11 Dec 2026"}
  - {label: Alpöge Lean source, value: "17.4M", unit: lines, note: "20 Nov 2026"}
  - {label: OpenAI ERH Lean modules needed, value: "1,083", note: "~200k lines"}
  - {label: Human-readable full account, value: "None yet", note: "as of 2026-12-14"}
---

## 01. The short answer

Saha's tweet is a reader's impression, not a finding. It is a useful lead because it names a real asymmetry: the two proofs arrive in very different states of human legibility.

:::kv
- {term: "Claim 1 (tweet)", def: "OpenAI posted a ~150-page ERH manuscript that leans on other AI-generated preprints. Supported on the headline: 145 pages, dated 11 Dec, released 12 Dec."}
- {term: "Claim 2 (tweet)", def: "Both OpenAI's proof and Alpöge's start from Stepanov's method. Supported by secondary reports of the OpenAI paper; the paper itself was not read here."}
- {term: "Is ERH proved?", def: "A Lean library compiles under standard axioms and passed independent kernel checks. No expert has published a review of the prose mathematics."}
- {term: "Weak point", def: "Lean certifies that the stated theorem follows, not that the statement is the one mathematicians mean. That step was checked by human reading."}
- {term: "Open question", def: "Whether the 'alien' framing survives once humans read the argument. Nobody has published that account yet."}
:::

Three points frame everything below. First, the strongest evidence is formal, not human: machine-checked Lean libraries audited by named mathematicians.[^7,8] Second, the human-comprehension gap is real and acknowledged even by the proof's champions.[^14,16] Third, the two proofs are claimed to be independent, and OpenAI says the "nature of the argument is very different".[^3]

## 02. What was claimed, and when

The ERH says that for every number field K, each zero of the Dedekind zeta function ζ_K(s) in the strip 0 < Re s < 1 has real part 1/2. The classical Riemann Hypothesis is the case K = ℚ.[^4] The GRH is the same statement for Dirichlet L-functions of primitive characters. Taking the trivial character recovers RH.[^19]

The timeline below is assembled from the Wikipedia chronology and the news and verification pages it cites. Each date is attributed to the page that reports it.

:::timeline
- {date: 2026-08-10, headline: "Anthropic: partial result, not RH", body: "An unreleased Claude raised the proven share of zeta zeros on the critical line from 41.6% to 67.2%; Anthropic said it did not expect the techniques to prove RH.[^17]"}
- {date: 2026-10-06, headline: "OpenAI math repository opens", body: "700+ manuscripts from an internal model, including one on Siegel zeros; Alpöge starts working the same day per the Wikipedia chronology.[^2,4]"}
- {date: 2026-11-20, headline: "Alpöge–Claude Lean proof", body: "About 17.4M lines of Lean covering RH and GRH for Dirichlet L-functions.[^9,15]"}
- {date: 2026-11-21, headline: "Lean FRO and Mathlib Initiative", body: "Joint statement of full confidence; Rubinstein's checks finished 10:10 UTC the same day.[^2,10]"}
- {date: 2026-11-25, headline: "Compact versions", body: "Sernau publishes ~300k-line and ~76k-line editions; Sutherland confirms both on 26 Nov.[^2,20]"}
- {date: 2026-12-04, headline: "Clay reaffirms its rule", body: "The Clay Mathematics Institute repeats its two-year waiting rule, per the Wikipedia chronology.[^2]"}
- {date: 2026-12-07, headline: "Alpöge announces more", body: "ERH, Vojta and abc claimed, with 41 formal statements but no proofs released.[^2,13]"}
- {date: 2026-12-12, headline: "OpenAI ERH drop", body: "145-page paper plus Lean library, in a batch of 12 manuscripts that brings the catalogue to 748.[^3,4]"}
:::

The sequence matters for Saha's contrast. OpenAI's repository predates Alpöge's work. By the Wikipedia chronology, an OpenAI Siegel-zero manuscript was the spark for the Claude effort, which it says began on 6 October.[^2] The December ERH paper therefore arrives after a loop in which each lab's output fed the other's.

## 03. The two proofs, side by side

The shared starting point is Stepanov's method. In 1969 Sergei Stepanov gave an elementary proof of the Riemann hypothesis for hyperelliptic curves over finite fields. Weil had proved it first, in 1940–41, with deep algebraic geometry. Schmidt extended Stepanov's technique and Bombieri simplified it, in an exposition in the 1972/73 Séminaire Bourbaki.[^18]

Saha's two sentences on strategy line up with secondary reporting on both sides. For the Claude proof, the GRH page describes a strategy that bounds a main error term from above and from below so that it cancels, using iterated theta lifts of CM modular forms and a Stepanov-style argument.[^19] Askianakis's analysis credits Claude with suggesting a theta-lift chain of length about √X and connects it to Stepanov's multiplicity argument with Bost's filtered evaluation maps.[^11] For OpenAI's proof, reporting says the method models Stepanov's method as simplified by Bombieri, but replaces a single determinant with a tensor, and uses "arithmetic tensor geometry".[^4,6]

| Feature | Alpöge–Claude (GRH/RH) | OpenAI (ERH) |
|---|---|---|
| Scope of the formal theorem | RH and GRH for Dirichlet L-functions only; Dedekind and Hecke were not checked[^9,10] | RH, GRH, ERH for number fields, plus Hecke and Artin L-function existence results[^8] |
| Author credit | Alpöge with Claude[^15] | "OpenAI"[^3] |
| Original Lean size | 175,187 files, 17,374,215 lines[^9] | 211,642 files in the repo; 1,083 modules (~200k lines) needed[^7] |
| Human-readable account | None complete; write-ups of 265 (incomplete), 665 and 698 pages exist[^2,16] | Paper of 145 pages; no published expert review found[^5,6] |
| Source of new tools | Reuses earlier techniques, per one audit[^11] | New theory said to arise from OpenAI's complexity work[^1,4] |

:::callout(kind=warn, label="Gap in this report")
The OpenAI paper's own text could not be read in this run: GitHub's viewer returned no PDF text and the direct download host was blocked by the run's network policy. The paper sits at the repository path listed in the references.[^21] Everything here about its method comes from the repository README and from secondary write-ups, which agree with each other but have not read the proof either.
:::

## 04. How strong is the machine verification?

The formal evidence is the best part of both cases, and it deserves a precise reading.

For the Alpöge–Claude library, Sutherland reports that all five main theorems use only the three standard axioms `propext`, `Classical.choice` and `Quot.sound`. Two independent kernels, nanoda and con-leche, accepted the full export, and the Lean comparator reported "Your solution is okay!".[^9] Rubinstein's separate check compiled all 175,187 modules and replayed every one through `leanchecker` with zero rejections, plus an independent nanoda check of 1,484,729 declarations.[^10]

For OpenAI's ERH library, Rubinstein's page, last updated on 12 December, compiled 1,083 of 1,083 modules with no errors and found the same three axioms for the five theorems.[^7] Sutherland's page, last updated at 21:00 UTC that day, reports 1,081 modules and 199,784 lines of Lean built only on Mathlib. It found that `leanchecker` accepted 2,008 of 2,008 modules, a total that includes 927 modules from the abc proof.[^8]

:::stats
- {label: Rubinstein replay, value: "1,083 / 1,083", note: "OpenAI ERH modules accepted"}
- {label: Sutherland replay, value: "2,008 / 2,008", note: "incl. 927 abc modules"}
- {label: Alpöge replay, value: "175,187", note: "modules replayed, 0 rejections"}
- {label: Proof rejections, value: 0, note: "in all audit pages read"}
:::

There are four reasons not to over-read this.

**What a pass means.** Both auditors state that a pass shows the formal statements follow from the standard axioms under the kernels used. It depends on those kernels and on Mathlib's definitions matching their intended meaning.[^8,9] Sutherland adds that whether the challenge-file statements capture what the papers claim is a separate question the checks do not settle.[^8]

**Statement fidelity is human work.** Rubinstein "read by hand" the statements. The RH target is Mathlib's own `RiemannHypothesis`. The ERH statement quantifies over any holomorphic continuation of Mathlib's Dedekind zeta series, because Mathlib defines the Dedekind zeta only as a series for Re s > 1 (Sutherland notes its definition returns a junk value of 0 outside that region).[^7,8] That is a reasonable design, but it is exactly the sort of detail on which a formal theorem can drift from the intended one.

**The checkers were AI agents.** Rubinstein's and Sutherland's pages both say the runs were carried out by Claude Code.[^7,8,9] This is a legitimate engineering choice since the kernels, not the agent, supply the guarantee, but it matters for anyone treating "independent" as "human-only".

**Quantity of scope.** The checks cover the main theorems. Rubinstein explicitly says nothing is claimed about the repository's other results or the manuscript beyond the main theorem's truth.[^7]

Mismatched counts across sources show why primary pages should be read. A Sulat write-up reports an ERH solution folder of 631 Lean files and about 78,000 lines, and labels it the reporter's own check.[^4] The auditors count 1,081–1,083 modules and roughly 200,000 lines.[^7,8] The two figures count different things, a folder against the import closure that the theorem needs, and the discrepancy is not evidence of error. It is evidence that casual line counts should not be compared across sources.

:::rank-list
- {label: "Alpöge original (20 Nov)", value: "17,374,215", pct: 100, highlight: true}
- {label: "Sernau readable edition", value: "~300,000", pct: 1.7}
- {label: "OpenAI ERH modules needed", value: "~200,000", pct: 1.2}
- {label: "Compact edition (Heise: ~113k with comments)", value: "~113,000", pct: 0.65}
- {label: "Sernau compact edition", value: "~76,000", pct: 0.44}
:::

The figures come from the auditors' pages, the Sernau README and Heise.[^7,9,16,20] Percentages are proportional to the 17.4M original. Heise's figure counts comments and blanks, which the other counts treat differently, so the bars are comparable only roughly.

## 05. Is the Alpöge proof "human-guided infrastructure"?

Saha's distinction rests on the claim that the Alpöge route stays inside recognisable human number theory. One audit gives partial support and partial resistance.

Askianakis examined 58 operations in the proof. Every one used at least one earlier documented technique. In 48 an earlier argument carries out the whole inference for a comparable purpose. In seven of the remaining ten, combining earlier techniques gives the local conclusion.[^11]

:::donut(center-label="58 steps")
- {label: "Earlier argument does the whole step", value: 48}
- {label: "Combination of earlier techniques", value: 7}
- {label: "Remaining steps", value: 3}
:::

That supports "recognisably human" at the level of local moves. It does not support it for the whole. The same paper says that "none of the five" headline results has an unconditional end-to-end historical derivation, because every reconstruction relies on a shared weighted prime-power estimate that earlier work does not supply at full strength.[^11] It also warns that the selection of 58 operations was retrospective and not a probability sample, that 803,528 of the proof's 807,003 declarations have no semantic link to a catalogued operation, and that no blinded human ratings or matched human-only comparison exist.[^11]

The reaction record is mixed. Terence Tao's preliminary reading is that the proof uses the full power of modern developments on the Langlands program and arithmetic geometry.[^2] Quanta reports Maksym Radziwill saying that Lean proofs shortcut understanding, since the object of mathematics is the question "why?".[^14] Heise's report of the shortened versions quotes Bartosz Naskręcki that the bottleneck is no longer the formal proof but the fact that humans have to read it.[^16]

The human-guided part is a genuine feature of the record. Anthropic's earlier August note describes a non-mathematician asking Claude to "take a real stab" and notes that its early work produced 650 ideas, none of which worked, before a second session succeeded.[^17] For the November proof, Alpöge's own account (as relayed by two secondary sources) credits Claude with the key theta-lift chain of length about √X.[^2,11] Where the ideas came from is therefore attributed to Alpöge's narrative, which is the only evidence available.

:::callout(kind=info, label="Why it matters")
"Human-guided" is a claim about process, and the process evidence is mostly the guide's own account. The Askianakis audit says explicitly that its attribution evidence rests on Alpöge's account.[^11]
:::

## 06. Is the OpenAI proof "alien"?

Here the evidence is thinnest, and the framing is the least tested.

**What we know about provenance.** The repository README says material came from an "unnamed internal OpenAI model", with about 4,000 problems posed, an average of about three hours of ChatGPT Pro thinking compute per result, and filtering into 748 manuscripts across 379 families.[^12] It calls the manuscripts "raw research data" and defers credit and precedence to the community.[^3,12] The paper credits only "OpenAI".[^3,4]

**What is claimed about method.** Reports say the paper builds on OpenAI's 24 November tensor-geometry batch, which Sulat says included a matrix multiplication exponent of 9/4, and which one report calls the "Euclidean geometry of tensors".[^4,6] They also report that the ERH paper claims independence from Alpöge's work.[^3]

**What the one named dissent says.** The Wikipedia chronology quotes David Loeffler saying that OpenAI's proof "doesn't seem to use any of the methods of contemporary number theory at all", set against Tao's description of the Alpöge route as drawing on the Langlands program.[^2] That is consistent with Saha's "alien" contrast, and it is a single comment relayed through a secondary page. It is not a refereed assessment.

**Attached caveat.** The tweet's quoted post, from a Cambridge student who previously worked at OpenAI, says the high-level strategy is hard to absorb.[^1] Neither the tweet nor its quote reads as an endorsement or a refutation; both express difficulty.

The OpenAI record is also weaker on process quality. In October, a sign error led to three withdrawn manuscripts and 14 revised ones, per a news report.[^6] The README warns "some of the unformalized results could have issues" and says about 42% of top-line results are formalised.[^12] For ERH, the Lean checks cover the main theorem, so the 42% figure does not reduce what has been checked there.[^7] It does limit how far one can extend trust to the surrounding batch.

## 07. What would a proof of ERH change, and what would not?

A real proof of ERH has substantial downstream value, with caveats. Consequences listed for GRH/ERH-type hypotheses include a strengthened asymptotic for primes in arithmetic progressions with error O(x^{1/2+ε}), bounds on the least prime in a progression, and polynomial-time guarantees for Miller's primality test, in addition to the Shanks–Tonelli and Ivanyos–Karpinski–Saxena algorithms.[^19] Some historic consequences have since been proved unconditionally, including AKS primality and the weak Goldbach conjecture.[^19]

One scope caution applies across the record. The Alpöge Lean theorems cover Dirichlet L-functions only, not Dedekind, Hecke or automorphic L-functions.[^9,10] That is why OpenAI's formal ERH, if it holds, is a strictly different statement from the Alpöge result, not a duplicate of it. OpenAI's library also includes existence results for Hecke and Artin L-functions with zeros only on the critical line, after omitting finitely many Euler factors.[^8]

The Clay Millennium Prize for RH is a separate matter. The prize rules need journal publication plus a waiting period, and one news report says the repository alone would not qualify.[^6] The Wikipedia chronology records that the Clay Mathematics Institute reaffirmed its two-year waiting rule on 4 December.[^2]

Reading cost is the practical difference today. The 698-page and 665-page write-ups are AI-assisted accounts of the Alpöge proof, and Rubinstein's 265-page conventional account is incomplete.[^2,16] The OpenAI ERH paper is a fraction of that length but has had no published exposition so far.[^5,6]

## 08. The broader pattern: a proof avalanche

Saha's tweet sits inside a fast sequence. Quanta's 11 December dispatch lists, in about two weeks, an invariant-subspace counterexample, a four-dimensional smooth Poincaré disproof, and 4.5 million lines of Lean proving resolution of singularities from an anonymous sender.[^13] Earlier it reports Anthropic and OpenAI releasing Lean-verified proofs on 23 November that VP ≠ VNP.[^14]

Reaction is divided. Quanta quotes Max Lieblich describing "the birth of something truly remarkable" and Tao calling the invariant-subspace counterexample "surprisingly elementary".[^13] The Wikipedia chronology records Granville and Radziwill criticising the lack of human understanding, and Sarnak worrying about commercialisation.[^2] Quanta notes the Leiden Declaration, which calls on mathematicians to "Affirm the humanity of authorship", and reports that about half of new math papers disclose AI contributions, per Epoch AI data.[^14]

## 09. What could break the thesis

The article's position is that the formal evidence is strong, the human evidence is missing, and the "alien versus human" contrast is plausible but untested. Four things could break it.

**A statement-fidelity gap.** The best audits read the statements by hand, and the ERH statement quantifies over analytic continuations because Mathlib defines only the series.[^7,8] A subtle mismatch with the intended ERH would not be caught by any kernel. This is low probability given three independent reads of the challenge files, but it is the one failure the machinery cannot see.

**A human reading that finds the OpenAI route familiar.** Saha's judgment reflects one reader on one flight. A later exposition could show the tensor machinery is a repackaging of known ideas, as the Askianakis audit found for the Claude proof.[^1,11] The two audits would then converge, and the "alien" label would lapse.

**Correction of the OpenAI batch.** If errors surface in the unformalised parts, the batch's reputation shifts, though the ERH main theorem has a separate formal check.[^6,7,12]

**Attribution by self-report.** For the Claude proof, who did what depends on Alpöge's account, and the Askianakis audit says so.[^11] Comparing it with OpenAI's anonymised "OpenAI" authorship is not a like-for-like contrast.

Counter-evidence worth recording on the other side: both proofs passed multiple independent kernels, and the Alpöge library's check was reproduced by two mathematicians and several kernels.[^9,10] The red-team pass on the top claims is recorded in the run's findings file, not here.

## 10. Verdict and what to watch

Saha's framing holds in outline: the two proofs differ in legibility, and the OpenAI proof has had no published human exposition.[^1,6] It overstates in two places if taken as established. The "recognisably human" label for the Claude proof is supported only at the level of local steps,[^11] and "alien" for the OpenAI proof rests on a first read and one named dissent.[^1,2]

Watch these signals over the next weeks: an exposition from an expert not affiliated with either lab; a Lean statement review by someone other than the auditors; a Clay or journal response; and whether the OpenAI change log lists corrections to the ERH paper.[^6,12]

The sources reviewed here are first-party repositories and audit pages, news and Wikipedia secondary accounts, and one academic audit. The tweet itself was read through a public mirror because the runner's X client had no configured accounts.[^1]

:::references
- {id: 1, title: "Abhishek Saha tweet (via fxtwitter mirror), 13 Dec 2026", url: "https://api.fxtwitter.com/ObhishekSaha/status/2132028542888071474", source: "X/Twitter via fxtwitter", date: "2026-12-13"}
- {id: 2, title: "Alpöge's proof of the Riemann hypothesis", url: "https://en.wikipedia.org/wiki/Alp%C3%B6ge's_proof_of_the_Riemann_hypothesis", source: Wikipedia, date: "2026-12-13"}
- {id: 3, title: "OpenAI Releases Its Own Proofs Of The Riemann Hypothesis And abc Conjecture, Days After Claude-Assisted Claims", url: "https://officechai.com/ai/openai-releases-its-own-proofs-of-the-riemann-hypothesis-and-abc-conjecture-days-after-claude-assisted-claims/", source: OfficeChai, date: "2026-12-13"}
- {id: 4, title: "OpenAI posts a paper on the extended Riemann hypothesis", url: "https://news.sulat.com/2026/12/13/openai-math-repository/", source: Sulat, date: "2026-12-13"}
- {id: 5, title: "OpenAI Claims Proofs of abc and Riemann: What's Checked", url: "https://cellcog.ai/blog/openai-abc-riemann-proofs/", source: CellCog, date: "2026-12-13"}
- {id: 6, title: "OpenAI claims proofs of the extended Riemann hypothesis and abc, still unverified", url: "https://pasqualepillitteri.it/en/news/42273/openai-12-manuscripts-extended-riemann-abc-schanuel-claims", source: "Pasquale Pillitteri", date: "2026-12-13"}
- {id: 7, title: "Rubinstein: independent check of OpenAI's ERH Lean proof", url: "https://mrubinst.github.io/openai-erh-lean-check/", source: "M. Rubinstein, Waterloo", date: "2026-12-12"}
- {id: 8, title: "Sutherland: verification of OpenAI family 384 Lean proofs", url: "https://math.mit.edu/~drew/erh/", source: "A. Sutherland, MIT", date: "2026-12-12"}
- {id: 9, title: "Sutherland: verification of the Alpöge Lean proof", url: "https://math.mit.edu/~drew/grh/", source: "A. Sutherland, MIT", date: "2026-11-27"}
- {id: 10, title: "Rubinstein: verification of the RH/GRH Lean formalization", url: "https://mrubinst.github.io/grh-lean-verification/", source: "M. Rubinstein, Waterloo", date: "2026-11-21"}
- {id: 11, title: "Recombining earlier mathematics in an AI-assisted proof (Askianakis)", url: "https://arxiv.org/html/2612.00887v1", source: arXiv, date: "2026-12-01"}
- {id: 12, title: "openai/math repository README", url: "https://github.com/openai/math", source: GitHub, date: "2026-12-12"}
- {id: 13, title: "The AI avalanche continues to sweep over math", url: "https://www.quantamagazine.org/the-ai-avalanche-continues-to-sweep-over-math-20261211/", source: "Quanta Magazine", date: "2026-12-11"}
- {id: 14, title: "Quanta Magazine math and AI dispatch, 5 Nov to 11 Dec", url: "https://www.quantamagazine.org/update/169569/", source: "Quanta Magazine", date: "2026-12-11"}
- {id: 15, title: "Anthropic mathematician claims to prove Riemann hypothesis", url: "https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/", source: "Scientific American", date: "2026-11-20"}
- {id: 16, title: "Riemann hypothesis: Claude cuts AI proof by more than 99%", url: "https://www.heise.de/en/news/Riemann-hypothesis-Claude-cuts-AI-proof-by-more-than-99-11539304.html", source: heise online, date: "2026-11-26"}
- {id: 17, title: "Anthropic: Claude and the Riemann zeta zeros", url: "https://www.anthropic.com/research/riemann-zeta", source: Anthropic, date: "2026-08-10"}
- {id: 18, title: "Sergei Stepanov (mathematician)", url: "https://en.wikipedia.org/wiki/Sergei_Stepanov_(mathematician)", source: Wikipedia}
- {id: 19, title: "Generalized Riemann hypothesis", url: "https://en.wikipedia.org/wiki/Generalized_Riemann_hypothesis", source: Wikipedia}
- {id: 20, title: "lsernau/grh-lean", url: "https://github.com/lsernau/grh-lean", source: GitHub, date: "2026-11-25"}
- {id: 21, title: "OpenAI: The extended Riemann hypothesis for Dedekind zeta functions (paper path, unread)", url: "https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf", source: GitHub, date: "2026-12-11"}
:::
