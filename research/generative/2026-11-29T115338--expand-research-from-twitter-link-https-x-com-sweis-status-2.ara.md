---
eyebrow: RESEARCH · CRYPTOGRAPHY · AI
title: "A Review Group Before the Incident: What the Cryptography Incident Review Group Is, and What Is Actually Known"
deck: Twenty-one cryptographers stood up an incident-review body on 29 November 2026, with an empty statement page and a week of rumors about AI-lab "bombshells." The verified record is narrower than the mood.
lede: |
  On 29 November 2026 Steve Weis, a cryptography engineer at Anthropic, posted two lines and a link: "Cryptography Incident Review Group" and cirg.org [^1]. The site lists 21 named cryptographers, describes an advisory remit, and links one statement that "has not been published yet" [^2,3]. It arrived four days after Scott Aaronson said he was "virtually certain" AI labs hold cryptanalytic "bombshells" [^4]. This article separates what is documented from what is rumor, sizes the verified results against deployed cryptography, and asks what a body like this can and cannot do.
stats:
  - {label: "CIRG members listed", value: "21", note: "serve in a personal capacity"}
  - {label: "CIRG statements published", value: "0", note: "statement 1 is a placeholder"}
  - {label: "Verified practical breaks of deployed schemes", value: "0", note: "as of 2026-11-29, in sources reviewed"}
  - {label: "Browser TLS using hybrid ML-KEM", value: "~70%", note: "Cloudflare, 2026-09-29"}
  - {label: "NIST RSA/ECC disallow date", value: "2035", note: "IR 8547 final, 2026-10-27"}
---

## 01. The direct answer

:::kv
- {term: "What is CIRG?", def: "A group of 21 named cryptographers \"aiming to review and help navigate cryptanalytic advances\", advising on disclosing a break, communicating with affected parties, and planning cryptographic resilience. Members serve \"in a personal capacity\"; the page names no founder, funder, charter, date or incident."}
- {term: "Has it said anything?", def: "No. Its only statement page reads \"This statement has not been published yet.\" Any link to a specific break is inference."}
- {term: "Is there a verified break?", def: "Not of anything deployed. The verified AI-cryptanalysis results are a HAWK key-recovery improvement (a non-standardized candidate) and a faster attack on 7-of-10-round AES-128. The AI-written Google factoring papers claim a proven running time far worse than the number field sieve in practice."}
- {term: "What is rumor?", def: "A polynomial-time factoring algorithm, an ECDSA break, and \"too dangerous to publish\" results. Aaronson names none of these in his post, and no lab has confirmed any."}
- {term: "Why does the group matter anyway?", def: "Because the hard part of a cryptanalytic break is not patching, it is judging a claim quickly and migrating over years. That is a process gap a group like this can fill, and a gap it cannot close alone."}
:::

The tweet itself carries no claim beyond the name and the link; the account's profile describes its author as an Anthropic cryptography engineer [^1]. The short version of this article: CIRG is evidence that a set of well-placed cryptographers thinks incident handling deserves standing infrastructure, not evidence that an incident has occurred.

:::note
Method note. The authenticated X client was unavailable in this run, so the tweet text and metadata were read from a public mirror of the post [^1]; cirg.org was read directly [^2,3]. The tweet is treated as evidence only of what its author posted. This article was produced by an Anthropic model, and the tweet's author and one of the rumored labs are Anthropic; weigh the Anthropic-sourced items accordingly (Section 08).
:::

## 02. What CIRG is, and what it is not

**Thesis: the page is a roster and a statement of intent, and the roster is the news.**

The 21 names span lattice cryptography (Peikert, Micciancio, Nguyen, Lyubashevsky, Aggarwal, Stephens-Davidowitz), factoring and Coppersmith-style methods (May, Heninger), proof systems (Chiesa, Thaler, Kalai, Tromer, Rouach), obfuscation and homomorphic encryption (Jain, Lin, Vaikuntanathan), complexity theory (Williams) and applied work (Boneh, Green) [^2]. The page says affiliations "are listed for identification only" [^2]. Secondary coverage the same day adds nothing beyond the page: one outlet notes the page "names no current incident," another reports the group "advises" rather than binds [^44,45]. A social-media aggregator links the screenshot of the empty statement page to speculation about a major break, while another outlet explicitly says the rumor link is unverified [^46,47].

Three things the page does not say matter for how to read it. It gives no formation date, so "launched today" is the tweet's date, not CIRG's [^2,44]. It names no process, so how a claimed break would be triaged, who sees it first, or what a "statement" certifies is unspecified [^44]. And it does not claim authority: advice to a vendor or standards body is only as binding as the reputations behind it [^2].

