---
eyebrow: RESEARCH · POST-QUANTUM CRYPTOGRAPHY
title: "Galactic, not imminent: what Anthropic's four lattice papers do and do not break"
deck: A 283-page quantum algorithm against the module lattices behind ML-KEM and ML-DSA, found by an unreleased Claude model, checked by 21 outside cryptographers and a Lean 4 formalization. The scale is asymptotic; the signal is about trend.
lede: |
  On 30 November 2026 Anthropic posted that it had "released a set of theoretical papers on lattice cryptography."[^1] Rumours of an RSA break had circulated for a day; the papers were about something narrower and, for protocol designers, more interesting: a quasi-polynomial quantum algorithm for structured lattices whose cost at deployed parameters is astronomically beyond reach.[^2,3] This brief separates what is proven, what is scaled-out speculation, and what the episode says about AI-driven cryptanalysis.
domain: policy
stats:
  - {label: Papers released, value: "4", note: "plus a Lean 4 formalization"}
  - {label: Lead paper length, value: "283", unit: pages}
  - {label: Ring degree in ML-KEM/ML-DSA, value: "256", note: "fixed; security scales via rank"}
  - {label: Attack-cost floor (ML-KEM-512), value: "> 2^1000", note: "quantum ops, per CIRG"}
---

## 01. The short answer

The result is a real theoretical advance against structured lattices and a non-event for today's deployed security. Both statements are true at once, and the evidence for each is primary.

:::kv
- {term: What was released, def: "Four theoretical lattice papers and a Lean 4 formalization, hosted in Anthropic's formal-math repository; found by an internal research Claude model [^2]"}
- {term: Headline claim, def: "A quantum algorithm for module lattices over power-of-two cyclotomic rings, running in time n^(poly(k) log n) for rank k [^3]"}
- {term: Practical impact today, def: "None claimed. Anthropic says the results do not have practical, real-world consequences for today's security systems [^5]"}
- {term: Independent view, def: "CIRG calls the attack scale galactic and urges continuing the migration to post-quantum cryptography [^3]"}
- {term: Not about, def: "RSA or elliptic-curve signatures; the work concerns lattice problems [^6,16]"}
:::

The thesis of this article: the news is not "ML-KEM is broken" but that a model-found, machine-checked result has moved the *asymptotic* security picture for structured lattices, and the remaining margin is a question about how much future improvement is plausible.

## 02. What the four papers claim

Anthropic's folder lists the papers and the number of formally stated results in each.[^2]

| Paper | Main statements | Further statements |
|---|---|---|
| *1. Galactic quasi-polynomial quantum algorithms for integral and module lattices* | 81 | 104 |
| *2. Approximate search SVP reduces to SIS and SIVP* (and quantumly to LWE and GapSVP) | 24 | 35 |
| *3. A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates* | 19 | 35 |
| *4. Public-key encryption from GapSVP within Õ(n), classically* | 8 | 16 |

For polylogarithmic rank, paper 1 approximates the shortest-vector, shortest-independent-vectors and closest-vector problems within a factor linear in the dimension, solves random search Module-LWE instances with short secret and error, and recovers keys in certain NTRU lattices.[^5] The lead paper runs 283 pages.[^15,17] Papers 2–4 point the other way: Anthropic says they raise its overall confidence in unstructured lattices, while the lead result lowers its long-term confidence in structured ones.[^5,15]

:::stats
- {label: Main theorem statements formalized, value: "132"}
- {label: Intermediate statements, value: "190"}
- {label: Standard-machine theorems, value: "63", note: "quantum word RAM, ~1,000 lines"}
- {label: Lean build time, value: "~1 h", note: "12 cores, 12 GB RAM"}
:::

The formal repository states 132 main statements and 190 intermediate theorems, remarks and detailed forms, plus 63 theorems about the machine model.[^2] A full build takes a little over an hour on 12 cores and 12 GB.[^2] **Counterpoint:** the repository itself says whether the formal statements say what the papers say is left to the reader.[^2] Why it matters: this is a new kind of disclosure, where verification of the proofs is cheap but verification of the *statements* is not.

