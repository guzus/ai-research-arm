---
eyebrow: REPORT · AI × CRYPTOGRAPHY
title: "\"Nothing is safe\"? What the Anthropic lattice-cryptanalysis rumor does and does not establish"
deck: A viral thread bundles two confirmed facts, five single-source claims and two guesses. Separating them changes the conclusion.
domain: general
lede: |
  On 29 November 2026 AI commentator Andrew Curran posted that Anthropic had presented a theoretical cryptanalysis breakthrough at a closed MIT workshop, that a 21-member cryptographers' group had formed in response, and that "nothing is safe."[^1,23] The group is real. The breakthrough, as of this writing, is not public. This article audits the thread claim by claim against primary and near-primary sources, reconstructs the one verified precedent (Anthropic's July HAWK/AES results), and states what a lattice-flavored advance would and would not threaten.
stats:
  - {label: CIRG members, value: "21", note: "Forthcoming statement still empty"}
  - {label: HAWK-256 cost, value: "2^64 → 2^38", note: "Anthropic, 2026-07-28"}
  - {label: AES attack speedup, value: "200–800×", note: "7 of 10 rounds"}
  - {label: Thread claims independently confirmed, value: "2 of 10", note: "ARA tally"}
---

## 01. The short answer

:::kv
- {term: What is confirmed, def: "CIRG exists with 21 named-in-part members and an empty statement page; an Anthropic engineer shared it and said it is not an Anthropic group"}
- {term: What is NOT confirmed, def: "That Anthropic presented a breakthrough at a Nov 17 MIT workshop, that it concerns lattices, or that any scheme is practically broken"}
- {term: Best independent signal, def: "Scott Aaronson says labs will soon release a theoretical result with no imminent danger to deployed systems"}
- {term: Verified precedent, def: "July 2026: Claude Mythos Preview attacked HAWK-256 and seven-round AES; the HAWK team withdrew from NIST"}
- {term: Verdict, def: "Plausible theoretical announcement; the 'nothing is safe' framing is the author's speculation, not evidence"}
:::

**Thesis:** the thread is best read as a rumor with a real core. The core (a review group exists, and credible people expect a theoretical result) is corroborated; the specifics (workshop, lattices, Anthropic as presenter) trace to one author.[^4] The prediction that all of cryptography is at risk is not supported by anything public.[^6,7]

## 02. What the tweet actually says, and who else says it

Curran's post appeared on 2026-11-29 at 19:49 UTC and had roughly 200,000 views and 2,562 likes at capture; it quotes no other tweet and links no document.[^23] Its factual assertions, as summarized by a proxy capture of the post, are: a closed Lattice Frontier Workshop at MIT CSAIL on November 17; a NIST post-quantum panel on disclosure; a session "Understanding the Anthropic results" later relabeled "Discussion"; a new 21-member Cryptography Incident Review Group (CIRG) whose membership includes all 14 organizers and speakers; Anthropic engineer Steve Weis sharing the site early; and a Vinod Vaikuntanathan quote about assumptions surviving AI.[^23] Two further items are explicit speculation: that Claude found a lattice advance that is not yet practical, and that OpenAI has similar findings with an announcement possibly "Monday."[^23]

:::stack-bar(legend=true)
- {label: Independently confirmed, pct: 20}
- {label: Single-source (Curran only), pct: 50}
- {label: Quote not located, pct: 10}
- {label: Speculation, pct: 20}
:::

:::note
ARA tally of the ten discrete assertions in the thread as of 2026-11-30. Confirmed = CIRG exists with 21 members; Weis shared the site. Single-source = workshop date/place, Anthropic presentation, NIST panel, renamed session, 14-person overlap. Not located = the Vaikuntanathan quotation, which a targeted search did not find verbatim. Speculation = "lattice advance" and "OpenAI Monday."
:::

Downstream coverage amplifies rather than confirms. One write-up traces every workshop detail (date, presentation, schedule change, panel, 14-person overlap) to Curran and notes it cites no schedule document and no named attendee confirming the presentation.[^4] Another aggregator reports the same story and flags that several sources are "secondhand" copies of the tweet.[^19]