:::stats
- {label: "Members", value: "21"}
- {label: "Published statements", value: "0"}
- {label: "Named incidents", value: "0"}
- {label: "Stated functions", value: "3", note: "disclosure, communication, resilience"}
:::

**Counterpoint.** An empty statement page can be launch staging. Both readings, "preparing for something" and "building infrastructure before it is needed," fit the page equally; the page alone cannot distinguish them [^3,44].

**Why it matters:** a group chosen from the people who would be asked anyway formalizes a role that has so far been improvised on mailing lists and social media (compare Section 05).

## 03. The week of rumor, reconstructed

**Thesis: the public record is a chain of hedged statements, and each link is weaker than the headline built on it.**

:::timeline
- {date: "2026-11-23", headline: "VP ≠ VNP claims", body: "Anthropic and OpenAI each post a claimed proof, with Lean formalizations; Fortnow describes the Anthropic result as Lean-verified [^8]."}
- {date: "2026-11-24", headline: "Fortnow's assessment", body: "Calls the Anthropic result \"the most important computational complexity result of the year, for now\" and says P vs NP remains \"far out of reach for man or machine\" [^8]."}
- {date: "2026-11-25", headline: "Aaronson: bombshells", body: "Says he is \"virtually certain\" labs hold results in cryptanalysis but is \"much, much less confident\" about their nature [^4]. Same day, Google's Cogentic system posts six AI-written math papers [^10]."}
- {date: "2026-11-27", headline: "Aaronson, Every call", body: "Describes a coming theoretical cryptanalysis result that \"will not lead to imminent danger\" for deployed systems [^5]."}
- {date: "2026-11-28", headline: "Coinbase and Cook", body: "Coinbase says no practical break of any major blockchain signature scheme has been shown [^6]; Cook argues the absence of cryptography in AI math results is weak evidence [^7]."}
- {date: "2026-11-29", headline: "CIRG appears", body: "cirg.org and the tweet; statement 1 unpublished [^2,3]."}
:::

The anchor is Aaronson's post of 25 November. He writes that he is "virtually certain, from multiple reliable sources, that the AI labs are now sitting on one or more bombshells in that area," and almost in the same breath that he feels "much, much less confident about the specific nature of those bombshells" and does "not wish to be responsible for spreading unverified rumors" [^4]. The post names no cryptosystem as the rumored target; its only specific mention is a brush-off to readers asking whether ECDSA is broken [^4]. Two days later he described a forthcoming "major breakthrough in theoretical cryptanalysis" that "will not lead to imminent danger" [^5]. That is not nothing: a careful theorist reporting multiple sources that something exists is a real signal. But it is a signal about existence, not about severity, and his own follow-up pushes severity down.

Coinbase's 28 November statement, as relayed by a secondary outlet that quotes it, says researchers using AI "have recently published a mild improvement to factoring that affects RSA (which is not used in blockchains)," that rumors of polynomial-time factoring remain unconfirmed because public clarifications "have fallen well short of confirming such a result," and that "no one has publicly demonstrated a practical break of any major blockchain's signature scheme" [^6]. The Coinbase primary page returned an access error in this run, so those quotations rest on the secondary relay [^6].

Cook adds the useful epistemics. The missing cryptography results, he writes, are weak support for a hidden break because "supporting evidence is not proof," and "a cryptographic attack requires a new idea, not confirmation that an old idea is correct" [^7]. Proving a widely believed conjecture does not weaken any cipher [^7].

:::callout(kind=warn, label="Source caveat")
Several widely shared items in this story come from aggregators and single secondary relays: the Coinbase wording (relayed by Sulat), and the CIRG press coverage (LavX, Glonce, Global Eye 24, AGI Hunt) [^6,44,45,46,47]. None adds first-party evidence. Where this article uses them it says so.
:::

**Why this matters:** the rumor's current form is "something exists," a claim that no one can falsify until something is published. That is exactly the situation where a standing review body is most and least useful.

## 04. What AI has verifiably done to cryptography

**Thesis: real, checked, and narrow, with verification, not discovery, as the bottleneck.**

Anthropic's 28 July 2026 write-up reports two results from an unreleased model: a stronger key-recovery attack on the HAWK signature candidate and a faster attack on 7-round AES-128 [^12]. The HAWK-256 estimated attack cost falls from roughly 2^64 to 2^38; the AES result is a 200 to 800 times speedup on an attack that already assumed about 2^105 chosen plaintexts; the company puts each result at about $100,000 of API spend and says verifying the AES result took researchers nearly a month [^12]. The HAWK authors were told in June, ahead of the public posting [^12]. On the NIST post-quantum mailing list a participant reported the attack "checks out independently," and the posted code recovered a HAWK-256 key in "a few hours on a single server" [^14]. A separate, weaker route to HAWK from a different model was posted in the same thread [^14].