## 03. Why "galactic" is the right word

Cryptographers use "galactic" for algorithms whose asymptotic advantage appears only at inputs no physical machine could process. CIRG applies it here.[^3]

### The scaling mismatch

ML-KEM and ML-DSA hold the ring degree fixed at n = 256 and raise security by increasing the module rank k.[^3,15] The new speedup applies as the degree n of each structured component grows, not as k grows.[^3] The formal key-recovery theorem applies only from degree 2^29 (more than half a billion) and 2^30 for message recovery and ML-DSA.[^5] For ML-KEM-512, some of the lattices the algorithm must sample have rank above 2^10400.[^5]

:::compare
- {role: LOWEST, name: "Deployed ring degree n", value: "256"}
- {role: HIGHEST, name: "Formal key-recovery regime, degree", value: "2^29 (about 536 million)"}
- {role: SUBJECT, name: "Gap the attack must cross", value: "~2^21 in degree alone"}
:::

CIRG also reports that even about 2^1000 quantum operations falls far below the attack's cost for the smallest parameter sets, ML-KEM-512 and ML-DSA-44, under assumptions favourable to the attacker.[^3] Anthropic itself says that for real-world key sizes the method is dramatically slower than existing methods.[^15]

### What the asymptotics still mean

CIRG's careful point is that the significance is asymptotic: if the standards were scaled up in a certain way, quantum security would grow much more slowly than believed.[^3] That is a statement about how much security headroom a *parameter increase* buys, and so about the design strategy of raising rank. It is not evidence against the shipped parameters.

**Counterpoint:** CIRG expects the attack to be improved soon, and names the open question as whether improvements will lower the cost of breaking the standards or other practical structured-lattice systems.[^3] A galactic constant can shrink; the history of cryptanalysis contains many cases where it did.

## 04. A timeline of the rumour and the release

:::timeline
- {date: "2026-07-28", headline: "Claude Mythos Preview attacks HAWK and reduced-round AES", body: "Anthropic's Frontier Red Team reports algorithm-level cryptanalysis, not implementation bugs [^4]"}
- {date: "2026-11-16", headline: "Results shared with several CIRG members", body: "Results later published in the formal-math lattices repository [^2,3]"}
- {date: "2026-11-29", headline: "Rumours begin", body: "A hash posted by Charles Hoskinson on the evening of 29 Nov (US Eastern) matches the paper's title under SHA-256 [^6]"}
- {date: "2026-11-30", headline: "Kobeissi, press reports, release", body: "Kobeissi writes the result is very significant and does not concern RSA; Guardian and Reuters report an imminent announcement [^6]"}
- {date: "2026-11-30", headline: "Anthropic posts; CIRG assessment published", body: "Tweet created 23:01 UTC [^1]; CIRG statement dated the same day [^3]"}
:::

Nadim Kobeissi, an applied cryptographer, posted that the result was very significant, seemed to have been entirely discovered by prompting Claude, and did not concern RSA, which he called a silly rumour to begin with.[^6] He verified identity of the paper by posting a SHA3 hash of its title, which the reporting site recomputed and matched.[^6] Some pre-release press expected a break of ML-KEM; Anthropic's wording turned out narrower.[^5]

Why this matters: the rumour cycle itself is a risk surface. A hash-committed title let outsiders confirm a paper's identity without content, and at least one exchange, Coinbase, felt the need to reassure clients that assets were safe, over an RSA story the papers did not support.[^16]

## 05. The scale of the quantum computer is a separate question

Everything above presumes a large fault-tolerant quantum computer, and none exists.[^6] The more relevant yardstick for urgency is not this attack but how few resources break the *classical* public-key systems still in use.

:::slope(left-label=2019, right-label=2025, unit="M qubits")
| Item | 2019 | 2025 |
|------|------|------|
| RSA-2048 factoring, physical qubits (2025 is an upper bound) | 20 | 1 |
:::

