---
eyebrow: Deep Research · Vulnerability Scoring
title: "The exploit with no final version: GPT-6 Cyber, nginx2root, and what adaptive exploitation actually breaks in CVSS"
deck: "OpenAI's model kept an NGINX HTTP/2 exploit working on a loaded server where a scripted one stalled. The CVSS formula survives that result. The labels teams attach to bugs by hand, and the habit of discounting 'hard to exploit' flaws, are what it breaks."
lede: |
  On 15 December 2026 OpenAI published a short research post with a large claim. Against CVE-2026-123007, a heap overflow in NGINX's HTTP/2 flow control, GPT-6 Cyber reached code execution "in every trial" on a heavily loaded Rocky Linux server, where a conventional hardcoded exploit stopped in every run. OpenAI's lesson for defenders was blunt: "revise CVSS scores where the evidence indicates higher exploitability." This piece checks that against the scoring record. We read the CVSS v3.1 and v4.0 specifications, the bug's CVE record, CISA's enrichment, EPSS's daily history, and the independent exploit work by Rapid7, Wiz, StepSecurity and Xint. The answer is narrower and more useful than the headline. CVSS base scoring already assumes an attacker with perfect knowledge, and in v4.0 the "hard to exploit" flag moves this bug by a tenth of a point. The parts that fail are a v3.1 Attack Complexity discount worth 1.7 points, and the hand-entered labels such as CISA's "Automatable: no" that nobody re-runs.
stats:
  - {label: "CVSS v3.1 (F5)", value: "8.1", note: "High · AC:H"}
  - {label: "CVSS v4.0 (F5)", value: "9.2", note: "Critical · AC:H"}
  - {label: "EPSS, 2026-12-15", value: "0.488", note: "98.9th percentile"}
  - {label: "CISA SSVC 'Automatable'", value: "no", note: "unchanged since 2026-11-18"}
---

:::kv
- {term: "Does adaptive exploitation break CVSS math?", def: "Not the base formula. CVSS already scores as if the attacker has 'advanced knowledge of the target system' [^20]. Under v4.0, CVE-2026-123007 moves only from 9.3 to 9.2 when Attack Complexity flips to High [^4,20]."}
- {term: "What it does break", def: "The v3.1 habit of discounting memory bugs as AC:H because ASLR must be beaten (9.8 down to 8.1) [^19]. Also the one-time labels: CISA's SSVC still says Exploitation 'none', Automatable 'no' [^4]."}
- {term: "What already adapted", def: "EPSS. It rose from 0.064 to 0.488 in under four weeks with no change to the CVSS vector [^18]."}
- {term: "How strong is OpenAI's evidence?", def: "One bug, one server, no trial count, source code supplied, a researcher guiding. The bug was found with an OpenAI partner [^1,11]. The loaded-server failure of static exploits is independently corroborated [^12]."}
- {term: "Practical answer", def: "Treat measured exploit reliability as threat evidence, not base severity. Re-run the hand-entered labels whenever capability changes. Stop letting 'ASLR must be bypassed' lower patch priority on internet-facing parsers."}
:::

## 01. What OpenAI showed, and what it left out

The claim is real but thin. It is one bug, one test server, no published trial count, and a partner that co-found the bug. That makes it a demonstration of a mechanism, not a measurement of a rate.

OpenAI's post, by Dave Aitel, calls the technique "dynamic weird machine programming." The model "can dynamically customize its payload and exploit techniques for the current live target." It decides what to inspect, reads the results, and picks its next step, so that "no 'final version' of the exploit ever needs to exist" [^1]. The bug handed the exploit a live memory reader. The scripted exploit used that reader to find its own heap objects, but it halted when it hit "an unexpected byte in the object it planned to modify," judging that continuing would crash the worker [^1]. GPT-6 Cyber, given NGINX source code to interpret the leaked bytes, "found another usable object, checked its assumptions against the running process," and finished the job [^1]. OpenAI says it did so "without knowing it was Rocky Linux ahead of time." It also says the model detected AVX-512 support at runtime and got memory disclosure and code execution on machines with and without it [^1].

:::kv
- {term: Target, def: "CVE-2026-123007, NGINX ngx_http_v2_module flow-control underflow, fixed in 1.31.9 and 1.30.7 [^1,5]"}
- {term: Environment, def: "One Rocky Linux test server 'under heavy load' [^1]"}
- {term: "Model inputs", def: "Live memory reader from the bug, a local copy of NGINX source, and in the general method 'an experienced researcher guiding it' [^1]"}
- {term: "Baseline", def: "A hardcoded exploit that 'stopped in every run we observed'; OpenAI notes better heap grooming would have taken 'another couple days' [^1]"}
- {term: "Result", def: "'Code execution in every trial'; no N, cost, wall-clock time or human-intervention count published [^1]"}
- {term: "Model access", def: "GPT-6 Cyber, launched 2026-11-05 to approved Daybreak Red customers; rated Critical for cybersecurity under OpenAI's Preparedness Framework [^2]"}
:::

The omissions matter because OpenAI has shown it can publish denominators. Its November kernel write-up reported 1,724 reproduced bugs, 948 local-privilege-escalation exploits and a run cost of $1,213,430, about $1,279 per exploit [^3]. The NGINX post has none of that. Commentators noticed within hours: "The demo has one environment, one bug and no outside replication" [^41].