Matthew Green, a CIRG member, wrote that the HAWK attack "roughly halves the number of bits of security" while remaining exponential, that the AES result is "a small increment in our knowledge, not a practical new attack," and that verification is the bottleneck [^13]. A benchmark released alongside the results reports that five frontier models solve most known-broken schemes in its first tier and a handful at full strength in its second [^51].

Elsewhere, AI-found mathematics is accumulating but is not cryptanalysis. A model-produced raise of the proven share of zeta zeros on the critical line, from 41.6% to 67.2%, was reviewed by outside mathematicians and explicitly does not lead to proving the Riemann hypothesis [^49]. Systems have solved Erdős problems, with a leading mathematician quoted as ready to recommend one result to a top journal [^48]. On 25 November Google's Cogentic system posted six AI-written papers, two on factoring; their abstracts claim a proven expected running time of L_N[1/3, 105] for unconditional factoring, against the 1992 rigorous bound L_N[1/2, 1] [^10,11]. The Cogentic preprint itself describes a multi-agent harness with an adversarial-checking ledger [^9]. The papers are not peer reviewed and each says its Lean formalization is forthcoming [^11].

:::bar-chart(title="Quoted work factor, RSA-2048-sized number (log2 operations)", orientation=horizontal, value-suffix=" bits")
categories: Number field sieve (c = 1.92), Cogentic proven bound (c = 105)
log2 operations: 117, 6400
:::
:::note
Figures are those reported in coverage of the Google papers [^11]; a direct evaluation of L_N[1/3, c] at 2,048 bits (ln N ≈ 1,420, ln ln N ≈ 7.26) reproduces them to within rounding. This is a theory result about asymptotics, not an attack.
:::

**Counterpoint.** That the checked results are narrow is exactly what the "bombshell" claim says it does not cover. A narrow public record is compatible with a broader private one, but that is an absence-of-evidence argument, which Cook warns against [^7]. The CSA's October assessment cautions that AI may produce candidate attacks faster than the small community of cryptanalysts can audit them [^50].

**Why this matters:** the demonstrated capability is "cheap exploration of cryptanalytic search space plus expensive human verification." A review group is a verification-capacity institution.

## 05. What past breaks teach about speed and slowness

**Thesis: claims are adjudicated in days; migrations take years; the group's job sits at the seam.**

:::timeline
- {date: "2004-08", headline: "MD5 collisions (Wang et al.)", body: "Deprecation messaging lags: CERT calls MD5 unsuitable for further use in late 2008, RFC 6151 follows in 2011 [^25]."}
- {date: "2012-05", headline: "Flame forges a Microsoft certificate", body: "A new MD5 chosen-prefix variant is exploited in the wild; Microsoft issues an advisory within days of the announcement [^26]."}
- {date: "2017-02", headline: "SHAttered", body: "First practical SHA-1 collision, about 9 quintillion computations [^23]."}
- {date: "2020", headline: "SHA-1 chosen-prefix (Shambles)", body: "GnuPG informed in October 2019, fixed in 2.2.18 in November 2019; the authors note SHA-1 had been broken for 15 years [^24]."}
- {date: "2022-02 / 2022-07", headline: "Rainbow and SIKE broken", body: "Beullens breaks Rainbow's level-I parameters in about 53 hours on a laptop; Castryck and Decru break SIKEp434 in about ten minutes on one core, both published openly on ePrint [^21,20]."}
- {date: "2024-04", headline: "Chen's quantum LWE claim", body: "A claimed polynomial-time quantum algorithm is posted 10 April; a bug in Step 9 is reported and the claim withdrawn by 19 April [^22]."}
:::

Three patterns follow. First, the open-ePrint model works for adjudication: the 2024 lattice claim was posted on 10 April, its Step 9 bug was found independently by two researchers, and the note withdrawing the polynomial-time claim followed within about eight days [^22]. Second, the cost lands on migration, not detection: the interval from Wang's 2004 MD5 collisions to CERT's 2008 "unsuitable for further use" note is about 4.4 years, and Flame exploited the residual in 2012 [^25,26]. Third, "no patch to embargo" makes software-style disclosure a poor template. The SIKE and Rainbow breaks went straight to ePrint with no embargo, and the remedy for a broken primitive is replacing it [^20,21].

