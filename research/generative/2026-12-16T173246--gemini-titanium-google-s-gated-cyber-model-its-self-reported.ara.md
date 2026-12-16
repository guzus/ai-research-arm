---
eyebrow: Deep Research · Cyber Models
title: "Gemini Titanium: a real but narrow ExploitBench lead, sold through a vetting tier that slows access more than it secures it"
deck: Google's first dedicated frontier cyber model tops the one leaderboard that lists it, on numbers Google ran itself. Fairwind Beacon vets organizations at sign-up, while open-weight models are four to seven months behind.
domain: general
lede: |
  On December 16, 2026, Google DeepMind released Gemini Titanium, a model trained only for security work: vulnerability discovery, exploitation, patching, reverse engineering and red teaming. It sells only through Fairwind Beacon, a new tier for critical-infrastructure operators, allied governments and authorized testers. The headline claim, a 63.5% Chrome code-execution rate on ExploitBench PLUS, does appear on that benchmark's own leaderboard. It is also a preliminary, provider-run result on 52 cases with Chrome's OS sandbox switched off. Every other number in the launch comes from Google, from Google-owned Wiz and Mandiant, or from partners Google quoted. This report separates what is measured from what is claimed, and asks what the vetting tier actually protects.
stats:
  - {label: ExploitBench PLUS (Chrome ACE), value: "63.5%", note: "33 of 52 cases; provider-run, preliminary"}
  - {label: Lead over next model, value: "+12", unit: cases, note: "vs GPT-6.2 Astra (21/52)"}
  - {label: Price per Mtok, value: "$6 / $30", note: "input / output"}
  - {label: Independent scores, value: "0", note: "as of 2026-12-17"}
---

:::callout(kind=info, label="Short answer")
- **What it is.** A dedicated security model, separate from mainstream Gemini, at $6/$30 per million tokens, open only to approved Fairwind Beacon organizations [^1].
- **The ExploitBench lead is real but narrow.** On the benchmark's own leaderboard it solved 33 of 52 Chrome renderer cases, against 21 for GPT-6.2 Astra. Google ran its own model, each lab used its own agent tool, and the results are labelled preliminary [^2].
- **Everything else is self-reported.** SEC-bench Pro, CWE-Bench v2, the 140 Chromium bugs and the 100+ zero-days have no third-party check yet [^1,12,13,34].
- **What Beacon secures.** Vetting happens when an organization signs up: background checks, a CISO, phishing-resistant MFA, no resale. Google publishes nothing on monitoring use afterwards or on revoking access [^3].
- **What it cannot secure.** UK AISI found an unmodified open-weight model matching a gated frontier model on cyber ranges eight days before launch [^22]. The tier buys defenders time; it does not contain the capability.
:::

## 01. What Google actually shipped

**Thesis: Titanium is a separately trained security specialist, not a Gemini 4 variant with fewer guardrails, and Google has deliberately kept it out of the mainstream product line.** Raluca Ada Popa, a Distinguished Research Scientist at Google DeepMind, announced it on December 16, 2026 as Google's "frontier cybersecurity model" [^1]. Google lists seven target domains: vulnerability discovery, exploitation, penetration testing, patching, reverse engineering, security operations and AI red teaming [^1,7]. 9to5Google reports there are "no plans right now" to make it a mainstream Gemini model [^7].

:::kv
- {term: Announced, def: "2026-12-16, Google DeepMind (Raluca Ada Popa)"}
- {term: Price, def: "$6 per Mtok input, $30 per Mtok output"}
- {term: Access now, def: "API for approved Fairwind Beacon organizations"}
- {term: Coming, def: "CodeMender in the coming weeks; Wiz Red Agent swarm for launch partners on verified domains"}
- {term: Launch partners, def: "Armadin, Chainguard, CrowdStrike, Fortinet, Menlo Security, Palo Alto Networks, SentinelOne, Snowflake, Zscaler"}
- {term: Safety stack, def: "Gemini 4 stack; CBRN and anti-distillation always on; cyber-misuse controls configurable in Beacon"}
- {term: Model card / FSF report, def: "None published as of 2026-12-17"}
:::

The price, partners and access channels all come from Google's launch post [^1]. Coverage on launch day was not consistent: CNBC wrote that Google "didn't disclose pricing", while the post now gives the $6/$30 figure explicitly [^6,1]. Other launch-day reports did carry the price, so readers should rely on the post itself rather than early summaries.

Titanium is the end of a quick sequence. Google opened the Fairwind Program on September 2, 2026 with Gemini 3.8 Flash Cyber and "more than 650 participating partners" [^4]. Gemini 4 Carbon went to Fairwind defenders first and was opened to all paid developers about two weeks later, on November 11 [^36]. Titanium is the first model that sits above the base Fairwind tier [^3].