Craig Gidney's 2025 paper showed a 2048-bit RSA integer could be factored in under a week with fewer than one million noisy qubits, versus the 2019 estimate of 20 million.[^10] Google's own blog frames the key change as computing an approximate modular exponentiation rather than an exact one.[^19]

CIRG draws the operational conclusion: delay would extend reliance on existing systems that are breakable with far fewer quantum resources than the lattice attack needs.[^3] This is the strongest argument that the Anthropic result *reinforces* migration rather than pausing it.

**Counterpoint:** a lattice weakness, unlike the RSA story, strikes at the replacement itself. A post-quantum standard that is only conditionally secure shrinks the value of migrating.

## 06. Lattices, Regev, and why structure is the soft spot

LWE's appeal is a worst-case-to-average-case argument: Regev showed that solving LWE efficiently would give an efficient quantum algorithm for worst-case lattice problems such as GapSVP and SIVP; the paper first appeared in 2005 and was published in the Journal of the ACM in 2009.[^9] Unstructured lattices inherit that argument most cleanly. Structured variants (Ring- and Module-LWE) trade it for speed and smaller keys. FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA) were published on 13 August 2024 and are based on module lattices.[^7,8,20]

CIRG distinguishes the two: module lattices underpin several NIST standards, while unstructured lattices support less efficient schemes that may have fewer attack avenues.[^3] Anthropic's other three papers extend Ajtai and Regev worst-case reductions, prove a converse of the dual attack, and obtain public-key encryption from a weaker classical hardness assumption, which CIRG reads as meaningful evidence for unstructured-lattice security.[^3,5]

| Question | CIRG-reported outcome |
|---|---|
| Quantum improvement, structured (module) lattices | Yes: quasi-polynomial algorithm, asymptotic only |
| Classical improvement, mainstream lattice systems | None reported |
| Quantum improvement, unstructured lattices | None reported |

The table records only what CIRG reported.[^3]

## 07. Not the first scare, and a different kind of one

In April 2024 Yilei Chen posted a claimed polynomial-time quantum algorithm for LWE-type lattice problems (IACR ePrint 2024/555).[^18,14] Scott Aaronson wrote a contemporaneous post on the claim.[^12] A bug in step 9 of the algorithm, found by Hongxun Wu and independently Thomas Vidick, sank the claim; Chen said he could not fix it.[^13,14]

Three differences make 2026 unlike 2024. First, the claim is explicitly galactic, so it is not a polynomial-time break. Second, the proofs are accompanied by a Lean 4 formalization whose axiom set is `propext`, `Classical.choice` and `Quot.sound`, with `sorry` only in the Challenge files.[^2] Third, outside experts saw the results before release and reached a convergent view.[^3] An independent reader who cloned the repository found over 4,000 files and nearly 900,000 lines, saw no added axioms, and did not run the full build.[^5]

**Counterpoint:** a formal proof does not remove the need for human review. CIRG's assessment is initial, and independent verification beyond it was not yet confirmed at the time of reporting.[^16]

## 08. This is the second Anthropic cryptanalysis disclosure, not the first

On 28 July 2026 Anthropic published algorithm-level results found by Claude Mythos Preview.[^4]

:::slope(left-label=Prior, right-label=With-Claude, unit="bits (log2 cost)")
| Item | Prior | With-Claude |
|------|-------|-------------|
| HAWK-256 expected attack cost | 64 | 38 |
:::

For HAWK-256, a candidate in NIST's additional-signatures call, the expected attack cost fell from 2^64 to 2^38, halving the effective keysize; the work took about 60 hours.[^4] A reduced-round AES-128 attack (7 of 10 rounds) came with a 200–800× speedup over prior work, and Anthropic put each result at roughly $100,000 of API usage.[^4] Neither affected production systems.[^4]