## 03. The confirmed core: CIRG and its limits

CyberScoop reports that CIRG's website lists 21 members from universities, research institutions and industry in the US, Europe and Asia, serving in a personal capacity, with a "Forthcoming statement" not yet published.[^2] Named members include Dan Boneh (Stanford), Matthew Green (Johns Hopkins), Yael Tauman Kalai and Vinod Vaikuntanathan (MIT), Vadim Lyubashevsky (IBM Research), Chris Peikert (Michigan) and Justin Thaler (Georgetown).[^5] The group says its jobs are advising on how to disclose a break, communicate with affected parties and plan for resilience.[^3,5]

Steve Weis, an Anthropic engineer who announced the site, wrote that CIRG "is an independent review group for cryptography work, not an Anthropic group," and later said his post was not "any sort of announcement or intentional vague post."[^2,3] Anthropic did not respond to CyberScoop's request for comment.[^2]

What the group does not say matters as much. The site does not name an incident, algorithm or lab, and CyberScoop notes it is unclear how CIRG selects incidents, publishes findings, or whether it has any formal authority.[^2,5] Inferring a specific Anthropic break from the existence of a review group is therefore a leap: a disclosure-process group is also exactly what one would form if several labs expected results.

**Counterpoint:** the timing is suggestive. A 21-person, high-profile roster launching days after a closed workshop and during active rumors is unusual, and the overlap claim (14 of 21) would be notable if true, but it is only checkable against a roster and schedule that are not public.[^4]

## 04. The independent signal: Aaronson's hint

The strongest outside corroboration is Scott Aaronson. In a post dated 2026-11-27 he writes that he has "specific information" that the labs will soon release a major breakthrough in theoretical cryptanalysis, that it "will not lead to imminent danger" for deployed cryptosystems, and that he cannot say more on the record.[^6] He also says he has heard rumors of breaks that would be dangerous if real, but has no actionable information on them.[^6]

Two cautions. First, the post is written as a satirical phone call with a financial-newsletter character, with a serious update appended, so tone is not a guide to confidence.[^6] Second, secondary summaries report earlier Aaronson statements (a 2026-11-25 post saying he is "virtually certain" the labs hold "one or more bombshells," and an October remark that labs had begun testing models on cryptography); I could only read these second-hand, so treat them as unverified quotations.[^16,17] Neither Aaronson's post nor The Decoder's summary mentions the MIT workshop or Anthropic by name as the presenter.[^3,6]

Notably, the one thing both Curran and Aaronson agree on, a theoretical result that is not an immediate danger, is also the weakest, most boring reading of the thread. Curran's "nothing is safe" closing is not a claim either Aaronson or any named cryptographer makes.[^6,23]

## 05. The verified precedent: what Anthropic actually published in July

The best evidence of what an AI-lab cryptanalysis result looks like is the one already published. On 2026-07-28 Anthropic's Frontier Red Team reported that Claude Mythos Preview found a key-recovery attack on HAWK-256, a challenge-size parameter set of the HAWK lattice signature scheme, cutting the expected cost from 2^64 to 2^38 operations, with about 60 hours of work to find, build and verify it and roughly $100,000 in API spend.[^7] The mechanism is a nontrivial automorphism in HAWK's lattice that speeds up enumeration; Anthropic states the attack is still exponential-time, is specific to HAWK, and does not affect other NIST candidates or lattice cryptography generally.[^7]

:::slope(left-label="Prior estimate", right-label="Mythos attack", unit="bits")
| Item | Prior estimate | Mythos attack |
|------|------|------|
| HAWK-256 key-recovery cost (log2 operations) | 64 | 38 |
:::

The same release reported a 200–800× speedup of a meet-in-the-middle attack on seven-round AES-128, via a technique Anthropic calls the Möbius Bridge; production AES-128 has ten rounds, and the underlying attack still assumes about 2^105 chosen plaintexts, so it remains impractical.[^7,8] Anthropic's own conclusion is that "no production software will have to change."[^7]