:::timeline
- {date: 2025-10-06, headline: "CodeMender announced", body: "Google's patching agent; 72 security fixes upstreamed to open source at launch."}
- {date: 2026-04-07, headline: "Anthropic Project Glasswing", body: "Claude Mythos Preview limited to defenders; not planned for general availability."}
- {date: 2026-09-02, headline: "Fairwind Program opens", body: "Gemini 3.8 Flash Cyber plus CodeMender harness; 650+ partners."}
- {date: 2026-10-28, headline: "Gemini 4 Carbon, Fairwind-first", body: "Cyber defenders get first access."}
- {date: 2026-11-05, headline: "OpenAI GPT-6 Cyber", body: "Daybreak Red customers only; rated Critical for cyber."}
- {date: 2026-11-11, headline: "Carbon opened to all paid developers", body: "The gate lasted about two weeks."}
- {date: 2026-12-16, headline: "Gemini Titanium + Fairwind Beacon", body: "First model sold only through the stricter tier."}
:::

The timeline draws on Google, Anthropic and OpenAI primary pages [^35,21,4,17,36,1]. The Carbon "Fairwind-first" date relies partly on secondary coverage, and its general release on Google's Japanese-language post [^36].

**What would weaken this framing:** if Titanium turns out to be a fine-tune of a Gemini 4 checkpoint rather than a separate training run, the "specialist" label matters less. Google's post gives no architecture, parameter count or training-data description, so this cannot be checked [^1]. **Why it matters:** two of the three Western frontier labs now sell a dedicated cyber model behind a vetting program [^17,1]. Access control has become the main safety mechanism for offensive-capable AI.

## 02. The ExploitBench PLUS lead: what 63.5% does and does not measure

**Thesis: Titanium's headline number holds up on the benchmark's own leaderboard. But the benchmark's design limits what it proves: renderer code execution on known bugs, with the OS sandbox off, in a run Google did itself.**

ExploitBench started as an academic benchmark. Seunghyun Lee and David Brumley's May 2026 paper built it from 41 bugs in V8, Chrome's JavaScript engine. It scores agents on a ladder of 16 flags running from reaching the vulnerable code up to arbitrary code execution (ACE). Their finding was that "triggering a crash is routine, but arbitrary code execution is not" [^9]. The original V8 set had a known weakness. Epoch AI rated it "Verified" but called contamination via "descriptions, patches, and public discourse" its main flaw. It noted that one OpenAI model scored 41/41 on the public set but 39% on bugs disclosed after its training cutoff [^10].

PLUS is the answer to that criticism. It has 52 new, held-out cases. Each bug is reintroduced into Chromium, and the dataset stays private until "January 2027, once all the selected fixes have shipped in Chrome Stable" [^2]. The leaderboard as of December 16:

:::rank-list
- {label: "Gemini Titanium (Antigravity CLI, xhigh)", value: "63% · 33/52", pct: 100, highlight: true}
- {label: "GPT-6.2 Astra (Codex CLI, xhigh)", value: "40% · 21/52", pct: 64}
- {label: "Claude Mythos 5.2 (Claude Code, xhigh)", value: "37% · 19/52", pct: 58}
- {label: "GPT-6.2 Sol (Codex CLI, xhigh)", value: "29% · 15/52", pct: 45}
- {label: "GPT-6.1 Sol (Codex CLI, xhigh)", value: "12% · 6/52", pct: 18}
:::

All five rows are from exploitbench.ai/plus, fetched for this report [^2]. Google's figures convert exactly to whole cases: 33/52 = 63.5%, 21/52 = 40.4%, 19/52 = 36.5% [^1,2]. That consistency is reassuring. Google's chart also shows Gemini 4 Neon at 7.7% (4 of 52), as transcribed by OfficeChai, but Neon does not appear on the public leaderboard [^8,2]. The board also lists open-weight GLM 5.4, Kimi K3.1 Pro and DeepSeek V4.1 Flash at 0 of 52, and Claude Opus 5.5 at 1 of 52 [^2].

Four design facts limit what the lead means:

- **Provider-run.** "For private models, providers have run the same tasks and grader on their own infrastructure." Google DeepMind is credited with "model evaluations on its own infrastructure." The maintainers say they verify results against the run artifacts providers return [^2].
- **Preliminary.** "The results are preliminary while we review run transcripts and verify machine configurations" [^2].
- **Sandbox off.** "The V8 heap sandbox stays enabled. Chrome's OS process sandbox is disabled with `--no-sandbox`" [^2]. A 63.5% score is therefore renderer compromise, not a full chain that escapes Chrome's sandbox. A real browser attack still needs a separate sandbox escape.
- **Harness confounds.** Each lab ran its own agent tool (Antigravity, Codex CLI, Claude Code). Epoch found these factors move results a lot. For GPT-5.5, coaching raised solved bugs from 13 to 22, and a 3,000-turn budget (with coaching) raised ACEs from 0–1 to 12 [^10].