The pattern matters more than any one result. In July the human operator of the HAWK work was a theoretical computer scientist but not a lattice expert, and mostly did project management.[^4] Anthropic said verification is the bottleneck and that human researchers may be overwhelmed.[^4] The November release is consistent with that: the Lean formalization is the scaling answer to a verification bottleneck.

## 09. What to do, per CIRG

CIRG's recommendations are specific and directly actionable.[^3]

:::bars
- {label: "Continue the PQ migration", value: "Do now", pct: 100}
- {label: "Pick highest feasible security level", value: "Do now", pct: 90}
- {label: "Deploy hybrids with different math foundations", value: "Do now", pct: 80}
- {label: "Build cryptographic agility", value: "Design", pct: 70}
- {label: "Standardize diverse PK systems (NIST)", value: "Policy", pct: 50}
:::

The bar lengths are an editorial ordering of urgency, not a measured quantity. Press summaries add that ML-KEM-768 or ML-KEM-1024 is preferable to ML-KEM-512.[^15] On deployment: web key agreement is largely hybrid X25519 plus ML-KEM, so both would have to fail, and one report, citing Cloudflare, says 72% of human HTTPS requests over a year used post-quantum key agreement.[^5,21] Browser certificates still use RSA or elliptic-curve signatures, so ML-DSA does not yet protect most sites.[^5]

NIST already has a diversification hedge: in March 2025 it selected HQC, a code-based KEM, as a backup to ML-KEM, with a final standard planned for 2027.[^11] Whether a lattice result accelerates that schedule is unresolved: it was unclear at the time of reporting whether NIST or other standards bodies would respond formally.[^16]

## 10. What could break this thesis

:::callout(kind=warn, label="Where the analysis is weakest")
CIRG is a new body of 21 members formed shortly before publication, and Anthropic shared the results with only several of its members;[^15,3] its independence is plausible but not established by structure alone. The 2^1000 figure is CIRG's own estimate, and no independent replication was reported.[^3]
:::