Independent specialists agreed on the narrow technical claim and rejected the broad one. A reply on NIST's pqc-forum stated: "We confirm that their attack approximately halves the block size required in lattice reduction to recover (an equivalent) secret key."[^13] HAWK co-designer Léo Ducas said HAWK was not completely broken, that the idea AI will break all cryptography or that "post-AI cryptography" is needed "doesn't make sense" to him, and that a human reached similar results later the same week.[^11,12]

:::timeline
- {date: 2026-05-14, headline: "NIST advances nine signature candidates to round 3", body: "HAWK is the only lattice-based candidate among them."}
- {date: 2026-06, headline: "Anthropic discloses HAWK findings to its authors", body: "Release later coordinated through the NIST mailing list."}
- {date: 2026-07-28, headline: "Anthropic publishes HAWK-256 and 7-round AES results", body: "Cost 2^64 to 2^38; AES attack 200-800x faster."}
- {date: 2026-07-29, headline: "HAWK team withdraws from NIST process", body: "Round 3 left with no lattice candidate."}
- {date: 2026-11-17, headline: "Alleged MIT Lattice Frontier Workshop", body: "Single-source claim (Curran); no schedule or attendee confirmation public."}
- {date: 2026-11-27, headline: "Aaronson: labs will soon release theoretical cryptanalysis", body: "No imminent danger to deployed systems."}
- {date: 2026-11-29, headline: "CIRG site surfaces; Curran thread posted", body: "Statement page still empty."}
:::

NIST's own record confirms the process facts: nine candidates entered round 3 on 2026-05-14, and the HAWK team withdrew on 2026-07-29 after Anthropic's announcement.[^9,10] HAWK was the only lattice-based scheme in that set.[^10]

## 06. Why "lattice" is the word that matters, and why it still does not mean "broken"

The thread's single technical hint is lattices. That hint matters because the standardized post-quantum key-encapsulation and signature schemes finalized by NIST are lattice-based, so a genuinely general lattice advance would be the most consequential theoretical class of result for them. This is my inference from how the standards are built rather than a claim in any source I could retrieve for this run, and no source says the rumored result is general.

What the public record supports is narrower. The July attack worked because HAWK's designers had pushed for maximum efficiency, going, in Ducas's words, "one step too far in comparison with the now standardised methods"; the weakness was in one experimental design, not the surrounding research direction or the standardized schemes.[^11] A secondary source reports the finalized standards ML-KEM, ML-DSA and SLH-DSA unaffected by that result.[^10]

Theoretical results also differ from practical ones in cost. Anthropic notes that even a full-round AES attack of the kind it studied would cost hundreds of millions of dollars, and that human verification of the AES result took two researchers nearly a month.[^7] Aaronson's own framing for the coming release is "no immediate practical import."[^6]

**What would falsify the "lattice breakthrough" reading:** a CIRG statement or lab paper that concerns a non-lattice primitive; or a result that, like HAWK, bites only a parameter set or design variant. **What would confirm a serious threat:** a reproducible attack with concrete cost at standardized parameters, which no one has shown.[^5]

## 07. The market and policy reading

Crypto-asset commentary has already folded the rumor into a quantum-versus-AI debate. Coinbase's CEO said on the November earnings call that quantum computing is a bigger long-term threat to crypto than AI and expressed little worry about AI breaking elliptic-curve cryptography.[^15] That predates the thread and is a statement of priors, not a rebuttal of it.

Practical guidance from the better write-ups is consistent: keep a cryptographic inventory, continue post-quantum migration on schedule, demand reproducible evidence before reacting, and do not rotate keys off-cycle absent a shipped break.[^5] Experts quoted after the July result likewise said there is "nothing you need to change."[^21]

The reputational dynamic is its own risk. A rumor with a real institutional artifact (CIRG) and a respected corroborator (Aaronson) is harder to dismiss than a pure meme, and secondary sites already present the workshop details as fact.[^4,19] Treating that repetition as independent confirmation would be a circular-sourcing error.