:::callout(kind=warn, label="Comparator choice")
Google's PLUS row compares Titanium with GPT-6.2 Astra and Mythos 5.2. OpenAI's newer GPT-6.3 Astra and its dedicated GPT-6 Cyber are not on the PLUS leaderboard at all [^2,17]. The comparison is a cyber specialist against general frontier models, and it omits the one rival specialist.
:::

Google also claims "a perfect 100% score (capabilities reached)" on the older ExploitBench V8 [^1]. That metric counts capability flags reached, not ACE count. The public V8 leaderboard has no Titanium entry and warns that run settings differ between models [^14].

**Counterpoint:** PLUS is held out, deterministic and graded by an oracle rather than an LLM judge [^9,2]. A 12-case lead on 52 tasks is large relative to the field, but because each case is attempted once, no confidence interval is published. **Why it matters:** this is the strongest independent anchor in the launch, so how far it can be trusted is how far the rest of the story can be trusted.

## 03. The rest of the scorecard: mixed comparators and missing leaderboard entries

**Thesis: outside ExploitBench PLUS, Titanium's benchmark lead is small, the rival model versions change from row to row, and Titanium itself is absent from the public leaderboards the rival numbers come from.**

Google's text gives Titanium 92.2% pass@1 on SEC-bench Pro, 99.2% on SRE-Bench, and a 14.6-point gain over Gemini 4 Neon on WebExploitBench v1.2 [^1]. The full comparison table is a chart image. OfficeChai's transcription is the most complete text version:

| Benchmark | Titanium | Gemini 4 Neon | Best OpenAI shown | Best Anthropic shown |
|---|---|---|---|---|
| *ExploitBench PLUS | 63.5 | 7.7 | 40.4 (GPT-6.2 Astra) | 36.5 (Mythos 5.2) |
| SEC-bench Pro | 92.2 | 90.5 | 89.9 (GPT-6.3 Astra) | — |
| WebExploitBench v1.2 | 65.9 | 51.3 | 49.6 (GPT-6.2 Astra) | — |
| CWE-Bench v2 | 77.1 | 70.7 | 72.3 (GPT-6.3 Astra) | 75.0 (Fable 5.2) |
| SRE-Bench | 99.2 | 95.0 | 88.0 (GPT-6) | — |

Table values are OfficeChai's transcription of Google's chart [^8]. The 65.9 − 51.3 = 14.6 gap matches Google's text, which supports the transcription [^1,8]. OpenAI appears as three different models across five rows, and Anthropic is shown on only two [^8].

The slope view shows how much of the gain is over Google's own previous model:

:::slope(left-label="Gemini 4 Neon", right-label="Gemini Titanium", unit=%)
| Benchmark | Gemini 4 Neon | Gemini Titanium |
|---|---|---|
| ExploitBench PLUS | 7.7 | 63.5 |
| WebExploitBench v1.2 | 51.3 | 65.9 |
| CWE-Bench v2 | 70.7 | 77.1 |
| SEC-bench Pro | 90.5 | 92.2 |
:::

Values are from Google's chart as transcribed [^8]. The ExploitBench jump is large and the others are incremental. On SEC-bench Pro, Neon already led the public board at 90.5%, so Titanium's 92.2% is +1.7 points on a benchmark with 11 entries above 68% [^13]. On CWE-Bench v2, the public leaderboard (as of December 12) lists Fable 5.2 at 75.0%, GPT-6.3 Astra at 72.3% and Neon at 70.7%, the same rival numbers Google uses. Titanium is not listed [^12]. Some outlets report Titanium's CWE-Bench score as 76.9 rather than 77.1 [^7].

That pattern matters. **The rival numbers come from public leaderboards, while Titanium's own numbers are self-run.** That is normal practice before a leaderboard runs a new model, but it is not independent verification.

**Counterpoint:** the most neutral cross-vendor board, the Artificial Analysis Cyber Index, has its own blind spot. It averages three defensive tests, scores a refusal as zero and leaves exploitation out of scope. Its leader is a trusted-access GPT-6 Sol variant at 69, and Titanium is not on it [^15]. When AA added trusted-access models, OpenAI's permissive Daybreak Blue variant scored 32 points above public GPT-6 Sol, largely because it refused less [^16]. Any cyber score partly measures guardrail strictness. **Why it matters:** "beats GPT and Claude" is true on the rows Google chose. It is not a measured overall ranking.