:::rank-list
- {label: "Dual_EC: backdoor flagged (2007) to NIST advisory (2013)", value: "~6 yrs", pct: 100}
- {label: "SHAttered (2017) to NIST SHA-1 retirement (2022)", value: "~5.8 yrs", pct: 97, highlight: true}
- {label: "MD5 collisions (2004) to CERT note (2008)", value: "~4.4 yrs", pct: 73}
- {label: "Chen quantum-LWE claim to withdrawal (2024)", value: "~8 days", pct: 1}
:::
:::note
Intervals are arithmetic on dates in the cited sources [^23,25,27,22]; they mix a backdoor, collision attacks and a retracted claim, so compare the shape, not the units. The SHAttered-to-retirement interval relies on a secondary summary of NIST's retirement date [^23].
:::

**Disclosure norms point both ways.** Project Zero's policy gives vendors a fixed number of days to patch, currently 90, with a 7-day deadline for exploited bugs [^30], and in July 2025 began publicly announcing a report's existence a week after filing, without details [^31]. Spectre's roughly seven-month multi-company embargo leaked early, and excluded vendors complained [^33]; Heartbleed's embargo collapsed because others had independently published [^32]. Those lessons transfer partly: independent rediscovery makes long embargoes brittle, and announcing "a report exists" is a precedent for CIRG-style statements. But a patch deadline presumes a patch. For a primitive, the CERT/CC coordination model supplies roles (finder, vendor, coordinator) without a clock suited to algorithm replacement [^52].

The closest precedent for coordinated disclosure of a spec-level flaw is Trail of Bits' 2022 "Frozen Heart": notice to affected parties on 18 March, publication on 13 April, seven repositories, two maintainers unreachable [^28]. In January 2025, Khovratovich, Rothblum and Soukhanov showed an explicit circuit for which a false statement gets an accepting proof against a GKR-based succinct argument [^29]. These are proof-system incidents, the area of several CIRG members [^2].

**Counterpoint.** The historical record shows speed of adjudication was never the binding constraint; years of lag in deprecating MD5 and SHA-1 were [^25,23,24]. A review group improves the first number and has limited reach on the second.

**Why this matters:** the group's most plausible contribution is cutting the days between a credible claim and a calibrated public statement, so vendors do not act on a retracted claim or sit on a real one.

## 06. Sizing the threats: classical, quantum, and AI-assisted engineering

**Thesis: the numbers that govern urgency are old, public and mostly quantum; AI's effect so far is on engineering and search, not on asymptotics.**

For RSA-2048, Gidney and Ekerå's 2019 estimate was 20 million noisy qubits and about eight hours [^17]. Gidney's May 2025 paper puts it under one million noisy qubits and under a week, under stated assumptions (nearest-neighbor grid, 0.1% gate error, 1 µs surface-code cycle) [^16]. For elliptic curves, a March 2026 Google Quantum AI ePrint, co-authored by Dan Boneh among others, reports Shor's algorithm on secp256k1 needing at most about 1,200 logical qubits and 90 million Toffoli gates or 1,450 logical qubits and 70 million, under 500,000 physical qubits on superconducting hardware, with circuits withheld and only a zero-knowledge proof of their existence released [^18]. Hardware lags by orders of magnitude: Google's Willow memory experiment showed a below-threshold surface code with logical error suppression factor 2.14, using 101 qubits for a distance-7 code, a memory demonstration with no logical-gate computation [^19].

:::bar-chart(title="Physical qubits assumed for a cryptographically relevant quantum attack", orientation=horizontal, value-suffix="k")
categories: RSA-2048 Gidney-Ekera 2019, RSA-2048 Gidney 2025 (upper bound), ECDLP-256 Google 2026 (upper bound)
Physical qubits (thousands): 20000, 1000, 500
:::
:::note
Values from the cited papers [^17,16,18]; assumptions differ across the three (error rates, connectivity, runtime), so this shows the direction of travel, not a like-for-like benchmark. Roughly 1,000,000 divided by the 101 qubits of Willow's distance-7 experiment gives about four orders of magnitude between the 2025 estimate and today's demonstration [^16,19].
:::

Classical records tell the same story from the other side. On 3 September 2026, RSA-260 (862 bits) was factored using GPU-accelerated CADO-NFS, about 4,900 GPU-days and roughly $400,000, with AI coding agents doing the engineering and "essentially no algorithmic advancements," per the project's author [^15]. The same post estimates RSA-2048 as "roughly a billion times harder" than RSA-1024 [^15]. That is the profile of AI as an engineering multiplier on known mathematics: a record from a few weeks of agent-assisted work, not a new algorithm [^15]. The engineering was not trivial, since the agents wrote a GPU siever and GPU versions of polynomial selection, block Wiedemann linear algebra and the square-root step, and the author reports it replaced what "would likely have been a multi-month effort by a team of highly specialized domain experts" [^15]. Engineering gains of that kind lower the cost of a given algorithm without changing its asymptotics.