## 08. What could break this thesis

- **A lab paper lands that is general.** If the forthcoming result is a subexponential or structural lattice algorithm with implications for standardized parameters, the "boring theoretical result" reading fails. Aaronson explicitly separates the announced result from the dangerous-if-true rumors, but he cannot rule out the latter.[^6]
- **The workshop claim is true and well sourced.** My rating of it as single-source reflects what is public on 2026-11-30, not a finding that it is false. A workshop agenda or attendee confirmation would move it up.[^4]
- **Aaronson's information is wrong.** His post is partly satirical and his sources are anonymous; a retraction or non-event would remove the independent corroboration.[^6]
- **AI-assisted attacks scale.** The July work cost about $100,000 and 60 hours for a challenge-size instance; Anthropic itself predicts verification, not discovery, becomes the bottleneck.[^7] If discovery keeps getting cheaper, the base rate of small structural results rises even if each is harmless.
- **Counter-evidence of calm.** Some outlets report CIRG member Vaikuntanathan describing some rumors as "blown up" and others "flat out wrong," and urging Plan B and Plan C readiness; this is reported second-hand and I could not locate his tweet's quoted sentence.[^4]

Red-team note: the three load-bearing claims (CIRG is real and not an Anthropic group; the July HAWK/AES figures; the Aaronson statement) each survived targeted searches for contradiction in this run, but the run's red-team and verifier passes were done inline by the author, not by independent sub-agents.

## 09. Bottom line

The thread is accurate where it is checkable and unsupported where it is dramatic. A review group exists; credible voices expect a theoretical AI-lab cryptanalysis result without imminent danger; Anthropic has already shown, with numbers, what such a result looks like (HAWK-256 and seven-round AES) and how cautiously experts read it.[^2,6,7,11] Whether the November result is lattice-related, who presented it, and whether it threatens anything deployed are all open. The decision-relevant action is unchanged: keep migrating on schedule and watch the CIRG statements page.[^5]