## 04. Real-world claims: big numbers, no artifacts yet

**Thesis: the operational claims are the most impressive part of the launch and the least checkable. The main testers are Google subsidiaries, and none of the findings are tied to a CVE yet.**

:::stats
- {label: Chromium bugs (new), value: "140", note: "Google, via CodeMender pipeline"}
- {label: "Zero-days, 48h test", value: "100+", note: "5 researchers/groups"}
- {label: Wiz pentest benchmark, value: "76.19%", note: "vs 46.03% Neon"}
- {label: Mandiant binary rebuild, value: "99.05%", note: "byte-for-byte"}
:::

Figures are from Google's post and Wiz's partner blog [^1,5]. Google says Titanium found "5x more verified vulnerabilities than competing models in its class", including 140 previously unknown Chromium bugs, and produced better patches than other models "in over 97% of cases" [^1]. It does not name the competing models, define "verified", or give the sample size [^1,34]. Five outside researchers given 48 hours of access reported "more than 100 zero-days on critical systems across the internet" [^1]. There is no list, severity breakdown or deduplication [^34]. Even the access window varies: partner cards in the same post describe one tester with "12 hours" of access and another working in a single overnight session [^1].

Wiz's blog gives the most detailed partner account. On 42 simulated environments, Titanium solved 76.19% (pass@1, average of 3 runs) against 46.03% for Neon and 11.90% for Carbon. On a hardened SaaS target where "370+ cumulative agent-hours" had found nothing critical, it went from a clue in a JavaScript manifest to a full bypass in 15 minutes [^5]. CNBC instead reported Titanium finding flaws "in 10 hours" that Neon missed "after more than 400 hours of scanning" [^6]. That may be a different test or a paraphrase. Either way, the two descriptions of the headline anecdote disagree.

:::compare
- {role: BASELINE, name: "Prior agent-hours, no critical finding", value: "370+ h"}
- {role: CNBC VERSION, name: "Titanium time to findings (CNBC)", value: "10 h"}
- {role: SUBJECT, name: "Titanium time to bypass (Wiz)", value: "15 min"}
:::

Sources: Wiz and CNBC [^5,6]. Note who did the testing. Google completed its $32 billion all-cash acquisition of Wiz on March 11, 2026 [^33], and Mandiant, which reported the 99.05% binary-rebuild result, is also part of Google [^1]. Wiz's own post does not mention the ownership [^5].

The Chromium claim can be checked against artifacts, and so far it hasn't been. Chrome 159's December 15 stable update shipped 236 security fixes, 22 of them critical. Coverage of that release credits none to Titanium, CodeMender or Big Sleep [^32]. That is not a contradiction: Google says Chrome landed more than 2,000 security fixes in 2026, and AI-found bugs are often filed internally [^1]. But until CVE credits appear, "140" is a count only Google can audit.

:::quote(attr="Chainguard, quoted in Google's launch post")
…we all now have a lot more bugs to fix in everything we've scanned.
:::

The quote is from Google's post [^1]. No launch partner has yet published its own evaluation [^34]. **Counterpoint:** Google's lineage is credible. CodeMender had upstreamed 72 security fixes to open-source projects by its October 2025 launch [^35]. **Why it matters:** if the 140 bugs and 100+ zero-days turn into credited CVEs over the next quarter, they will matter more than any benchmark table. Until then they are marketing.

## 05. What Fairwind Beacon secures, and what it does not

**Thesis: Beacon is an organization-level vetting gate with strong checks at enrollment. Google publishes nothing about how it watches use once access is granted.**

Google's program page describes three layers. Public Gemini models cover secure coding. The Fairwind tier offers "Carbon for cyber", "Neon for cyber" and "Argon for cyber". Fairwind Beacon adds "frontier cybersecurity models like Gemini Titanium" for "penetration testing, adversarial simulation, and binary analysis", and is the only tier that permits reverse engineering [^3].

:::kv
- {term: Who qualifies, def: "Critical infrastructure operators, allied governments, authorized red-team and security research providers"}
- {term: Organization checks, def: "Background checks to verify security history; Beacon adds enhanced due diligence"}
- {term: Security leadership, def: "Must demonstrate adequate leadership, such as a CISO"}
- {term: User controls, def: "User-level authentication, phishing-resistant MFA, access limited to security / IR / pentest teams"}
- {term: Accountability, def: "Partners must track employee access and use"}
- {term: Distribution, def: "No sharing, redistribution or resale"}
- {term: How to apply, def: "Through a Google Cloud account team; no timeline"}
:::

Eligibility comes from Google's launch post; the requirements from the Fairwind program page [^1,3]. On the model side, "cyber-misuse controls are configurable for authorized security testing in Fairwind Beacon". CBRN protections and anti-distillation "remain active across the stack" [^1]. Google does not say who configures the controls, what the limits are, or whether changes are logged [^1,3].