**Which schemes carry which assumption?** Factoring underpins RSA; discrete logs on elliptic curves underpin ECDSA and Schnorr; module-lattice problems underpin ML-KEM (FIPS 203) [^35], and NIST's other lead standards are likewise lattice-based apart from the hash-based SLH-DSA [^34]. A factoring improvement does not transfer to elliptic-curve discrete log, which is Coinbase's point [^6]; Shor's algorithm breaks both on a large enough quantum machine, which is the reason both are on NIST's deprecation path [^16,18,38].

**Counterpoint.** RSA-2048 estimates fell about twentyfold between 2019 and 2025 (20 million to under one million qubits) [^17,16], and Google says its 2026 ECC-256 figure is itself roughly 20 times lower than earlier estimates [^18]. Estimates are not hardware, but each revision shortens planning margins.

**Why this matters:** none of the verified numbers supports emergency action on deployed systems today; they do support the schedule NIST has already set [^38].

## 07. Migration: where deployed cryptography actually stands

**Thesis: the post-quantum rollout is far enough along for key exchange and thin for signatures, so a lattice scare lands on a half-built bridge.**

NIST finalized FIPS 203 (ML-KEM), 204 and 205 in August 2024 and, as of its project page's 27 October 2026 update, says they "can and should be put into use now" [^34,35]. HQC was selected in March 2025 as a code-based backup to ML-KEM, intended as a different mathematical approach [^36]. NIST IR 8547 was published in final form on 27 October 2026; it retains 2030 as the deprecation and 2035 as the disallowance date for quantum-vulnerable algorithms, and one secondary report says the final text extends post-2030 deprecation to every approved strength, including P-256 and RSA-3072 [^37,38]. That detail comes from a single secondary source and should be checked against NIST's PDF [^37].

On the wire, Cloudflare reported on 29 September 2026 that about 70% of browser-generated traffic to its network uses hybrid ML-KEM key agreement, with a stated target of full post-quantum security by 2029 [^39]. That figure is Cloudflare's own traffic and skews toward browsers [^39].

:::donut(center-label="BTC")
- {label: "Exposed key, structural (P2PK, P2MS, P2TR)", value: 1.92}
- {label: "Exposed key, operational (address reuse, custody)", value: 4.12}
- {label: "No public key exposed at rest", value: 13.99}
:::
:::note
Millions of BTC, Glassnode analysis published 2026-05-20, which states no explicit snapshot date; roughly 30.2% of issued supply shows an exposed public key [^40]. Estimates vary by definition: Chaincode put potentially vulnerable supply at 20 to 50% [^43].
:::

Blockchains show the signature-migration gap most starkly. Bitcoin's post-quantum proposal BIP-360 (Pay-to-Merkle-Root) is a Draft with no activation timeline, reuses BIP-340 Schnorr signatures, and addresses long-exposure attacks only; post-quantum signatures are a possible future addition [^41]. The Ethereum Foundation's roadmap targets hash-based validator signatures and execution-layer precompiles, with L1 upgrades possible by about 2029, and says it "may change" [^42].

**Counterpoint.** If a scare targeted lattice assumptions, the relevant defense is diversity: HQC is code-based, hash-based SLH-DSA exists, and the HAWK episode shows candidates can be withdrawn without upending standards [^36,35,50]. The weakness is operational: crypto-agility is mostly unbuilt for signatures, certificates and hardware roots of trust.

**Why this matters:** the practical question after any credible break is "what can we swap, and how fast," and that is where CIRG's "resilience planning" clause will be tested [^2].

## 08. What could break this reading

**Thesis: the main risk is not that a break is hidden but that the framing is wrong in either direction.**

:::callout(kind=danger, label="Counter-argument 1: the rumor may be true and fast")
Aaronson's sources are "multiple" and "reliable," by his account, and the formation of a 21-person incident group by some of the field's best-known people, with a statement page staged, is costly signaling [^4,2,3]. If a result materially weakens a lattice or elliptic-curve assumption, nothing in the verified record would have predicted it, because, in Aaronson's account, labs now upload papers to GitHub rather than issue press releases [^4]. The 2022 SIKE break took a single core and ten minutes once found, and NIST had named SIKE a round-4 candidate on 5 July 2022, 25 days before the break paper appeared [^20,53].
:::