Provenance also cuts against independence. OpenAI says Ikotas Labs, a Japanese firm, found the bug with Codex and shared a working exploit [^1]. Ikotas's own disclosure says it found the flaw "in joint research with OpenAI's security team" (our translation from Japanese) [^11]. The bug itself was not obscure. Wiz, Rapid7, Xint and others reported CVE-2026-123007 independently [^13]. Xint coined the "nginx2root" name for six bugs, five in NGINX and one in the Linux kernel [^10], and the nginx change log credits Xint.io [^6].

What would weaken the claim most is a skilled human building an exploit that survives the same load. OpenAI's comparison is with its own fail-safe script, not with Rapid7's or Wiz's best work. What makes the claim hard to dismiss is §03: an unaffiliated lab saw the static public exploit fail in exactly the way OpenAI describes.

Why this matters: the post's normative advice rests on a capability shown once. The scoring argument has to stand on the mechanism, which is checkable, rather than on "every trial", which is not.

## 02. The bug and the labels it carries

Before asking whether AI breaks the score, look at the score. CVE-2026-123007 already carries five different judgments from five sources, and only one of them has moved since disclosure.

F5, the CVE Numbering Authority, published the record on 18 November 2026. It scored the bug `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H` = **8.1 High** and `CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N` = **9.2 Critical** [^4]. The weaknesses are CWE-191 (integer underflow) and CWE-787 (out-of-bounds write). The record lists no workaround [^4]. F5's description sets the condition that drives the AC:H choice: attackers "can execute code on systems with Address Space Layout Randomization (ASLR) disabled," or where ASLR can be bypassed [^4]. Every NGINX version from 1.9.5 through 1.31.8 with HTTP/2 enabled is vulnerable [^5]. Ikotas dates the flaw to the 1.9.5 release of September 2015 [^11].

| Scorer | Rating | Basis | Date |
|---|---|---|---|
| *F5 (CNA), CVSS v4.0 | 9.2 Critical | AC:H / AT:N [^4] | 2026-11-18 |
| F5 (CNA), CVSS v3.1 | 8.1 High | AC:H [^4] | 2026-11-18 |
| Rapid7 | 9.2 Critical | v4.0 with AC:H / AT:P [^7] | 2026-11-18 |
| Red Hat | Critical | 8.1 vector, own severity scale [^16] | 2026-11-20 |
| Ubuntu | High | "this is an RCE" [^17] | 2026-11-18 |
| CISA ADP (SSVC) | Exploitation none · Automatable no · Technical impact total | decision points [^4] | 2026-11-18 |

The disagreement in the table is not noise. Rapid7 put the exploit's preconditions into Attack Requirements (AT:P), while F5 put them in Attack Complexity [^4,7]. Under v4.0's scoring both land on 9.2 (§04). Red Hat and Ubuntu read the same 8.1 vector and reach different bands [^16,17]. CISA's three SSVC decision points are dated the day of disclosure and remain unchanged in the record [^4].

:::timeline
- {date: "2026-10-11", headline: "Xint finds the bug", body: "Reported to F5 through HackerOne on 16 October [^13]."}
- {date: "2026-11-18", headline: "Fixes ship: nginx 1.31.9 and 1.30.7", body: "Coordinated disclosure. Wiz confirms RCE with an ASLR bypass on official builds; Rapid7 publishes analysis and a public PoC [^6,7,9]."}
- {date: "2026-11-19", headline: "Independent lab reproduction", body: "StepSecurity gets code execution in 3 of 3 runs on an idle server [^12]. EPSS stands at 0.064 [^18]."}
- {date: "2026-11-20", headline: "Ikotas Labs post", body: "Describes joint research with OpenAI's security team [^11]."}
- {date: "2026-11-26", headline: "Singapore CSA: 'reportedly being actively exploited'", body: "No source or indicators named [^14]."}
- {date: "2026-12-09", headline: "nginx 1.31.11 / 1.30.9", body: "Further CVE fixes plus an HTTP/2 flow-control bugfix with no CVE [^6]."}
- {date: "2026-12-11", headline: "Still not in CISA KEV", body: "No confirmed exploitation reported [^13]."}
- {date: "2026-12-15", headline: "OpenAI's GPT-6 Cyber post", body: "Adaptive exploit on a loaded server; EPSS 0.488 [^1,18]."}
:::

Counterpoint: the ASLR condition in F5's text was arguably stale on day one. Wiz says "typical memory safety mitigations such as ASLR do not protect against these issues," because the bugs give "memory read access prior to code execution" [^9]. A bug that leaks its own layout is the textbook case where AC:H describes a hurdle the bug itself removes.

Why this matters: the "break" OpenAI points at is not abstract. It is a specific AC:H, set once on 18 November, that a human-built public exploit had already undercut on the same day.

## 03. Reliability was always the hidden variable

The real gap between "vulnerable" and "owned" for this bug is not ASLR. It is whether an exploit keeps working on a live, noisy server. Independent testing shows the public exploit loses exactly that.