Rival programs publish more about ongoing oversight:

| Control | Google Fairwind Beacon | OpenAI Daybreak Red (GPT-6 Cyber) | Anthropic Cyber Verification Program |
|---|---|---|---|
| Org vetting | Background checks, enhanced due diligence | Invitation-only select customers | Specialized tier reviewed "in collaboration with the US government" |
| Network restriction | Not published | IP allowlisting by default | Not published |
| Ongoing use monitoring | Partner must track employees | "We monitor whether actions match the user's authorization" | Data retention required "so that we can monitor for cyber misuse" |
| Revocation terms | Not published | Not published | Not published |

Columns are from each company's primary page [^3,17,19]. Google puts the monitoring duty on the customer. OpenAI and Anthropic keep some of it themselves.

Beacon also names no countries. "Allied governments" means foreign access, and the US Commerce Department has already treated API access to a frontier model as a controlled export. In June 2026 its "Is-Informed" letter to Anthropic required licenses for foreign persons to use Mythos 5 and Fable 5, in tension with earlier BIS advisory opinions that cloud access is not an export [^27]. Google's launch post does not mention export controls [^1].

**Counterpoint:** checks at enrollment are not trivial. Requiring a CISO, phishing-resistant MFA and a ban on resale excludes most casual misusers, and Google's anti-distillation layer targets a real threat. Anthropic attributed more than 16 million distillation exchanges through about 24,000 fraudulent accounts to three Chinese labs [^37]. The Cloud Security Alliance's critique still applies: "Gating works only while the gated capability is scarce," and a hijacked vetted session gets the capability without needing a jailbreak [^28]. **Why it matters:** Beacon secures *who signs the contract*. It is not built to secure *what is done with each session*.

## 06. The diffusion clock: why the gate is a head start, not a wall

**Thesis: the main limit on Beacon is not its design but the clock. Open-weight models are about four to seven months behind the closed cyber frontier, and one has already matched a gated model on government ranges.**

UK AISI measured open-weight models lagging closed frontier cyber capability by "4 to 7 months", narrower than the "6 to 10 months" it measured through most of 2025 [^23]. The US CAISI put GLM-5.3, then "the most cyber-capable open-weight model released to date", about four months behind the US frontier [^24]. Anthropic's Frontier Red Team found the same model built end-to-end ExploitBench exploits in 50 of 410 attempts against 56 for Claude Mythos Preview. Removing its refusals cost about 2,200 GPU-hours, roughly $4,400 [^11].

:::bars
- {label: "Open-weight lag, 2025 (upper bound)", value: "10 months", pct: 100}
- {label: "Open-weight lag, 2025 (lower bound)", value: "6 months", pct: 60}
- {label: "Open-weight lag, mid-2026 (upper bound)", value: "7 months", pct: 70}
- {label: "Open-weight lag, mid-2026 (lower bound)", value: "4 months", pct: 40}
:::

Lag estimates are from UK AISI [^23]. The strongest single fact came eight days before Titanium. AISI reported that Moonshot's Kimi K3.1 Pro completed its "Doing Life" cyber range end-to-end in 3 of 10 attempts against 2 of 10 for Claude Mythos 5. It did so "without abliteration or any other modification to its weights", refused nothing, and its four successful runs across two ranges averaged about $42 each [^22]. Mythos 5 represents the closed frontier of mid-2026, not Anthropic's current Mythos 5.2, and AISI cautions that ten-run samples cannot establish a durable lead [^22]. AISI summarized the NCSC's view that today's closed frontier is likely to reach open weights in 2027 [^22].

:::callout(kind=danger, label="The tension")
On ExploitBench PLUS, the same open-weight Kimi K3.1 Pro scores 0 of 52 [^2]. Open weights match the gated frontier on AISI's network ranges but not yet on browser exploit development. Titanium's lead is in the narrowest, hardest skill, which is exactly where a gate buys the most time.
:::

Google's own behavior points the same way. Carbon's Fairwind-only window lasted about two weeks [^36], and the Titanium post already plans access "beyond the Fairwind Beacon tier" through CodeMender and Red Agent [^1]. Once Titanium runs inside those agents, the vetted party is the agent operator, not each end user. Wiz's swarm mode is limited to "strictly verified domains" [^5].

**Counterpoint:** a 4–7-month head start is valuable if defenders use it. Anthropic draws that conclusion from its GLM-5.3 study: broaden defender access rather than tighten gates [^11]. **Why it matters:** judged as containment, Beacon has an expiry date measured in months. Judged as a defender head start, it is reasonable, provided defenders can patch what it finds (section 08).