**Counter-argument 2: the group could manufacture confidence.** A prestigious body that says "no practical threat" can calm markets until an unreviewed result lands; one that says "serious" on partial information can trigger exactly the panic Coinbase is trying to prevent [^6]. The Chen episode shows why caution is warranted: within days a claimed polynomial-time quantum break dissolved on a bug in one step [^22]. A group with no published process is also exposed to charges of gatekeeping; its members serve in a personal capacity and the page names no conflict-of-interest policy [^2].

**Counter-argument 3: conflicts of interest are structural.** The group's most visible launch tweet came from an employee of a lab in the rumor, whose own research reports described the HAWK and AES results and whose disclosure process, as described by the company, gave advance copies to government and industry partners and notice to the HAWK authors in June [^1,12]. That is a reasonable process; it is also unreviewable by outsiders. The same applies to this article, written by a model from the same company.

**Counter-argument 4: absence of cryptography in published AI math is weak evidence in both directions.** Cook's point cuts against inferring a hidden break, but equally against inferring safety [^7].

**What would change the assessment:**

- A CIRG statement naming an algorithm, parameters, a reproducer and a timeline would convert the question from rumor to engineering [^3].
- Peer-reviewed or independently formalized versions of the Google factoring papers would confirm the theory advance but not, on current constants, any practical threat [^11].
- A reproduced attack on a deployed primitive (ML-KEM, ML-DSA, secp256k1, RSA at 2,048 bits) would invalidate the "narrow" reading in Section 04 [^12].