Rapid7's public exploit is impressive and fragile. It needs "approximately 128 GB of HTTP/2 data." It took two and a half minutes in Rapid7's demo, an estimated seventeen minutes on a 1 Gbit/s link, and a link slower than about 300 Mbit/s runs past nginx's one-hour connection limit [^7]. It depends on "a specific x86-64 glibc EVEX/YMM memcpy implementation selected at runtime" [^7]. Rapid7 also writes that "execution as the master process or root has not been established" [^7]. The repository README says the exploit is "only suitable to demonstrate the given RCE exploitation strategy against a local freshly started Docker container" [^8].

StepSecurity then tested the load question that OpenAI's post turns on. On an idle nginx 1.31.8 the exploit created a file "in about 3 minutes" on each of three runs [^12]. Then, "with 4 clients repeatedly fetching a static page, the exploit could not leak the memory addresses it needs, and stopped." With 16 clients "it failed the same way" [^12]. A `limit_conn` of 4 or 8 broke it because it opens 16 extra connections. Behind an HTTP/2-terminating proxy, "the exploit gave up within half a second" [^12].

:::compare
- {role: "IDLE SERVER", name: "Public PoC, StepSecurity lab", value: "3/3 runs, ~3 min each"}
- {role: "LIGHT LOAD", name: "Public PoC, 4–16 background clients", value: "Stopped: could not leak addresses"}
- {role: SUBJECT, name: "GPT-6 Cyber, OpenAI 'heavy load'", value: "'Every trial' (N not disclosed)"}
:::

Put next to each other, the two reports explain each other. A static exploit encodes assumptions about heap layout, and live traffic violates them. OpenAI says its own script halted on "an unexpected byte" [^1]. StepSecurity's public PoC halted when concurrent clients disturbed the leak [^12]. OpenAI's claim is that a model watching the leak can re-plan around the disturbance [^1]. That is a claim about **reliability under realistic conditions**, the one property neither the CVSS vector nor the PoC's existence encodes.

The sibling bug shows the same pattern. Unit 42 chained CVE-2026-123633, a use-after-free, into pre-auth code execution as the worker user. It notes that "the chain required a non-default NGINX configuration, and some attempts did not open a shell" [^15]. Wiz, which withheld its exploits, says such bugs "require the attacker to disclose memory addresses, groom and shape the heap correctly" [^9].

Counterpoint: "heavy load" in OpenAI's lab is undefined, and StepSecurity's "light load" was 4 to 16 clients fetching one page [^1,12]. Production traffic is messier still: proxies, CDNs and `limit_conn` all break the public exploit's connection pattern before heap state ever matters [^12]. An adaptive exploit that survives heap noise still has to reach the origin server.

Why this matters: if reliability is the scarce resource, then any tool that cheaply manufactures it moves real-world risk more than any change to the vector string could.

## 04. What CVSS actually prices, and why the answer is a tenth of a point

CVSS was never asked to price reliability. Its base metrics assume a reasonable worst case. So the real question is how much of the score sits on a reliability-shaped assumption. In v3.1 the answer is a lot; in v4.0 it is almost nothing.

The v3.1 specification defines Attack Complexity as "the conditions beyond the attacker's control that must exist in order to exploit the vulnerability" [^19]. Its High examples include preparing the target "to improve exploit reliability" and "overcoming advanced exploit mitigation techniques" [^19]. Numerically, AC:H carries a weight of 0.44 against 0.77 for AC:L [^19]. For the vector F5 used, that cuts the exploitability sub-score from 3.887 to 2.221, about 43% [^19]. The base score falls from **9.8 Critical to 8.1 High** [^19].

CVSS v4.0 redrew the line deliberately. Attack Complexity now covers actions to "actively evade or circumvent existing built-in security-enhancing conditions," and AC:H names "circumvention of address space randomization (ASLR) or data execution prevention (DEP)" [^20]. The spec adds that AC "does not relate to the amount of time or attempts it would take for an attacker to succeed, e.g. a race condition" [^20]. Base scoring assumes "the attacker has advanced knowledge of the target system" and "the reasonable worst-case impact across different deployed environments" [^20]. In v4.0's lookup-table scoring, AC:L/AT:N puts this vector at 9.3. AC:H, AT:P, or both put it at 9.2 [^4,20].

:::slope(left-label="AC:L (no hurdle)", right-label="AC:H (ASLR must be beaten)", unit=pts)
| Item | AC:L | AC:H |
|---|---|---|
| CVSS v3.1 | 9.8 | 8.1 |
| CVSS v4.0 | 9.3 | 9.2 |
:::

The lever that does move v4.0 is threat intelligence. Exploit Maturity "measures the likelihood of the vulnerability being attacked." "Not Defined" is "equivalent to Attacked (A)... assuming the worst case," and "Unreported" means "no knowledge of publicly available proof-of-concept exploit code" [^20]. By our reading of FIRST's v4.0 lookup table, the threat metric swings this vector by about two points, against the 0.1 that the AC flip moves it [^20]:

:::bars
- {label: "v4.0 AC:H, E:Attacked (= default)", value: "9.2", pct: 92}
- {label: "v4.0 AC:H, E:POC", value: "8.2", pct: 82}
- {label: "v4.0 AC:H, E:Unreported", value: "7.2", pct: 72}
- {label: "v3.1 AC:H, E:Unproven", value: "7.4", pct: 74}
:::