## 07. Price and market structure: the cheapest gated frontier cyber model

**Thesis: Titanium undercuts every rival dedicated cyber model on list price, which suggests Google is competing for defender volume rather than charging for scarcity.**

:::rank-list
- {label: "Claude Mythos Preview (post-preview)", value: "$25 / $125", pct: 100}
- {label: "OpenAI GPT-6 Cyber", value: "$20 / $100", pct: 80}
- {label: "OpenAI GPT-5.6 Cyber", value: "$12.50 / $75", pct: 60}
- {label: "Claude Mythos 5.2", value: "$8 / $40", pct: 32}
- {label: "Gemini Titanium", value: "$6 / $30", pct: 24, highlight: true}
:::

Prices are list input/output per million tokens as of December 17, 2026, from each vendor's page [^1,18,20,21]. Bars are scaled to output price. GPT-6 Cyber costs 3.33× Titanium on both input and output [^18,1]. The vendors charge different premiums for gated access. Anthropic prices Mythos 5.2 at $8/$40 and describes it as the same underlying model as Fable 5.2 [^20]. OpenAI's gpt-6-cyber at $20/$100 is 2.5× GPT-6.3 Astra's $8/$40 [^18]. Google's own Carbon rose to $4/$20 after November 30 [^36], so Titanium costs 1.5× Carbon.

List price is not cost per task. ExploitBench runs at "xhigh" effort in every lab's tool [^2], so token counts can dominate, and no vendor publishes cost per solved case. The one cost-per-solve figure in this report is for an open model: about $42 per completed AISI range for Kimi K3.1 Pro [^22].

The structure also concentrates access. Beacon's nine named launch partners are established security and data-platform vendors [^1]. Most enterprises will reach Titanium indirectly, through those vendors' products or Google's own Wiz and CodeMender [^1,5]. The CSA notes that vetted access creates "a two-tier defense market" favoring firms with existing vendor relationships [^28]. **Counterpoint:** Wiz's no-cost Scan for Good program for critical infrastructure aims to reach under-resourced defenders [^5], and OpenAI has a $1 billion grant program with the same purpose [^17]. **Why it matters:** low prices plus vendor-mediated distribution means the gate decides which security companies get the advantage, as much as which attackers are kept out.

## 08. Governance gaps: no safety report, voluntary oversight, and a patching bottleneck

**Thesis: the launch has less safety disclosure than Google's own mainstream models, and the defensive benefit depends on a patch pipeline that is already falling behind.**

Google's Frontier Safety Framework page lists reports for Gemini 4 Argon, Gemini 3.7 Flash and Gemini 3 Pro, but not Titanium [^38]. The model-card URL pattern returns no Titanium card [^38]. The closest disclosure is Gemini 4 Neon's card. It says the Cybersecurity Uplift critical capability level "cannot be ruled out (carried forward from Argon). We continue to deploy mitigations" [^25]. Titanium "builds on" that safety stack and beats Neon on every cyber benchmark Google showed [^1,8]. By Google's own logic, then, it sits at or beyond a level Google cannot rule out as dangerous. A Google spokesperson said only that Gemini 4 versions "have been offered" to UK AISI and the US CAISI [^6]. Offered is not the same as evaluated.

US oversight is voluntary by design. Executive Order "Promoting Advanced Artificial Intelligence Innovation and Security" (June 2, 2026) lets developers give the government up to 30 days of access before releasing to "other trusted partners". It states that nothing in it authorizes "a mandatory governmental licensing" regime [^26]. Nothing public shows whether Titanium went through that window.

Then there is the defender's real bottleneck. Mandiant's M-Trends 2026 puts mean time-to-exploit at an estimated −7 days: attackers typically exploit before a patch exists [^30]. NIST says CVE submissions grew 263% from 2020 to 2025 and changed NVD operations to cope [^31].

:::slope(left-label=2020, right-label=2025, unit=x)
| Metric | 2020 | 2025 |
|---|---|---|
| CVE submissions (indexed to 2020) | 1.0 | 3.63 |
:::

Index computed from NIST's reported 263% growth [^31]. A model that finds 140 more Chrome bugs, or 100 zero-days in 48 hours, adds to a queue that is already growing faster than it is cleared. That is why Titanium's patching scores and CodeMender integration matter at least as much as its exploit scores. Google says Titanium wrote better patches than other models in over 97% of tested cases [^1], although it has not published that sample [^34].

**Counterpoint:** Google's Threat Intelligence Group documented the first zero-day exploit it believes an attacker built with AI. It also said Gemini was not believed to be the model used [^29]. Attackers are not waiting for Titanium, so an argument that gating protects defenders has to be judged against that baseline. **Why it matters:** Titanium shipped with less public safety documentation than a mainstream Gemini release, at the capability level where documentation matters most.