**Red-team status.** The strongest claims here (no verified break of a deployed scheme; Aaronson's statements as quoted; the Cogentic constants) were subjected to an adversarial search for contradicting evidence; the outcome is recorded with this run's review artifacts.

## 09. What to watch, and what it implies for practice

**Thesis: act on schedules you already have; treat the next two weeks as a calibration test of the review process itself.**

For operators, the verified record argues for continuing the NIST timeline rather than reacting to rumor: prioritize hybrid key establishment first (already about 70% of browser-to-Cloudflare traffic), inventory signature dependencies, and build the ability to swap algorithms [^39,38]. For custody and exchange teams, the exposed-key figures say address hygiene is the controllable variable today [^40,43]. For standards bodies, the interesting question is whether CIRG's statements will be coordinated with NIST's PQC project and its public forum [^34], and with the IRTF's Crypto Forum Research Group, whose volunteer review panel reviews proposals rather than incidents [^52].

Three indicators will say whether this was a calm institution-building move or the first move of a real incident:

:::stats
- {label: "Statement 1 content", value: "Naming?", note: "algorithm, parameters, reproducer"}
- {label: "Lean releases", value: "Pending", note: "Cogentic papers say forthcoming"}
- {label: "NIST pqc-forum posts", value: "Watch", note: "where HAWK was reported"}
:::

If statement 1 is a procedural note or a calibrated assessment of already-public work, the lesson is the institution. If it names a primitive, the lesson is migration speed. In both cases the durable output is the same: a published process for how a credible cryptanalytic claim gets triaged, which is the one thing the 2004 to 2022 record suggests the field has lacked [^20,22,25].

:::references
- {id: 1, title: "Steve Weis (@sweis) post: Cryptography Incident Review Group (public mirror of tweet record)", url: "https://api.fxtwitter.com/sweis/status/2126956656768799014", source: "X via fxtwitter mirror", date: "2026-11-29"}
- {id: 2, title: "Cryptography Incident Review Group (home page)", url: "https://cirg.org/", source: "cirg.org", date: "2026-11-29"}
- {id: 3, title: "CIRG statement 1 (unpublished placeholder)", url: "https://cirg.org/statements/1/", source: "cirg.org", date: "2026-11-29"}
- {id: 4, title: "Scott Aaronson, post of 25 November 2026", url: "https://scottaaronson.blog/?p=10379", source: "Shtetl-Optimized", date: "2026-11-25"}
- {id: 5, title: "Scott Aaronson, Every call (blog home)", url: "https://scottaaronson.blog/", source: "Shtetl-Optimized", date: "2026-11-27"}
- {id: 6, title: "Coinbase on AI and cryptography, as reported by Sulat", url: "https://news.sulat.com/2026/11/29/coinbase-ai-cryptography/", source: "Sulat AI & Tech News", date: "2026-11-29"}
- {id: 7, title: "John D. Cook, Cryptography in the Age of AI", url: "https://www.johndcook.com/blog/2026/11/28/cryptography-and-ai/", source: "John D. Cook", date: "2026-11-28"}
- {id: 8, title: "Lance Fortnow, VP vs VNP", url: "https://blog.computationalcomplexity.org/2026/11/vp-vnp.html", source: "Computational Complexity blog", date: "2026-11-24"}
- {id: 9, title: "Cogentic: Multi-Agent Orchestration for Automated Proof Discovery", url: "https://arxiv.org/abs/2609.40324", source: "arXiv", date: "2026-09-30"}
- {id: 10, title: "google-research cogentic_research_papers directory", url: "https://github.com/google-research/google-research/tree/master/cogentic_research_papers", source: "GitHub", date: "2026-11-25"}
- {id: 11, title: "Google's AI says it proved how fast any big number can be factored", url: "https://madrobot.blog/2026/11/26/google-cogentic-ai-factoring-proof-six-papers/", source: "MadRobot", date: "2026-11-26"}
- {id: 12, title: "Discovering cryptographic weaknesses with Claude", url: "https://www.anthropic.com/research/discovering-cryptographic-weaknesses", source: "Anthropic", date: "2026-07-28"}
- {id: 13, title: "Matthew Green, Cryptographic Engineering blog index", url: "https://blog.cryptographyengineering.com/", source: "Cryptographic Engineering", date: "2026-10-11"}
- {id: 14, title: "NIST pqc-forum thread on the HAWK attack", url: "https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/ATcKPbF8BAAJ", source: "NIST pqc-forum", date: "2026-07-29"}
- {id: 15, title: "Factoring RSA-260", url: "https://cognition.com/blog/factoring-rsa-260", source: "Cognition", date: "2026-09-09"}
- {id: 16, title: "Gidney, How to factor 2048 bit RSA integers with less than a million noisy qubits", url: "https://arxiv.org/abs/2505.15917", source: "arXiv", date: "2025-05-21"}
- {id: 17, title: "Gidney and Ekera, How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits", url: "https://arxiv.org/abs/1905.09749", source: "arXiv", date: "2019-05-23"}
- {id: 18, title: "Google Quantum AI, ECDLP-256 resource estimate (ePrint 2026/625)", url: "https://eprint.iacr.org/2026/625", source: "IACR ePrint", date: "2026-03-30"}
- {id: 19, title: "Quantum error correction below the surface code threshold", url: "https://arxiv.org/abs/2408.13687", source: "arXiv / Nature", date: "2024-08-24"}
- {id: 20, title: "Castryck and Decru, An efficient key recovery attack on SIDH", url: "https://eprint.iacr.org/2022/975", source: "IACR ePrint", date: "2022-07-30"}
- {id: 21, title: "Beullens, Breaking Rainbow takes a weekend on a laptop", url: "https://eprint.iacr.org/2022/214", source: "IACR ePrint", date: "2022-02-25"}
- {id: 22, title: "Yilei Chen, Quantum algorithms for lattice problems (withdrawal note)", url: "https://eprint.iacr.org/2024/555", source: "IACR ePrint", date: "2024-04-19"}
- {id: 23, title: "SHAttered", url: "https://shattered.io/", source: "CWI Amsterdam and Google", date: "2017-02-23"}
- {id: 24, title: "SHA-1 is a Shambles", url: "https://sha-mbles.github.io/", source: "Leurent and Peyrin", date: "2020-01-01"}
- {id: 25, title: "MD5", url: "https://en.wikipedia.org/wiki/MD5", source: "Wikipedia", date: "2026-11-29"}
- {id: 26, title: "Flame (malware)", url: "https://en.wikipedia.org/wiki/Flame_(malware)", source: "Wikipedia", date: "2026-11-29"}
- {id: 27, title: "Dual_EC_DRBG", url: "https://en.wikipedia.org/wiki/Dual_EC_DRBG", source: "Wikipedia", date: "2026-11-29"}
- {id: 28, title: "Coordinated disclosure of vulnerabilities affecting Girault, Bulletproofs, and PlonK", url: "https://blog.trailofbits.com/2022/04/13/part-1-coordinated-disclosure-of-vulnerabilities-affecting-girault-bulletproofs-and-plonk/", source: "Trail of Bits", date: "2022-04-13"}
- {id: 29, title: "Khovratovich, Rothblum and Soukhanov, How to prove false statements (ePrint 2025/118)", url: "https://eprint.iacr.org/2025/118", source: "IACR ePrint", date: "2025-01-25"}
- {id: 30, title: "Project Zero vulnerability disclosure policy", url: "https://projectzero.google/vulnerability-disclosure-policy.html", source: "Google Project Zero", date: "2026-11-29"}
- {id: 31, title: "Reporting Transparency", url: "https://projectzero.google/2025/07/reporting-transparency.html", source: "Google Project Zero", date: "2025-07-29"}
- {id: 32, title: "The Heartbleed Bug", url: "https://heartbleed.com/", source: "Codenomicon", date: "2014-04-07"}
- {id: 33, title: "US lawmakers grill Intel over Meltdown and Spectre handling", url: "https://www.techradar.com/news/us-lawmakers-grill-intel-and-company-over-the-handling-of-meltdown-and-spectre", source: "TechRadar", date: "2018-01-15"}
- {id: 34, title: "NIST Post-Quantum Cryptography project", url: "https://csrc.nist.gov/projects/post-quantum-cryptography", source: "NIST CSRC", date: "2026-10-27"}
- {id: 35, title: "FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard", url: "https://csrc.nist.gov/pubs/fips/203/final", source: "NIST CSRC", date: "2024-08-13"}
- {id: 36, title: "NIST selects HQC as fifth algorithm for post-quantum encryption", url: "https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption", source: "NIST", date: "2025-03-11"}
- {id: 37, title: "NIST IR 8547 final analysis", url: "https://postquantum.com/security-pqc/nist-ir-8547-final/", source: "postquantum.com", date: "2026-10-27"}
- {id: 38, title: "NIST IR 8547 (final) record", url: "https://csrc.nist.gov/pubs/ir/8547/final", source: "NIST CSRC", date: "2026-10-27"}
- {id: 39, title: "Post-quantum visibility", url: "https://blog.cloudflare.com/post-quantum-visibility/", source: "Cloudflare", date: "2026-09-29"}
- {id: 40, title: "Measuring Bitcoin's quantum-exposed supply", url: "https://research.glassnode.com/measuring-bitcoins-quantum-exposed-supply/", source: "Glassnode", date: "2026-05-20"}
- {id: 41, title: "BIP-360: Pay to Merkle Root", url: "https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki", source: "Bitcoin BIPs", date: "2026-11-29"}
- {id: 42, title: "Ethereum post-quantum roadmap", url: "https://pq.ethereum.org/", source: "Ethereum Foundation", date: "2026-11-29"}
- {id: 43, title: "Chaincode Labs sizes up the quantum threat to Bitcoin", url: "https://forklog.com/en/chaincode-labs-sizes-up-the-quantum-threat-to-bitcoin/", source: "ForkLog", date: "2025-06-11"}
- {id: 44, title: "Cryptography Incident Review Group sets out advisory role on cryptanalytic breaks", url: "https://news.lavx.hu/article/cryptography-incident-review-group-sets-out-advisory-role-on-cryptanalytic-breaks", source: "LavX News", date: "2026-11-29"}
- {id: 45, title: "Cryptography Incident Review Group offers advice on code breaks", url: "https://glonce.com/cryptography-incident-review-group-offers-advice-on-code/", source: "Glonce", date: "2026-11-29"}
- {id: 46, title: "Unpublished CIRG statement page briefly visible", url: "https://agihunt.info/en/p/1a226f2402fe520bcce59831a6b", source: "AGI Hunt", date: "2026-11-29"}
- {id: 47, title: "Cryptography Incident Review Group launches to review cryptanalytic advances", url: "https://globaleye24.com/news/cryptography-incident-review-group-launches-to-review-cryptanalytic-advances-3840", source: "Global Eye 24", date: "2026-11-29"}
- {id: 48, title: "How AI tore through a mathematical community", url: "https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/", source: "Quanta Magazine", date: "2026-08-03"}
- {id: 49, title: "Claude and the Riemann zeta function", url: "https://www.anthropic.com/news/riemann-zeta", source: "Anthropic", date: "2026-08-10"}
- {id: 50, title: "CSA research note: AI cryptanalysis and the assumption horizon", url: "https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-cryptanalysis-assumption-horizon-202610/", source: "Cloud Security Alliance", date: "2026-10-20"}
- {id: 51, title: "Measuring LLMs' ability to perform cryptanalysis", url: "https://schneier.com/blog/archives/2026/07/measuring-llms-ability-to-perform-cryptanalysis.html", source: "Schneier on Security", date: "2026-07-28"}
- {id: 52, title: "CERT Guide to Coordinated Vulnerability Disclosure", url: "https://certcc.github.io/CERT-Guide-to-CVD/", source: "CERT/CC", date: "2026-11-29"}
- {id: 53, title: "NIST announces PQC candidates to be standardized and round 4", url: "https://csrc.nist.gov/news/2022/pqc-candidates-to-be-standardized-and-round-4", source: "NIST CSRC", date: "2022-07-05"}
:::