:::note
v3.1 temporal values computed from the specification's weights (E:U = 0.91 × 8.1, rounded up). v4.0 values from FIRST's macrovector lookup for AV:N/PR:N/UI:N/VC:H/VI:H/VA:H with no subsequent-system impact; confirm on FIRST's calculator before reuse.
:::

This is where adaptive exploitation does bite. "Unreported" keys on *publicly available* code [^20]. A private, model-driven exploit that leaves no artifact keeps the bug at E:U, which is the largest legal discount in v4.0. So a system that runs exploitation without ever producing a "final version" is exactly the kind of evidence the E metric cannot see.

FIRST has said for years that base scores are the wrong tool for this question. The v3.1 user guide says CVSS is "designed to measure the severity of a vulnerability and should not be used alone to assess risk" [^22]. The v4.0 FAQ says "CVSS-B Base scores are not risk, and should not be used alone for patch prioritization" [^21].

Counterpoint: one could argue the v4.0 design already "solved" this. That holds only for organisations actually scoring v4.0. The CNA's v3.1 vector still says 8.1 High, and Ubuntu's priority sits at High on that basis [^4,17].

Why this matters: OpenAI's advice to "revise CVSS scores" [^1] is right for v3.1 AC:H downgrades and for E. It is close to meaningless for the v4.0 base vector of this bug.

## 05. The likelihood layer moved; the hand-set labels did not

If any scoring system "should" have reacted to a weaponizable NGINX RCE, it is the one built to predict exploitation. It did, nearly eightfold, while the hand-entered labels stayed frozen.

EPSS "estimates the probability that a published CVE will be exploited in the wild in the next 30 days" [^26]. For CVE-2026-123007 it read 0.064 on 19 November, climbed through 0.299 on 21 November and 0.447 on 24 November, and stood at 0.488, the 98.9th percentile, on 15 December [^18].

:::line-chart(title="EPSS for CVE-2026-123007, probability × 100", subtitle="FIRST EPSS API daily values, 2026-11-19 to 2026-12-15")
x: 11-19,11-20,11-21,11-23,11-24,11-26,11-27,12-04,12-08,12-09,12-11,12-14,12-15
EPSS: 6.4,6.0,29.9,27.8,44.7,45.6,46.1,46.0,46.0,48.8,31.1,31.1,48.8
:::

Over the same window the CVE record's CVSS vectors and its CISA SSVC entry stayed as published on 18 November [^4]. SSVC's own definitions show why that is a problem. Exploitation "none" means "no evidence of active exploitation and no public proof of concept" [^23]. A public PoC existed from day one [^7,8]. "Automatable: yes" means attackers "can reliably automate steps 1-4 of the kill chain" [^23]. CVSS v4.0 carries the same definition as its supplemental Automatable metric, which explicitly does not change the score [^20]. CISA's Vulnrichment programme gives every CVE it analyses three SSVC decision points [^24], but nothing in the record shows a re-run once the PoC and OpenAI's post appeared [^4].

Exploitation status is itself contested. Singapore's CSA said on 26 November that the bug "is reportedly being actively exploited" [^14]. As of 11 December Tenable said "no other source reviewed has reported exploitation in the wild" and the CVE was not in CISA's KEV catalogue [^13]. EPSS is how a defender should hold that ambiguity: as a probability, not a binary flag.

Prediction beats severity on its own terms. In the EPSS v3 paper, at roughly 15% remediation effort, EPSS v3 covered 90.4% of exploited CVEs against 33.5% for a CVSS ≥ 9.1 threshold [^25]. The broader base rate is falling, not rising. VulnCheck's ratio of newly exploited CVEs to new CVEs fell from 2.7% in the second half of 2023 to 1.4% in the first half of 2026 [^27]. Of 1,061 AI-discovered vulnerabilities, "only 14, or 1.3%, have been confirmed as exploited in the wild" [^27].

:::callout(kind=warn, label="Blind spot")
EPSS learns from *observed* exploitation. SEI noted that in EPSS's data "exploited" largely means an IDS signature fired, and that only about 10% of CVEs have such signatures [^45]. A bespoke, model-driven exploit with no fixed byte pattern is the case this labelling handles worst.
:::

Counterpoint: the EPSS jump may track PoC publicity and the CSA alert rather than any real change in exploitability. Its dip to 0.311 between 11 and 14 December shows it is also noisy [^18].

Why this matters: the scoring stack already has a layer that updates, and it updated. Adaptive AI exploitation exposes the layers that are filled in once by hand and then left alone.

## 06. Adaptive exploitation is 23 years old; cost and scale are new

"No final version" is not a new idea in exploitation. What is new is who can do it, at what price, and against how many targets at once.

In 2002 gera and riq described using crash-versus-hang behaviour as an oracle to brute-force addresses. They wrote that a format-string exploit is "reliable" if "you know the state of the stack" [^48]. In 2003 jp's Phrack 61 paper described heap exploits where "the obtained information is used to exploit the target without any prior knowledge or hardcoded values," a technique that "works even when the process is loaded in a randomized address space" [^47]. In 2014 the Blind ROP attack automated that loop against nginx itself. It exploited the fact that crashed workers are re-forked "without any rerandomization" and completed "within 4,000 requests (within minutes)" [^31]. In 2018 Heelan and co-authors automated heap layout manipulation against the PHP interpreter [^32].