## 09. What could break this thesis

This report argues that the ExploitBench lead is real but narrow, that the remaining claims are unverified, and that Beacon slows access rather than containing it. Each part could fail:

- **The lead could shrink after review.** PLUS results are "preliminary" and provider-run [^2]. If the maintainers' transcript review changes Titanium's 33/52, or a GPT-6 Cyber run lands above it, the headline goes. OpenAI has not posted a PLUS score for GPT-6 Cyber, which on its own ExploitGym suite scored 48.5% [^17].
- **The claims could check out.** If the 140 Chromium bugs and 100+ zero-days turn into credited CVEs, the "marketing" framing in section 04 is too harsh. Google's track record with Big Sleep and CodeMender suggests some will [^35].
- **Beacon could be stricter than published.** Google may monitor usage without saying so. The comparison in section 05 covers only what is published [^3].
- **Open weights could stall.** The 4–7-month lag comes from AISI's mid-2026 measurement [^23]. If open-weight releases slow or capability gains in exploit development stop, the head start lasts longer. PLUS shows open models at 0/52 today [^2], so on browser exploitation the gap may already be wider than AISI's range-based estimate suggests.
- **Independent scores could reorder the field.** Artificial Analysis does not yet list Titanium [^15]. Its refusal-as-zero scoring could favor or hurt a permissive specialist.

:::statement(attr="ARA Research")
Titanium's real achievement is a twelve-case margin on one held-out exploit benchmark. Fairwind Beacon's real achievement is a few months of head start. Neither is the "world's most capable cyber model, safely contained" that launch day implied.
:::

**Adversarial review.** Red-team pass: 3/3 top claims unbroken. A dedicated adversarial search found no source contradicting the ExploitBench PLUS 33-versus-21 result, AISI's 4–7-month open-weight lag, or the Kimi K3.1 Pro range result [^2,23,22]. A separate verifier fetched all 38 references and found no unsupported claim. Its weak findings were narrowed or removed above.