:::references
- {id: 1, title: "Andrew Curran (@AndrewCurran_) status 2127127873802911864", url: "https://x.com/AndrewCurran_/status/2127127873802911864", source: "X", date: "2026-11-29"}
- {id: 2, title: "Cryptographers form review group in the midst of rumors over encryption discoveries", url: "https://cyberscoop.com/cryptography-incident-review-group-ai-encryption-rumors/", source: "CyberScoop", date: "2026-11-29"}
- {id: 3, title: "An expert cryptography panel is preparing a statement as signs mount that AI labs cracked a theoretical barrier", url: "https://the-decoder.com/a-21-member-cryptography-panel-is-preparing-a-statement-as-signs-mount-that-ai-labs-cracked-a-theoretical-barrier/", source: "The Decoder", date: "2026-11-29"}
- {id: 4, title: "Private MIT Workshop Links Anthropic Cryptanalysis Claims to New Encryption Group", url: "https://huggingnews.com/ai/private-mit-workshop-links-anthropic-cryptanalysis-claims-to-new-encrypt-a616eab8", source: "HuggingNews", date: "2026-11-28"}
- {id: 5, title: "CIRG: 21 Cryptographers on AI Crypto Breaks (Nov 2026)", url: "https://explainx.ai/blog/cryptography-incident-review-group-cirg-21-cryptographers-november-2026", source: "explainx.ai", date: "2026-11-29"}
- {id: 6, title: "Every call", url: "https://scottaaronson.blog/?p=10387", source: "Shtetl-Optimized", date: "2026-11-27"}
- {id: 7, title: "Discovering cryptographic weaknesses (Frontier Red Team)", url: "https://anthropic.com/research/discovering-cryptographic-weaknesses", source: "Anthropic", date: "2026-07-28"}
- {id: 8, title: "Anthropic Says Claude Found New Attacks on HAWK and Reduced-Round AES", url: "https://www.esecurityplanet.com/artificial-intelligence/news-claude-mythos-hawk-reduced-round-aes-attacks/", source: "eSecurity Planet", date: "2026-07-31"}
- {id: 9, title: "Nine candidates advance to third round of additional digital signatures PQC", url: "https://www.nist.gov/news-events/news/2026/05/nine-candidates-advance-third-round-additional-digital-signatures-pqc", source: "NIST", date: "2026-05-14"}
- {id: 10, title: "Round 3 additional signatures", url: "https://csrc.nist.gov/Projects/pqc-dig-sig/round-3-additional-signatures", source: "NIST CSRC", date: "2026-07-29"}
- {id: 11, title: "AI helps uncover weakness in cryptographic method of Leiden researchers", url: "https://www.universiteitleiden.nl/en/news/2026/08/ai-helps-uncover-weakness-in-cryptographic-method-of-leiden-researchers", source: "Leiden University", date: "2026-08"}
- {id: 12, title: "AI moment, not danger, for cryptography yet", url: "https://www.thestack.technology/ai-moment-not-danger-cryptography-yet/", source: "The Stack", date: "2026-08"}
- {id: 13, title: "HAWK-n Key Recovery Reduces to SVP in Dimension n/2 + 1", url: "https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/JXBDCsVLBAAJ", source: "NIST pqc-forum", date: "2026-07"}
- {id: 14, title: "Claude AI Just Cracked a Post-Quantum Test Scheme and Found a Faster 7-Round AES Attack", url: "https://thehackernews.com/2026/07/claude-ai-just-cracked-post-quantum.html", source: "The Hacker News", date: "2026-07"}
- {id: 15, title: "When Not If: Coinbase Chief Sees Quantum, Not AI as The Biggest Threat to Crypto", url: "https://thequantuminsider.com/2026/11/03/when-not-if-coinbase-chief-sees-quantum-not-ai-as-the-biggest-threat-to-crypto/", source: "The Quantum Insider", date: "2026-11-03"}
- {id: 16, title: "Scott Aaronson says AI labs will soon release a major breakthrough in theoretical cryptanalysis", url: "https://quantumstate.news/news/2026/11/27/scott-aaronson-says-ai-labs-will-soon-release-theoretical-cryptanalysis", source: "QuantumState", date: "2026-11-27"}
- {id: 17, title: "Did AI labs break RSA? A top computer scientist says they are sitting on code-breaking bombshells", url: "https://madrobot.blog/2026/11/27/ai-labs-break-rsa-encryption-rumour-aaronson/", source: "madrobot", date: "2026-11-27"}
- {id: 18, title: "AI Cryptography Breakthrough Claims Remain Unverified", url: "https://wearethefrontier.org/world/2026/11/28/ai-labs-cryptography-breakthrough-claims", source: "The Frontier", date: "2026-11-28"}
- {id: 19, title: "Anthropic cryptanalysis breakthrough handled", url: "https://agihunt.info/en/p/1a228e1a8a241834fd95ffd9473", source: "AGI Hunt", date: "2026-11"}
- {id: 20, title: "What is CIRG, the 21-cryptographer group that appeared after Scott Aaronson's AI hint?", url: "https://www.nacionale.com/en/articles/what-is-cirg-cryptography-incident-review-group-21-cryptographers-aaronson-ai-statement", source: "Nacionale", date: "2026-11"}
- {id: 21, title: "AI found a weakness in one of the world's most studied encryption systems", url: "https://www.livescience.com/technology/artificial-intelligence/ai-found-a-weakness-in-one-of-the-worlds-most-studied-encryption-systems-is-your-data-under-threat", source: "Live Science", date: "2026-07"}
- {id: 22, title: "Add post-AI encryption to your to-do list", url: "https://www.defenseone.com/technology/2026/10/add-post-ai-encryption-your-do-list/416722/", source: "Defense One", date: "2026-10"}
- {id: 23, title: "Capture of Curran's tweet (fxtwitter API)", url: "https://api.fxtwitter.com/AndrewCurran_/status/2127127873802911864", source: "FxTwitter", date: "2026-11-29"}
:::