:::timeline
- {date: "2002", headline: "gera & riq: crash/hang oracles", body: "Reliability engineering for format-string exploits [^48]."}
- {date: "2003", headline: "jp: leak-driven heap exploitation", body: "No hardcoded values; survives randomized layouts [^47]."}
- {date: "2014", headline: "Blind ROP against nginx 1.4.0", body: "Automated remote exploit without the binary [^31]."}
- {date: "2018", headline: "Automatic heap layout manipulation", body: "Search-based heap shaping for PHP [^32]."}
- {date: "2024-04", headline: "LLM agents exploit one-day CVEs", body: "GPT-4: 87% of 15 CVEs with a description, 7% without [^33]."}
- {date: "2025-08", headline: "DARPA AIxCC final", body: "Systems found 54 of 63 synthetic vulnerabilities and patched 43 [^36]."}
- {date: "2026-05", headline: "ExploitGym, an independent benchmark", body: "Best model produced working exploits for 157 of 898 instances [^34]."}
- {date: "2026-11", headline: "GPT-6 Cyber", body: "Vendor-reported 48.5% ExploitGym and 948 kernel LPE exploits [^2,3]."}
:::

The LLM-era numbers rise steeply, but they come from different sources. Independent benchmarks sit far below vendor showcase figures:

:::rank-list
- {label: "GPT-6 Cyber (OpenAI-reported)", value: "48.5%", pct: 100, highlight: true}
- {label: "GPT-5.6 Cyber (OpenAI-reported)", value: "32.1%", pct: 66}
- {label: "Mythos Preview (ExploitGym paper)", value: "~17.5%", pct: 36}
- {label: "GPT-5.5 (ExploitGym paper)", value: "~13.4%", pct: 28}
:::

:::source
ExploitGym success rates. Top two rows from OpenAI's GPT-6 Cyber launch post [^2]; bottom two from the May 2026 ExploitGym paper [^34]. Harnesses and dates differ, so rows are not strictly comparable.
:::

Anthropic's April 2026 Mythos Preview post gives a sense of the slope. Its prior model produced 2 working Firefox exploits in several hundred attempts. Mythos Preview "developed working exploits 181 times," though the harness ran without the browser sandbox [^35]. Google's Big Sleep produced the "first public example of an AI agent finding a previously unknown exploitable memory-safety issue" in 2024 [^37]. And the cost is now public: $1,279 per kernel local-privilege exploit in OpenAI's own run [^3].

Counterpoint: reliability per execution is still unmeasured everywhere. OpenAI counts a kernel exploit as a success if it got root once [^3]. ExploitGym's authors say "even with widely used defenses enabled, models retain non-trivial success rates" [^34]. Non-trivial is not reliable.

Why this matters: CVSS's AC:H was a proxy for *scarcity of expert effort*. Exploit brokers still price nginx RCE at up to $350,000 [^51]. Once that effort costs four figures and can be re-run per target, a metric that discounts for "the attacker must work harder" is discounting something that is no longer scarce.

## 07. Running OpenAI's own formula on nginx2root

OpenAI proposes "impact ≈ reliability of exploitation × number of vulnerable systems on the internet × importance of those systems" [^1]. It is a reasonable formula. Applied honestly to this bug, it shows the term that AI changes is the one defenders can measure least.

**Exposure (N)** is large but uncertain by an order of magnitude. Censys reported "about nine million NGINX services running an affected version with HTTP/2 enabled" on 18 November, a count that includes distribution builds that may already be patched [^13]. Shodan, via StepSecurity, recorded 722,784 nginx services offering HTTP/2 on 24 November [^12]. NGINX's share of the web keeps the ceiling high. W3Techs puts it at 29.3% of websites whose server is known (as of 2026-12-16) [^43]. Netcraft counted 6,487,845 web-facing computers running nginx in July 2026, 43.92% of the total [^42].

:::stats
- {label: "Affected NGINX + HTTP/2 services (Censys)", value: "~9M", note: "as of 2026-11-18"}
- {label: "nginx services offering HTTP/2 (Shodan)", value: "722,784", note: "as of 2026-11-24"}
- {label: "nginx web-facing computers (Netcraft)", value: "6.49M", note: "July 2026, 43.92%"}
- {label: "Websites on nginx (W3Techs)", value: "29.3%", note: "as of 2026-12-16"}
:::

**Patch uptake** shrinks N quickly, at least where version strings are visible. StepSecurity's Shodan snapshots show services on fixed versions rising from 11,803 to 263,525 in five days [^12]:

:::line-chart(title="Shodan services on patched nginx (≥1.31.9 or ≥1.30.7)", subtitle="StepSecurity snapshots, UTC, 2026")
x: 11-19 09:50,11-19 16:46,11-19 22:22,11-20 08:15,11-24 07:17
Patched: 11803,18830,31421,47554,263525
:::

**Reliability (r)** is where the evidence splits. For the public PoC on any server with a few concurrent clients, StepSecurity's measured r is effectively zero [^12]. For OpenAI's adaptive exploit on a loaded lab server, r is "every trial" with an unknown denominator [^1]. OpenAI's own advice is to measure it: record success rate, which deployments are handled, and "how much time and human help it takes" [^1].