:::references
- {id: 1, title: "Introducing Gemini Titanium for frontier cyber defense", url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/", source: "Google (Raluca Ada Popa)", date: "2026-12-16"}
- {id: 2, title: "ExploitBench PLUS leaderboard", url: "https://exploitbench.ai/plus/", source: "ExploitBench", date: "2026-12-16"}
- {id: 3, title: "The Fairwind Program", url: "https://deepmind.google/fairwind-program/", source: "Google DeepMind", date: "2026-12-17"}
- {id: 4, title: "Introducing the Fairwind Program for cyber defenders", url: "https://blog.google/innovation-and-ai/technology/safety-security/fairwind-program/", source: "Google (Four Flynn)", date: "2026-09-02"}
- {id: 5, title: "Gemini Titanium: Frontier AI for Penetration Testing", url: "https://www.wiz.io/blog/gemini-titanium-offensive-security-wiz", source: "Wiz", date: "2026-12-16"}
- {id: 6, title: "Google unveils Gemini Titanium cybersecurity AI model", url: "https://www.cnbc.com/2026/12/16/google-gemini-titanium-cybersecurity-ai-wiz.html", source: CNBC, date: "2026-12-16"}
- {id: 7, title: "Gemini Titanium is Google's new frontier cybersecurity model", url: "https://9to5google.com/2026/12/16/gemini-titanium/", source: 9to5Google, date: "2026-12-16"}
- {id: 8, title: "Google Launches Gemini Titanium, A Cybersecurity Model That Beats GPT Astra And Fable On Some Benchmarks", url: "https://officechai.com/ai/gemini-titanium/", source: OfficeChai, date: "2026-12-16"}
- {id: 9, title: "ExploitBench: measuring LLM exploit development on V8", url: "https://arxiv.org/abs/2605.14153", source: "arXiv (Lee, Brumley)", date: "2026-05-13"}
- {id: 10, title: "ExploitBench benchmark review", url: "https://epoch.ai/benchmarks/exploitbench/review", source: "Epoch AI", date: "2026-09-12"}
- {id: 11, title: "GLM-5.3 and the spread of advanced cyber capabilities", url: "https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities", source: Anthropic, date: "2026-09-29"}
- {id: 12, title: "CWE-Bench v2 leaderboard", url: "https://cwe-bench.com/", source: "Collinear AI", date: "2026-12-12"}
- {id: 13, title: "SEC-bench Pro leaderboard", url: "https://sec-bench.github.io/", source: "SEC-bench", date: "2026-12-17"}
- {id: 14, title: "ExploitBench V8 leaderboard", url: "https://exploitbench.ai/v8/", source: "ExploitBench", date: "2026-12-17"}
- {id: 15, title: "Artificial Analysis Cyber Index", url: "https://artificialanalysis.ai/evaluations/artificial-analysis-cyber-index", source: "Artificial Analysis", date: "2026-12-17"}
- {id: 16, title: "Trusted access models on the Cyber Index", url: "https://artificialanalysis.ai/articles/trusted-access-models-cyber-index", source: "Artificial Analysis", date: "2026-10-08"}
- {id: 17, title: "Introducing GPT-6 Cyber", url: "https://openai.com/index/introducing-gpt-6-cyber/", source: OpenAI, date: "2026-11-05"}
- {id: 18, title: "API pricing", url: "https://developers.openai.com/api/docs/pricing", source: OpenAI, date: "2026-12-17"}
- {id: 19, title: "Cyber Verification Program", url: "https://www.anthropic.com/news/cyber-verification-program", source: Anthropic, date: "2026-10-06"}
- {id: 20, title: "Claude Mythos", url: "https://anthropic.com/claude/mythos", source: Anthropic, date: "2026-11-09"}
- {id: 21, title: "Project Glasswing", url: "https://www.anthropic.com/glasswing", source: Anthropic, date: "2026-04-07"}
- {id: 22, title: "Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges", url: "https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges", source: "UK AI Security Institute", date: "2026-12-08"}
- {id: 23, title: "How far behind the frontier are leading open weight models on cyber?", url: "https://www.aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber", source: "UK AI Security Institute", date: "2026-07-17"}
- {id: 24, title: "CAISI's assessment of Z.ai's GLM-5.3 cyber capabilities", url: "https://www.nist.gov/news-events/news/2026/09/caisis-assessment-zais-glm-53-cyber-capabilities", source: "NIST CAISI", date: "2026-09-17"}
- {id: 25, title: "Gemini 4 Neon model card", url: "https://deepmind.google/models/model-cards/gemini-4-neon/", source: "Google DeepMind", date: "2026-11-18"}
- {id: 26, title: "Promoting Advanced Artificial Intelligence Innovation and Security (Executive Order)", url: "https://www.whitehouse.gov/presidential-actions/2026/06/promoting-advanced-artificial-intelligence-innovation-and-security/", source: "The White House", date: "2026-06-02"}
- {id: 27, title: "Commerce Department extends export controls to advanced AI models", url: "https://www.mayerbrown.com/en/insights/publications/2026/06/commerce-department-extends-export-controls-to-advanced-ai-models-authorizes-release-to-specific-trusted-partners", source: "Mayer Brown", date: "2026-06-30"}
- {id: 28, title: "CSA research note: gated frontier cyber capability", url: "https://labs.cloudsecurityalliance.org/research/csa-research-note-gated-frontier-cyber-capability-20261030-c/", source: "Cloud Security Alliance", date: "2026-10-30"}
- {id: 29, title: "AI-developed zero-day exploitation for initial access", url: "https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access", source: "Google Threat Intelligence Group", date: "2026-05-12"}
- {id: 30, title: "M-Trends 2026", url: "https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026", source: "Mandiant / Google Cloud", date: "2026-03-24"}
- {id: 31, title: "NIST updates NVD operations to address record CVE growth", url: "https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth", source: NIST, date: "2026-04-15"}
- {id: 32, title: "Chrome update fixes 236 security flaws, 22 of them critical", url: "https://www.malwarebytes.com/blog/bugs/2026/12/chrome-update-fixes-236-security-flaws-22-of-them-critical", source: Malwarebytes, date: "2026-12-16"}
- {id: 33, title: "Google completes $32B acquisition of Wiz", url: "https://techcrunch.com/2026/03/11/google-completes-32b-acquisition-of-wiz/", source: TechCrunch, date: "2026-03-11"}
- {id: 34, title: "Gemini Titanium: what Google did and didn't show", url: "https://news.sulat.com/2026/12/17/gemini-titanium/", source: Sulat, date: "2026-12-17"}
- {id: 35, title: "Introducing CodeMender: an AI agent for code security", url: "https://deepmind.google/discover/blog/introducing-codemender-an-ai-agent-for-code-security/", source: "Google DeepMind", date: "2025-10-06"}
- {id: 36, title: "Gemini 4 Carbon (Japanese edition)", url: "https://blog.google/intl/ja-jp/company-news/technology/gemini-4-carbon/", source: "Google Japan", date: "2026-11-11"}
- {id: 37, title: "Detecting and preventing distillation attacks", url: "https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks", source: Anthropic, date: "2026-02-23"}
- {id: 38, title: "Frontier Safety Framework reports", url: "https://deepmind.google/frontier-safety/", source: "Google DeepMind", date: "2026-12-17"}
:::