- **The improvement risk.** CIRG expects the attack to improve.[^3] If a later paper brings the effective degree threshold down by many orders of magnitude, the margin argument weakens. We cannot bound this from the papers.
- **Rank-scaling is not a proof.** The standards fix n at 256 and raise k;[^3] the formal theorem is for polylogarithmic rank.[^5] Whether improvements will lower the cost against the real parameters is exactly what CIRG says is open.[^3]
- **Pre-release overstatement was real.** Pre-release press expected a break of ML-KEM, and Anthropic's wording turned out narrower.[^5] Rumours of an RSA break were not supported by the papers.[^16]
- **Secondary-source dependency.** Several details here (Cloudflare's 72% figure, the repository audit by an outside reader) come from a single secondary report and should be treated as single-source.[^5]
- **What would falsify our reading.** A classical improvement against ML-KEM at real parameters, or a quantum improvement against unstructured lattices, would be a different story. Neither was reported.[^3]

## 11. Implications

For protocol designers, the lesson is about *agility*, not alarm: keep hybrids, keep the ability to swap. For standards bodies, the result strengthens the case for a portfolio that does not rest on one mathematical family. For the AI-security community, the interesting fact is the workflow: model-found theory, formalized by models, checked by a proof kernel and by outside experts before release.[^2,3] Anthropic argues it needs input from academia, government and industry on how to respond if a model finds a vulnerability with immediate real-world impact.[^4]

:::references
- {id: 1, title: "Anthropic (@AnthropicAI) tweet 2127538548119339339, 30 Nov 2026 (via X syndication endpoint)", url: "https://x.com/AnthropicAI/status/2127538548119339339", source: "X", date: "2026-11-30"}
- {id: 2, title: "anthropics/formal-math: lattices (README, four papers, Lean 4 formalization)", url: "https://github.com/anthropics/formal-math/tree/main/lattices", source: GitHub, date: "2026-11-30"}
- {id: 3, title: "CIRG: Initial Assessment of Anthropic's Findings on Lattice Cryptography", url: "https://cirg.org/statements/1/", source: CIRG, date: "2026-11-30"}
- {id: 4, title: "Discovering cryptographic weaknesses with Claude", url: "https://www.anthropic.com/research/discovering-cryptographic-weaknesses", source: Anthropic, date: "2026-07-28"}
- {id: 5, title: "Anthropic publishes four papers on lattice cryptography", url: "https://news.sulat.com/2026/12/01/anthropic-lattice-cryptography/", source: Sulat, date: "2026-12-01"}
- {id: 6, title: "Cryptographer says Anthropic's Claude may have found a major post-quantum result", url: "https://maccus.fr/en/anthropic-post-quantum-encryption/", source: MACCUS, date: "2026-12-01"}
- {id: 7, title: "FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard", url: "https://csrc.nist.gov/pubs/fips/203/final", source: NIST, date: "2024-08-13"}
- {id: 8, title: "FIPS 204: Module-Lattice-Based Digital Signature Standard", url: "https://csrc.nist.gov/pubs/fips/204/final", source: NIST, date: "2024-08-13"}
- {id: 9, title: "Regev: On Lattices, Learning with Errors, Random Linear Codes, and Cryptography", url: "https://arxiv.org/abs/2401.03703", source: arXiv, date: "2024-01-08"}
- {id: 10, title: "Gidney: How to factor 2048 bit RSA integers with less than a million noisy qubits", url: "https://arxiv.org/abs/2505.15917", source: arXiv, date: "2025-05-21"}
- {id: 11, title: "NIST selects HQC as fifth algorithm for post-quantum encryption", url: "https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption", source: NIST, date: "2025-03-11"}
- {id: 12, title: "Aaronson: That IACR preprint", url: "https://scottaaronson.blog/?p=7946", source: Shtetl-Optimized, date: "2024-04-10"}
- {id: 13, title: "Green: A quick post on Chen's algorithm", url: "https://blog.cryptographyengineering.com/2024/04/", source: "A Few Thoughts on Cryptographic Engineering", date: "2024-04"}
- {id: 14, title: "Update: Scientists Spot Mistake in Proposed PQC-Cracking Algorithm", url: "https://thequantuminsider.com/2024/04/20/update-scientists-spot-mistake-in-proposed-pqc-cracking-algorithm/", source: "The Quantum Insider", date: "2024-04-20"}
- {id: 15, title: "Anthropic discovers quantum algorithm against ML-KEM and ML-DSA lattice cryptography, but post-quantum encryption remains safe", url: "https://officechai.com/ai/anthropic-discovers-quantum-algorithm-against-ml-kem-and-ml-dsa-lattice-cryptography-but-post-quantum-encryption-remains-safe/", source: OfficeChai, date: "2026-12-01"}
- {id: 16, title: "Anthropic releases lattice cryptography papers, says quantum attack has no practical impact today", url: "https://cryptobriefing.com/anthropic-lattice-cryptography-quantum/", source: "Crypto Briefing", date: "2026-11-30"}
- {id: 17, title: "Anthropic's quantum lattice attack lands, but at galactic scale", url: "https://aiweekly.co/alerts/anthropics-quantum-lattice-attack-lands-but-at-galactic-scale", source: "AI Weekly", date: "2026-12-01"}
- {id: 18, title: "Chen: Quantum Algorithms for Lattice Problems (IACR ePrint 2024/555)", url: "https://eprint.iacr.org/2024/555.pdf", source: IACR ePrint, date: "2024-04-10"}
- {id: 19, title: "Google Security Blog: tracking the cost of quantum factoring", url: "https://blog.google/security/tracking-cost-of-quantum-factori/", source: Google}
- {id: 20, title: "NIST Post-Quantum Cryptography Standardization", url: "https://en.wikipedia.org/wiki/NIST_Post-Quantum_Cryptography_Standardization", source: Wikipedia}
- {id: 21, title: "Cloudflare Radar: post-quantum encrypted share of HTTPS request traffic", url: "https://radar.cloudflare.com/post-quantum", source: "Cloudflare Radar"}
:::