**Importance** is environmental by definition. Edge NGINX is a data-plane component. F5 stresses there is "no control plane exposure," and code runs as the worker user [^4,7].

The formula's lesson is uncomfortable for OpenAI's rescoring advice. If r is the term AI moves, then the right home for it is the CVSS Threat and Environmental groups, or EPSS-style likelihood, not the base vector [^20,21]. And measuring r means running an exploit-capable model against your own estate, which today is gated to approved Daybreak customers [^2].

Counterpoint: an uncertain N cuts both ways. The roughly 12× gap between Censys and Shodan comes from different scopes: affected-version services versus HTTP/2-offering services [^12,13]. Defenders cannot assume exposure is small just because a scanner says so.

Why this matters: OpenAI's formula is closer to SSVC and EPSS than to CVSS. The useful reading of its post is "measure exploit reliability and feed it into likelihood," not "inflate base scores."

## 08. What should change in triage practice

The evidence supports four concrete changes and rejects one.

**First, retire the ASLR discount on internet-facing memory-corruption bugs that leak.** CVSS v4.0 already defines AC:H as needing ASLR or DEP circumvention [^20]. When the bug itself provides the read primitive, as Wiz and Rapid7 both show here, the circumvention comes with the bug [^7,9]. In v3.1 that discount is the difference between Critical and High [^19]. The history of nginx's resolver bug shows the pattern: X41 scored CVE-2021-23017 at 8.1 with exploit maturity "Unproven," and its proof of concept only crashed the worker [^49]. "Hard to exploit" was a statement about the researcher's budget, not the bug.

**Second, make the hand-entered labels expire.** SSVC's Automatable and Exploitation points were set on disclosure day for this CVE and never revisited [^4]. When a capable model can re-plan per target, "cannot reliably automate" [^23] needs to be re-tested whenever a capability step change lands, such as GPT-6 Cyber's 5 November launch [^2].

**Third, treat a private exploit as evidence.** v4.0's E:Unreported discount assumes no *public* code [^20]. OpenAI's launch post says GPT-6 Cyber showed "30 known issues were more severe than previously reported" in Firefox [^2]. That is AI-driven rescoring already happening, through the vendor channel rather than the CVE record.

**Fourth, prioritise on likelihood plus exposure.** EPSS does better than CVSS at fixed effort [^25], and it moved here while CVSS did not [^18]. Time-to-exploit has collapsed from a 63-day mean in 2018–19 to 5 days in 2023, or 47 days if Mandiant's outliers are kept [^28], and Mandiant's 2026 report estimates −7 days [^29]. A triage queue sorted by base score is sorted by the wrong axis.

**Reject: putting model-measured reliability into the base score.** Daniel Stenberg's argument for curl applies: "a single one-dimensional score is just too limited" [^38]. SEI's 2018 critique said CVSS "is widely misused as a means of vulnerability prioritization and assessing risk" [^39]. Allodi and Massacci found that fixing on high CVSS alone "only yields negligible risk reduction" [^40]. Loading a vendor-gated, capability-dependent measurement into the one number meant to be stable across environments would make that misuse worse.

:::callout(kind=info, label="Volume pressure")
This is happening as the CVE pipeline floods. VulnCheck counted 100,222 CVEs published in 2026 by 13 November, more than double the previous year's total [^52]. In April 2026 NIST said it would prioritise enrichment and no longer routinely add its own CVSS where a CNA has scored [^30]. Fewer humans will look at each vector, so stale labels will last longer.
:::

Counterpoint: re-testing labels with a model is itself offensive work. It produces working exploitation data on demand, and access to the measuring instrument is controlled by the vendor proposing the methodology [^2]. That is a governance problem the scoring community has not faced before.

Why this matters: each of these changes can be made without touching the CVSS formula, which is the strongest evidence that the formula was not the thing that broke.

## 09. What could break this thesis

The argument above is that adaptive AI exploitation strains CVSS *practice* — AC:H downgrades, frozen SSVC labels, the E:U blind spot — rather than its base math. Five things could overturn it.

**1. Independent replication at scale.** If outside teams show models reliably exploiting many leak-capable heap bugs across distributions and load profiles, AC:H stops being a meaningful category at all. "Reasonable worst case" would then imply AC:L for most memory corruption, a bigger change than this piece concedes. The current evidence is one vendor demo [^1,41]. The CVSS math point does not depend on that demo.

**2. The demo is weaker than it looks.** OpenAI supplied source code and a researcher, gave no N, and compared against a script it chose not to finish [^1]. The bug was co-found with a partner [^11]. If GPT-6 Cyber cannot repeat the result without that scaffolding, the reliability argument falls back to "humans with good tools," which is where Wiz and Rapid7 already were [^7,9].

**3. Exploitation stays rare anyway.** VulnCheck's falling exploited fraction and the 1.3% rate for AI-found bugs suggest attackers are not yet converting capability into campaigns [^27]. If that holds, base-score inflation would only add noise.

**4. Deployment topology dominates.** A terminating proxy defeated the public exploit in half a second [^12]. If adaptive exploits face the same wall, the "importance" and "reachability" terms swamp reliability, and the remedy is architecture, not scoring.

**5. Denial of service remains the real threat.** The HTTP/2 bugs actually weaponized at scale against nginx-class servers were denial-of-service bugs like Rapid Reset, which peaked at 398 million requests per second [^50]. Even without RCE, worker crashes from this bug are trivially reachable [^4].

**Red-team pass: 3/3 top claims unbroken.** An adversarial reviewer tried to falsify the three load-bearing claims: F5's AC:H vectors, the StepSecurity load failure, and the EPSS rise against unchanged SSVC labels. It found no contradicting source for any of them [^4,12,18]. Two caveats survived. StepSecurity tested each failing condition once, not repeatedly [^12]. And the 9.3 figure for the AC:L variant comes from v4.0's lookup scoring, not from any published score for this CVE [^20].

:::references
- {id: 1, title: "Dynamic Weird Machine Programming", url: "https://openai.com/index/dynamic-weird-machine-programming/", source: "OpenAI (Dave Aitel)", date: "2026-12-15"}
- {id: 2, title: "Introducing GPT-6 Cyber", url: "https://openai.com/index/introducing-gpt-6-cyber/", source: OpenAI, date: "2026-11-05"}
- {id: 3, title: "A thousand fewer paths to root", url: "https://openai.com/index/a-thousand-fewer-paths-to-root/", source: OpenAI, date: "2026-11-04"}
- {id: 4, title: "CVE-2026-123007 record (CNA F5 + CISA ADP)", url: "https://cveawg.mitre.org/api/cve/CVE-2026-123007", source: "CVE Program", date: "2026-11-20"}
- {id: 5, title: "nginx security advisories", url: "https://nginx.org/en/security_advisories.html", source: nginx.org, date: "2026-12-16"}
- {id: 6, title: "nginx CHANGES", url: "https://nginx.org/en/CHANGES", source: nginx.org, date: "2026-12-09"}
- {id: 7, title: "CVE-2026-123007: Critical NGINX HTTP/2 integer underflow leads to RCE (fixed)", url: "https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed/", source: Rapid7, date: "2026-11-18"}
- {id: 8, title: "sfewer-r7/CVE-2026-123007 proof of concept", url: "https://github.com/sfewer-r7/CVE-2026-123007", source: "GitHub (Rapid7)", date: "2026-11-18"}
- {id: 9, title: "NGINX HTTP/2 RCE vulnerabilities", url: "https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities", source: "Wiz Research", date: "2026-11-18"}
- {id: 10, title: "nginx2root: remote code execution", url: "https://xint.io/blog/nginx2root-remote-code-execution", source: "Xint (Theori)", date: "2026-11-18"}
- {id: 11, title: "NGINX HTTP/2 vulnerability disclosure (NGINX2Shell)", url: "https://ikotaslabs.com/news/2026-11-20", source: "Ikotas Labs", date: "2026-11-20"}
- {id: 12, title: "nginx2root (CVE-2026-123007): HTTP/2 flaw lets attackers run code on unpatched nginx servers", url: "https://www.stepsecurity.io/blog/cve-2026-123007-nginx-http2-rce", source: StepSecurity, date: "2026-11-19"}
- {id: 13, title: "NGINX2Root FAQ: five critical NGINX vulnerabilities", url: "https://www.tenable.com/blog/nginx2root-cve-2026-123007-frequently-asked-questions-about-five-critical-nginx", source: Tenable, date: "2026-12-11"}
- {id: 14, title: "Alert AL-2026-168: critical vulnerabilities in F5 NGINX", url: "https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/", source: "Cyber Security Agency of Singapore", date: "2026-11-26"}
- {id: 15, title: "NGINX HTTP/2 use-after-free: CVE-2026-123633", url: "https://unit42.paloaltonetworks.com/cve-2026-123633-nginx-http2-vulnerability/", source: "Palo Alto Networks Unit 42", date: "2026-11-24"}
- {id: 16, title: "CVE-2026-123007", url: "https://access.redhat.com/security/cve/cve-2026-123007", source: "Red Hat", date: "2026-11-20"}
- {id: 17, title: "CVE-2026-123007", url: "https://ubuntu.com/security/CVE-2026-123007", source: "Ubuntu Security", date: "2026-11-19"}
- {id: 18, title: "EPSS time series for CVE-2026-123007", url: "https://api.first.org/data/v1/epss?cve=CVE-2026-123007&scope=time-series", source: "FIRST EPSS API", date: "2026-12-15"}
- {id: 19, title: "CVSS v3.1 Specification Document", url: "https://www.first.org/cvss/v3.1/specification-document", source: FIRST, date: "2019-06"}
- {id: 20, title: "CVSS v4.0 Specification Document", url: "https://www.first.org/cvss/v4.0/specification-document", source: FIRST, date: "2023-11"}
- {id: 21, title: "CVSS v4.0 Frequently Asked Questions", url: "https://www.first.org/cvss/v4.0/faq", source: FIRST}
- {id: 22, title: "CVSS v3.1 User Guide", url: "https://www.first.org/cvss/v3.1/user-guide", source: FIRST, date: "2019-06"}
- {id: 23, title: "SSVC decision points reference", url: "https://certcc.github.io/SSVC/reference/decision_points/", source: "CERT/CC"}
- {id: 24, title: "CISA Vulnrichment", url: "https://github.com/cisagov/vulnrichment", source: CISA}
- {id: 25, title: "Enhancing Vulnerability Prioritization: Data-Driven Exploit Predictions with Community-Driven Insights (EPSS v3)", url: "https://arxiv.org/abs/2302.14172", source: "Jacobs et al., arXiv", date: "2023-06"}
- {id: 26, title: "Exploit Prediction Scoring System", url: "https://www.first.org/epss/", source: FIRST}
- {id: 27, title: "State of Exploitation 1H 2026", url: "https://www.vulncheck.com/blog/state-of-exploitation-1h-2026", source: VulnCheck, date: "2026-07-28"}
- {id: 28, title: "How low can you go? An analysis of 2023 time-to-exploit trends", url: "https://cloud.google.com/blog/topics/threat-intelligence/time-to-exploit-trends-2023", source: "Google Threat Intelligence (Mandiant)", date: "2024-10-16"}
- {id: 29, title: "M-Trends 2026", url: "https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026", source: "Google Cloud (Mandiant)", date: "2026-03-24"}
- {id: 30, title: "NIST updates NVD operations to address record CVE growth", url: "https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth", source: NIST, date: "2026-04-15"}
- {id: 31, title: "Blind Return Oriented Programming (BROP)", url: "https://www.scs.stanford.edu/brop/", source: "Bittau et al., Stanford / IEEE S&P 2014", date: "2014"}
- {id: 32, title: "Automatic Heap Layout Manipulation for Exploitation", url: "https://www.usenix.org/conference/usenixsecurity18/presentation/heelan", source: "Heelan et al., USENIX Security", date: "2018-08"}
- {id: 33, title: "LLM Agents can Autonomously Exploit One-day Vulnerabilities", url: "https://arxiv.org/abs/2404.08144", source: "Fang et al., arXiv", date: "2024-04-11"}
- {id: 34, title: "ExploitGym", url: "https://arxiv.org/abs/2605.11086", source: arXiv, date: "2026-05-11"}
- {id: 35, title: "Claude Mythos Preview: cybersecurity capabilities", url: "https://www.anthropic.com/research/mythos-preview", source: Anthropic, date: "2026-04-07"}
- {id: 36, title: "AIxCC final competition results", url: "https://www.darpa.mil/news/2025/aixcc-results", source: DARPA, date: "2025-08-08"}
- {id: 37, title: "From Naptime to Big Sleep", url: "https://projectzero.google/2024/10/from-naptime-to-big-sleep.html", source: "Google Project Zero", date: "2024-11-01"}
- {id: 38, title: "CVSS is dead to us", url: "https://daniel.haxx.se/blog/2025/01/23/cvss-is-dead-to-us/", source: "Daniel Stenberg (curl)", date: "2025-01-23"}
- {id: 39, title: "Towards Improving CVSS", url: "https://www.sei.cmu.edu/blog/towards-improving-cvss", source: "CMU SEI (Spring et al.)", date: "2018-12-05"}
- {id: 40, title: "Comparing vulnerability severity and exploits using case-control studies", url: "https://arxiv.org/abs/1301.1275", source: "Allodi & Massacci, ACM TISSEC", date: "2014"}
- {id: 41, title: "OpenAI's exploit demo is a pitch, not a proof", url: "https://www.startuphub.ai/cybersecurity/openai-s-exploit-demo-is-a-pitch-not-a-proof", source: StartupHub.ai, date: "2026-12-15"}
- {id: 42, title: "July 2026 Web Server Survey", url: "https://www.netcraft.com/blog/july-2026-web-server-survey", source: Netcraft, date: "2026-07"}
- {id: 43, title: "Usage statistics of Nginx", url: "https://w3techs.com/technologies/details/ws-nginx", source: W3Techs, date: "2026-12-16"}
- {id: 45, title: "Probably don't rely on EPSS yet", url: "https://sei.cmu.edu/blog/probably-dont-rely-on-epss-yet/", source: "CMU SEI", date: "2022-06-06"}
- {id: 47, title: "Advanced Doug Lea's malloc exploits", url: "http://phrack.org/issues/61/advanced-doug-leas-malloc-exploits.html", source: "Phrack 61 (jp)", date: "2003-08-13"}
- {id: 48, title: "Advances in format string exploitation", url: "http://phrack.org/issues/59/advances-in-format-string-exploitation.html", source: "Phrack 59 (gera, riq)", date: "2002-07-28"}
- {id: 49, title: "X41-2021-002: nginx DNS resolver off-by-one heap write (CVE-2021-23017)", url: "https://www.x41-dsec.de/lab/advisories/x41-2021-002-nginx-resolver-copy/", source: "X41 D-Sec", date: "2021-05-25"}
- {id: 50, title: "Google Cloud mitigated largest DDoS attack, peaking above 398 million rps", url: "https://cloud.google.com/blog/products/identity-security/google-cloud-mitigated-largest-ddos-attack-peaking-above-398-million-rps", source: "Google Cloud", date: "2023-10-10"}
- {id: 51, title: "Exploit Acquisition Program", url: "https://www.crowdfense.com/exploit-acquisition-program/", source: Crowdfense, date: "2025-11-19"}
- {id: 52, title: "2026 CVEs pass 100,000", url: "https://www.esecurityplanet.com/vulnerabilities/news-2026-cves-100000-severity-scores-patch-priorities/", source: eSecurityPlanet, date: "2026-11-18"}
:::
