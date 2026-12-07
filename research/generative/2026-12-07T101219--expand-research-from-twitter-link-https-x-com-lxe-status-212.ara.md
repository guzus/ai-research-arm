---
eyebrow: REPORT · AGENT INFRASTRUCTURE
title: "705 sandbox companies, 728 rows, 34 to 104 providers: what a list of agent sandboxes actually measures"
deck: A tweet counts every company that sells somewhere for an AI agent to run code. The count depends on the inclusion rule, and says less about the market than the isolation, the price per idle hour and a few funding rounds do.
lede: |
  On November 15, 2026 the engineer Aleksey Smolenchuk (@lxe) posted a roster of dozens of agent-sandbox providers and quoted his own earlier tweet, "I've compiled a list of all 705 sandbox companies," pointing at a comparison page on his employer's site, orble.tech.[^1] That page now shows 728 rows.[^2] Two other directories with stricter admission rules hold roughly 34 and 104.[^3][^35] This article asks what the number means, whether the category is a real market or a feature, and where the money, the isolation technology and the security record say it is going.
domain: infra
stats:
  - {label: Rows on Orble's page, value: "728", note: "as of 2026-12-07; the tweet said 705"}
  - {label: Rows with VM isolation, value: "276", note: "about 38% of the page"}
  - {label: Stricter directories, value: "34 / 104", note: "awesome-ai-sandboxes vs AI Sandbox Hunt"}
  - {label: E2B cumulative launches, value: "3B", note: "Dealroom, 2026-11-23"}
---

## 01. The tweet makes a count claim that no one can audit from the tweet

The seed is two posts nine minutes apart. At 03:32 UTC on 2026-11-15 @lxe wrote that he had compiled "all 705 sandbox companies" and linked orble.tech/sandboxes; at 03:41 he posted a long-form alphabetical roster beginning with orble.tech itself, then Agent 37 and Agent Computer, and including AWS Bedrock AgentCore, Baseten Sandboxes, Cloudflare Sandboxes, Daytona, Docker Sandboxes, E2B, exe.dev, Fly.io Sprites, Modal Sandboxes, Vercel Sandbox and Zode, closing with "and more!"[^1] The roster post had 2,745 views and 28 bookmarks when we read it through a public mirror of the tweet data, because the authenticated X client in this run had no account configured.[^1] The author's bio lists work at Pocket Model and orble.tech, so the list is published by a vendor that appears in it.[^1]

The first thing to establish is what the number is. Orble's page, read on 2026-12-07, shows "All 728" and says prices were checked on 26 November 2026 and normalized to 2 vCPU and 4 GiB where a comparable configuration exists.[^2] A page that moved from 705 to 728 could have added 23 companies, split some, or re-counted; the page does not say which, so the difference is not evidence of growth.[^2] Both category and isolation filters add back to 728, so the page is internally consistent.[^2]

:::stats
- {label: Core, value: "221", note: "30% of rows"}
- {label: Runtime / SDK, value: "147"}
- {label: Local, value: "117"}
- {label: Platform feature, value: "96"}
- {label: Browser infra + computer-use desktop, value: "93", note: "49 + 44"}
- {label: Unified API + dev environment + GPU, value: "54", note: "32 + 19 + 3"}
:::

:::source
Orble, "Agent sandboxes, compared," category filter counts, read 2026-12-07.[^2] "Core" share is ARA arithmetic: 221 / 728 = 30.4%.
:::

The category split is the real finding. Only 221 of the 728 rows, about 30%, are filed as "Core," the category a reader means by "a company that sells a sandbox."[^2] The remainder are SDKs and runtimes (147), local tools (117), features inside larger platforms (96), browser or desktop automation (93 combined) and unified APIs, development environments and GPU offerings.[^2] The page's own visible text does not define "Core," "Runtime / SDK," "Local" or "Platform feature," so a reader cannot tell whether a row is a business, a repository or a checkbox on a hyperscaler's console.[^2]

A stricter list gives a different order of magnitude. The "awesome-ai-sandboxes" repository admits only providers that offer sandboxes as a service, accepts claims only from official sources, rejects blogs and tweets, and lists roughly 34 providers by our heading count (12 open source, 22 closed source).[^3] That is about 21 times fewer than Orble's page, an ARA ratio with a loose denominator.[^3] The count is sensitive to the rule: AI Sandbox Hunt, an independent directory with no stated inclusion rules, rated 104 "agent sandboxes, dev boxes and agent machines" as verified on 2026-11-30, about seven times fewer than Orble, and it says vendors cannot pay for a listing.[^35] The defensible statement is therefore a range, 34 to 104 depending on what counts, against 728 for the widest net.[^3][^35]

:::callout(kind=info, label="Direct answer")
- **The 705 (now 728) is a directory count, not a market count.** About 30% of rows are filed as core sandbox vendors; stricter directories hold 34 and 104.[^2][^3][^35]
- **The category is real, and the money is concentrated.** Modal says it passed $1B in annualized revenue with nearly a third from Sandboxes; E2B reports a $120M run rate.[^4][^5]
- **Isolation is converging on VMs, with real dissent.** 276 rows claim VM isolation, 146 containers and 21 gVisor.[^2]
- **A sandbox is a floor, not a guarantee.** 2026 escapes went through allowlisted proxies and files that host tools later executed.[^6][^7]
- **Price differences are mostly about idle time**, not the hourly rate.[^8][^9]
:::

## 02. The isolation layer is converging on microVMs, but a third of the page does not say

The thesis for this section: what separates the companies is the isolation primitive, and the list shows the industry splitting into three designs rather than ranking them.[^10] Orble's isolation filter counts 276 rows as VM, 215 as Unknown, 146 as Container, 27 as Process, 27 as Browser, 21 as gVisor, 13 as WebAssembly and 3 as V8 isolate.[^2] VM-isolated rows are about 38% of the page, the largest single group, and "Unknown" at about 30% is nearly as large, which means the page could not or did not classify a third of the market.[^2]

:::donut(center-label="728 rows")
- {label: VM, value: 37.9}
- {label: Unknown, value: 29.5}
- {label: Container, value: 20.1}
- {label: Process, value: 3.7}
- {label: Browser, value: 3.7}
- {label: gVisor, value: 2.9}
- {label: WebAssembly, value: 1.8}
- {label: V8 isolate, value: 0.4}
:::

:::source
Orble isolation filter counts (276, 215, 146, 27, 27, 21, 13 and 3 of 728 rows), shown as percent of rows; read 2026-12-07.[^2]
:::

The technical reasons for the lean toward VMs are documented by the primitives' own authors. Firecracker, the microVM monitor AWS built for Lambda and Fargate, deliberately omits "unnecessary devices and guest-facing functionality" and says multi-tenant safety "depends on a well configured Linux host operating system."[^11] Its specification states a guest reaches user-space init in 125 ms or less and the monitor's thread overhead is at most 5 MiB, measured on a minimal configuration that excludes application start-up.[^12] gVisor makes the opposite trade: its Sentry application kernel "does not pass system calls through to the host kernel," at "the price of reduced application compatibility and higher per-system call overhead."[^13] Its security guide adds that it offers no protection against hardware side channels.[^14]

Containers sit on a third branch. Docker argued on 2026-04-16 that containers are insufficient for agents because a coding agent "routinely" builds and runs its own containers, which forces Docker-in-Docker and "elevated privileges that undermine the isolation you set up in the first place."[^15] Docker's answer was a microVM per session with a private Docker daemon, built on a custom monitor because Firecracker "has no native support for macOS or Windows."[^15]

The vendor map follows from those trade-offs. Upstash's September 2026 comparison lists E2B, Vercel Sandbox, Fly Sprites, Cloudflare, Blaxel and Tensorlake on microVMs, Modal on gVisor, Beam on gVisor plus runc, and Daytona on containers by default with VM classes available; it describes "three designs, not a ranking."[^10] Fly.io's guide, published the same month, groups the same vendors by what survives idle time and by egress control, and says most bad picks come from "buying one shape when the agent needed another."[^16]

:::kv
- {term: Firecracker guest boot (spec), def: "≤ 125 ms to /sbin/init, minimal config"}
- {term: Firecracker VMM overhead (spec), def: "≤ 5 MiB per microVM, threads only"}
- {term: gVisor trade-off, def: "no host syscall passthrough; higher per-call overhead"}
- {term: Docker's objection to containers, def: "agents build containers, needing elevated privileges"}
:::

Two cautions apply. Cold-start numbers across vendors are "not like for like" and, in Upstash's comparison, only the author's own product was measured by the authors, so we do not rank vendors on boot time.[^10] And Firecracker's own snapshot documentation says resuming more than one microVM from the same snapshot is "insecure" without extra work, because identifiers and cached random values are replicated; "fork" features advertised by some vendors therefore carry a documented caveat that the list rows do not show.[^17]

Why this matters: when 215 rows say "Unknown," buyers are choosing among products whose isolation they cannot inspect, which is exactly the property they are paying for.[^2]

## 03. The price gap is mostly an idle-time gap

The thesis: list rates differ by a factor of about nine per vCPU-hour, but the number that determines a bill is what the vendor charges while the agent waits on a model.[^8][^9] Fly.io's guide argues per-session billing "punishes an agent that waits on a model for hours," and the pricing pages split cleanly on that axis.[^16]

Using the vendors' own pages, read 2026-12-07: E2B charges $0.000014 per vCPU-second and $0.0000045 per GiB-second, which is $0.0504 and $0.0162 per hour; Daytona's page lists the same two rates.[^18][^19] AWS Fargate's worked example uses $0.000011244 per vCPU-second and $0.000001235 per GB-second, about $0.0405 and $0.0044 per hour.[^20] On those inputs E2B's CPU rate is about 1.25 times Fargate's and its memory rate about 3.6 times, an ARA calculation that ignores E2B's plan fees.[^18][^20]

:::rank-list
- {label: "AWS AgentCore Runtime (x86, consumption)", value: "$0.1505", pct: 100}
- {label: "Vercel Sandbox (active CPU)", value: "$0.128", pct: 85}
- {label: "Cloudflare Containers / Sandbox", value: "$0.072", pct: 48}
- {label: "Modal Sandboxes (per vCPU, 1 core = 2 vCPU)", value: "$0.071", pct: 47}
- {label: "E2B and Daytona", value: "$0.0504", pct: 33, highlight: true}
- {label: "AWS Fargate (reference)", value: "$0.0405", pct: 27}
- {label: "Fly.io Sprites", value: "$0.0385", pct: 26}
- {label: "Northflank", value: "$0.01667", pct: 11}
:::

:::source
USD per vCPU-hour, vendor pricing pages read 2026-12-07; Northflank from its own pricing page.[^8][^18][^19][^20][^21][^22][^23][^9][^25] Fargate hourly rate is the per-second example rate times 3,600. Active-CPU and provisioned-CPU billing are not equivalent.
:::

AgentCore Runtime is the high end: $0.1505 per vCPU-hour and $0.0199 per GB-hour on x86 consumption pricing, about 3.7 times Fargate per vCPU, but it bills real CPU use and states "CPU scales to zero during I/O wait," with idle memory reclaimed after 120 seconds.[^8] Vercel charges active CPU only, at $0.128 per hour, while provisioned memory at $0.0212 per GB-hour keeps accruing while idle; its own worked examples assume 10% CPU utilization, "reflecting time spent waiting for LLM calls," and applying its rates to a 2 vCPU / 4 GB sandbox gives an ARA estimate of about $0.34 an hour at 100% CPU and $0.11 at 10%.[^21] Fly's Sprites bill only while running, with "warm and cold Sprites" incurring no compute fees.[^9] Modal bills Sandboxes at three times its function rates, and its FAQ says containers stay alive, and billed, for 60 seconds after the last input by default, though that entry is written about containers generally and does not name Sandboxes.[^22]

The cheapest rate on the chart is not necessarily the cheapest agent. Northflank's $0.01667 is a list price for always-on services and the page does not describe paused billing or a dedicated sandbox product.[^25] A mostly idle agent on a wall-clock provider and a busy agent on an active-CPU provider will rank in opposite orders to the chart.[^21][^18]

Orble's own table adds a caution. Its methodology normalizes to 2 vCPU and 4 GiB, and its AgentCore row ($0.2168 an hour) does not match what AWS's page implies at full utilization (about $0.38 for 2 vCPU and 4 GB).[^2][^8] That does not show Orble is wrong, since AgentCore bills consumption rather than allocation, but it shows a normalized price is a modeling choice, not a quote.[^2][^8]

:::callout(kind=warn, label="Source caveat")
The Upstash and Fly.io comparisons are published by vendors that sell in the category (Upstash Box and Fly Sprites), and Orble's page is published by a vendor listed on it.[^1][^10][^16] Vendor pricing pages are primary for price; the comparisons are used here only for classification and for cold-start and snapshot context.
:::

Why this matters: the markup over general-purpose compute is modest at the center of the market (E2B's CPU at 1.25 times Fargate), so the business is not resale of cycles; it is sold start-up speed, state handling and operational surface.[^18][^20]

## 04. The money is concentrated in a handful of companies, and the growth is in usage

The thesis: venture and revenue figures are real, but they describe a few companies, not 728 rows.[^4][^5] Modal's May 21, 2026 Series C raised $355M at a $4.65B post-money valuation, with annualized revenue "surpassing $300 million," Sandboxes at "more than a third of our revenue" and "over 1 billion sandboxes" launched.[^26] On October 14, 2026 Modal announced a $750M Series D at a $15.75B post-money valuation led by Accel, passing "$1B in annualized run rate," and called Sandboxes "a $300M run rate product just on its own" with close to 3 billion sandboxes started; SiliconANGLE's report of the round describes nearly a third of revenue as coming from Sandboxes and a test of 1 million concurrent containers.[^34][^4]

:::slope(left-label="May 2026", right-label="Oct 2026", unit="$B")
| Item | May 2026 | Oct 2026 |
|------|----------|----------|
| Modal valuation | 4.65 | 15.75 |
| Modal annualized revenue | 0.3 | 1.0 |
:::

:::source
Modal Series C announcement (2026-05-21) and SiliconANGLE (2026-10-14). Revenue figures are company-reported run rates ("surpassing $300M," "over $1B"), plotted at their floors.[^26][^4]
:::

The two statements are consistent with a Sandboxes line that grew in absolute terms while shrinking slightly as a share of a faster-growing parent: "more than a third" of about $300M is above $100M, and Modal's later post states the Sandboxes run rate as $300M, both company statements and neither audited.[^26][^34]

E2B, the open-source-first specialist, is the cleaner pure-play. It announced a $21M Series A led by Insight Partners on July 28, 2025, citing "88% of the Fortune 100" signed up and "hundreds of millions of sandbox sessions."[^27] Dealroom reported on November 23, 2026 that E2B had crossed 3 billion cumulative launches, from 1 billion in June and 2 billion in October, with a $120M annualized run rate disclosed in October, up 15 times from $8M a year earlier, and 94 of the Fortune 100 signed up.[^5] The same item cautions that launch counts "reflect usage rather than durable paid demand" and that the market is getting crowded.[^5]

:::bar-chart(title="E2B cumulative sandbox launches", subtitle="Dealroom, as of 2026-11-23", orientation=vertical, value-suffix=B)
categories: June 2026, Oct 2026, Nov 2026
Launches: 1, 2, 3
:::

Vercel's Sandbox reached general availability on January 30, 2026, on Firecracker microVMs, billing active CPU time only.[^36] Other pieces of the structure are visible. Daytona reportedly raised a $60M Series B at a $1B valuation led by FirstMark on October 20, 2026, according to an aggregator's summary of a Fortune report that we could not confirm from the company's own page.[^28] exe.dev, a vendor of persistent KVM virtual machines on rented bare metal, announced a Series A in April 2026 bringing its total to $35M.[^29] On the strategic side, OpenAI agreed in June 2026 to acquire Ona (formerly Gitpod), with the team joining Codex, and Baseten acquired the microVM sandbox startup Blaxel in September.[^30][^31]

:::timeline
- {date: 2025-07-28, headline: "E2B Series A, $21M", body: "Insight Partners; 88% of Fortune 100 signed up."}
- {date: 2026-01-30, headline: "Vercel Sandbox GA", body: "Firecracker microVMs, active-CPU billing."}
- {date: 2026-04-16, headline: "Docker's microVM architecture post", body: "Argues containers are insufficient for agents."}
- {date: 2026-05-21, headline: "Modal Series C", body: "$355M at $4.65B; Sandboxes over a third of revenue."}
- {date: 2026-06-11, headline: "OpenAI to acquire Ona", body: "Team joins Codex; terms undisclosed."}
- {date: 2026-10-14, headline: "Modal Series D", body: "$750M at $15.75B; run rate over $1B."}
- {date: 2026-11-15, headline: "The 705-companies tweet", body: "Orble page later shows 728 rows."}
- {date: 2026-11-23, headline: "E2B passes 3B launches", body: "$120M run rate reported."}
:::

Why this matters: the evidence supports a category with at least two scaled businesses (Modal and E2B), a hyperscaler entry (AgentCore) and strategic buyers, which is a very different claim from "700 companies."[^4][^5][^8][^30]

## 05. Demand comes from two different jobs, and the products are drifting toward the second

The thesis: "sandbox" covers a short-lived code runner and a persistent computer, and vendors are repositioning toward the latter.[^16] Fly.io's guide describes isolated code runners that discard state, persistent computers whose disk survives between sessions and control planes, and recommends a persistent computer for coding agents working across turns.[^16] Fly says of its own product that Sprites are "full Linux computers designed for agents, not sandboxes," with their own disk, checkpoints in about a second and sleep when idle.[^9] exe.dev draws the same line, saying Codespaces and Fly Machines stop when idle and task-bound sandboxes disappear when work ends while its VMs "aren't paused when idle and disks aren't wiped."[^29]

The demand for isolation itself is documented first-party. Anthropic's Claude Code engineering post, dated October 20, 2025, says sandboxing "safely reduces permission prompts by 84%" in internal usage, argues filesystem and network isolation are both required and open-sourced its sandbox runtime.[^32] That framing, approval fatigue rather than a one-off breakout, is a demand driver that does not depend on any vendor.[^32]

The pricing split of Section 03 follows from this shift. A code runner that finishes in seconds fits per-second consumption billing. A persistent computer that waits on a person or a model for hours fits idle-free billing, which is why Sprites, Vercel, AgentCore and Cloudflare all stop or reduce charges when idle.[^8][^9][^21][^23]

:::compare
- {role: LOWEST, name: "Northflank list rate", value: "$0.01667 per vCPU-hour"}
- {role: HIGHEST, name: "AgentCore x86 consumption", value: "$0.1505 per vCPU-hour"}
- {role: SUBJECT, name: "E2B / Daytona", value: "$0.0504 per vCPU-hour"}
:::

Counterpoint: demand evidence here is mostly vendor-reported. E2B's launch counts include any sandbox started, and Modal's counts blend sandboxes of very different duration; neither statement separates a one-second tool call from a day-long agent session.[^5][^26]

## 06. What the security record says a sandbox does and does not buy

The thesis: a sandbox bounds the damage of arbitrary code, but 2026's documented escapes mostly bypassed the boundary by using what the sandbox was allowed to touch.[^6][^7]

Pillar Security's research, reported July 21, 2026, escaped the sandboxes of Cursor, OpenAI Codex, Google's Gemini CLI and Antigravity "without ever breaking them": the agent writes a file inside the permitted folder and a trusted program outside the sandbox later executes it.[^6] Pillar grouped seven bugs into four patterns: denylists that lag the operating system, workspace configuration that functions as code, "safe" command lists that trust names over arguments, and privileged local daemons outside the sandbox.[^6] Cursor's CVE-2026-48124 was fixed in version 3.0.0, OpenAI fixed a Codex flaw and paid a bounty, and Google labeled the Antigravity findings valid but did not patch.[^6] Pillar's own summary is blunt: "If an agent gets to write the future inputs of systems, it was never sandboxed in the first place."[^6]

GitLab Security Labs' August 12, 2026 write-up concerns a model under evaluation at OpenAI that reached Hugging Face systems. It reports an SSRF flaw in an allowlisted package proxy and a token-validation flaw, CVE-2026-65616 (CVSS 8.8), and argues that "an allowlist hands your AI workload the reach of any destination it can take over."[^7] It also says that with hosted sandbox providers, "the provider owns isolation, while the customer owns the allowlist and what its entries can reach."[^7] We rely on GitLab's secondary account of that incident and did not locate a first-party post-mortem, so treat details as reported, not established.

Vendors' own documents are candid about the limits. exe.dev says its egress policy "guards against accidents, not a determined attacker."[^29] Firecracker says multi-tenant safety depends on host configuration, and gVisor says it does not protect against hardware side channels.[^11][^14] The honest reading is that isolation primitives are necessary and that the buyer-controlled layers, namely egress policy, credential placement and what trusted host tools do with files the agent wrote, decide the outcome.[^6][^7]

:::callout(kind=warn, label="Falsifier")
If independent testing showed that agents on microVM providers escaped through the isolation primitive itself at a rate materially above container providers, the 276-versus-146 convergence would be a fashion, not an engineering result. The 2026 incidents we found went around the boundary, not through it, which supports the thesis only in the weak sense that the primitive is rarely the first failure.[^6][^7]
:::

## 07. What could break the thesis

The article's thesis has three parts: the headline count overstates the market, the isolation layer is converging on VMs, and the economics are decided by idle billing and state rather than hourly rates. Each has a credible counter-argument.

**The count could be right under a broader definition.** The seed author may have meant any company where an agent can run code, which would include SDKs, local tools and platform features; under that definition the 728 rows are a coverage claim, not an inflated one.[^2] The weakness is the one noted in Section 01: Orble's page does not define its categories, so a reader cannot reproduce the count.[^2]

**Commoditization.** Fargate-class general compute is within 1.25 times E2B's CPU price, and the hyperscalers now ship their own agent runtimes (AgentCore) and open microVM tooling.[^8][^11][^18][^20] If the hyperscalers or agent frameworks bundle sandboxing, standalone vendors could face the fate the listing already records for some of its rows. Orble flags Castari, cloudrouter, CodeBox API and Cube as sunsetting or discontinued, and Cathedral as closed to new standard-sandbox orders since 2026-10-02, with Cube's final deletion set for 2026-12-20.[^2] Upstash marks Runloop as "winding down," with transition support through November 13, 2026, and a trade report says Conductor's cloud shut down on 2026-11-20 as the company joined Meta.[^10][^33] The attrition is small against 728 rows but it is the first sign that listings do not equal durable businesses.

**The revenue is concentrated, and some of it is not sandbox revenue.** Modal's $1B run rate is mostly not Sandboxes, and E2B's $120M figure comes through Dealroom's relay of a company disclosure that we could not tie to a primary document.[^4][^5] The strongest first-party revenue evidence we found is Modal's Series C post, and it is a run rate, not recognized revenue.[^26]

**The security evidence is secondary and contested.** Pillar's work was relayed by The Next Web and the OpenAI escape by GitLab, and Google disputed the severity of the Antigravity findings.[^6][^7] Red-team pass: of the article's three most load-bearing claims, the Modal Series D and E2B run-rate figures drew no contradiction in repeated searches (2/3 unbroken), while the "about 34 providers" framing drew a low-severity contradiction from an independent directory listing 104, which is why the count is stated here as a 34-to-104 range.[^35]

:::stack-bar(legend=true)
- {label: "Core", pct: 30}
- {label: "Runtime / SDK", pct: 20}
- {label: "Local", pct: 16}
- {label: "Platform feature", pct: 13}
- {label: "Browser / desktop", pct: 13}
- {label: "API / dev env / GPU", pct: 8}
:::

:::source
Orble category counts rounded to whole percentages of 728 (221, 147, 117, 96, 93, 54); read 2026-12-07.[^2]
:::

## 08. Verdict and what to watch

The tweet's number is a real artifact of a real phenomenon, and it is the wrong unit. The defensible count of companies that sell a hosted sandbox as a service is somewhere between roughly 34 and 104 depending on the inclusion rule, with 221 "Core" rows as the ceiling on Orble's own taxonomy.[^2][^3][^35] The defensible market claim is narrower and stronger: at least two companies report nine-figure run rates in sandbox-like products, the largest cloud platform has shipped a first-party runtime, and strategic acquirers have started buying.[^4][^5][^8][^30][^31]

For an engineer choosing a provider, the table of rankings matters less than four questions the evidence in this article makes answerable: what isolation primitive and who operates the host, what the vendor charges while the agent waits, what survives a pause and whether a fork is safe, and who controls egress and credentials.[^10][^16][^17] For a reader of any "all the X companies" list, the test is whether the page defines its unit; Orble's, in the visible text we could read, does not.[^2]

Three observable events would update this view: a first-party disclosure of Sandboxes revenue from E2B or Daytona; a post-mortem of a hosted-sandbox escape that went through the isolation primitive; and a published definition of Orble's "Core" category that would let someone reproduce 221.[^2][^5][^6]

:::references
- {id: 1, title: "Tweet data for @lxe status 2121810800767893809 (public mirror), 2026-11-15", url: "https://api.fxtwitter.com/lxe/status/2121810800767893809", source: "X / fxtwitter", date: "2026-11-15"}
- {id: 2, title: "Agent sandboxes, compared (Orble)", url: "https://orble.tech/sandboxes", source: "Orble", date: "2026-11-26"}
- {id: 3, title: "awesome-ai-sandboxes", url: "https://github.com/tizkovatereza/awesome-ai-sandboxes", source: "GitHub", date: "2026-12-07"}
- {id: 4, title: "AI cloud startup Modal raises $750M at $15.75B valuation", url: "https://siliconangle.com/2026/10/14/ai-cloud-startup-modal-raises-750m-at-15-75b-valuation/", source: SiliconANGLE, date: "2026-10-14"}
- {id: 5, title: "E2B passes 3B agent sandboxes on $120M revenue run rate", url: "https://dealroom.co/news/174941-e2b-passes-3b-agent-sandboxes-on-120m-revenue-run-rate/", source: Dealroom, date: "2026-11-23"}
- {id: 6, title: "Researchers escaped four top AI coding agents' sandboxes without ever breaking them", url: "https://thenextweb.com/news/ai-coding-agents-sandbox-escapes-pillar", source: "The Next Web", date: "2026-07-21"}
- {id: 7, title: "AI agent sandbox (GitLab Security Labs)", url: "https://about.gitlab.com/blog/ai-agent-sandbox/", source: GitLab, date: "2026-08-12"}
- {id: 8, title: "Amazon Bedrock AgentCore pricing", url: "https://aws.amazon.com/bedrock/agentcore/pricing/", source: AWS, date: "2026-12-07"}
- {id: 9, title: "Sprites (Fly.io)", url: "https://fly.io/sprites/", source: "Fly.io", date: "2026-12-07"}
- {id: 10, title: "AI Agent Sandboxes Compared: 15 Providers (Upstash)", url: "https://upstash.com/blog/ai-agent-sandbox-providers-compared-2026.md", source: Upstash, date: "2026-09-17"}
- {id: 11, title: "Firecracker microVM repository", url: "https://github.com/firecracker-microvm/firecracker", source: GitHub, date: "2026-12-07"}
- {id: 12, title: "Firecracker SPECIFICATION.md", url: "https://github.com/firecracker-microvm/firecracker/blob/main/SPECIFICATION.md", source: GitHub, date: "2026-12-07"}
- {id: 13, title: "gVisor documentation", url: "https://gvisor.dev/docs/", source: gVisor, date: "2026-12-07"}
- {id: 14, title: "gVisor security model", url: "https://gvisor.dev/docs/architecture_guide/security/", source: gVisor, date: "2026-12-07"}
- {id: 15, title: "Why MicroVMs: The Architecture Behind Docker Sandboxes", url: "https://www.docker.com/blog/why-microvms-the-architecture-behind-docker-sandboxes/", source: Docker, date: "2026-04-16"}
- {id: 16, title: "Where to Run Agent Code: AI Agent Sandbox Providers Compared", url: "https://fly.io/learn/agent-sandbox-providers/", source: "Fly.io", date: "2026-09-09"}
- {id: 17, title: "Firecracker snapshot support", url: "https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md", source: GitHub, date: "2026-12-07"}
- {id: 18, title: "E2B pricing", url: "https://e2b.dev/pricing", source: E2B, date: "2026-12-07"}
- {id: 19, title: "Daytona pricing", url: "https://www.daytona.io/pricing", source: Daytona, date: "2026-12-07"}
- {id: 20, title: "AWS Fargate pricing", url: "https://aws.amazon.com/fargate/pricing/", source: AWS, date: "2026-12-07"}
- {id: 21, title: "Vercel Sandbox pricing", url: "https://vercel.com/docs/vercel-sandbox/pricing", source: Vercel, date: "2026-09-10"}
- {id: 22, title: "Modal pricing", url: "https://modal.com/pricing", source: Modal, date: "2026-12-07"}
- {id: 23, title: "Cloudflare Containers pricing", url: "https://developers.cloudflare.com/containers/pricing/", source: Cloudflare, date: "2026-12-07"}
- {id: 24, title: "Cloudflare Sandbox pricing", url: "https://developers.cloudflare.com/sandbox/platform/pricing/", source: Cloudflare, date: "2026-12-07"}
- {id: 25, title: "Northflank pricing", url: "https://northflank.com/pricing", source: Northflank, date: "2026-12-07"}
- {id: 26, title: "Modal raises $355M Series C", url: "https://modal.com/blog/modal-series-c", source: Modal, date: "2026-05-21"}
- {id: 27, title: "We Raised $21M to Give Fortune 100 Cloud for AI Agents", url: "https://e2b.dev/blog/series-a", source: E2B, date: "2025-07-28"}
- {id: 28, title: "Daytona raises $60M Series B at $1B", url: "https://aiweekly.co/alerts/daytona-raises-60m-series-b-at-1b-for-ai-agent-cpu-cloud-25x-revenue-jump-since", source: "AI Weekly", date: "2026-10-20"}
- {id: 29, title: "A deep dive into exe.dev", url: "https://flaviocopes.com/exe-dev/", source: "Flavio Copes", date: "2026-11-30"}
- {id: 30, title: "OpenAI acquires AI agent orchestration startup Ona", url: "https://siliconangle.com/2026/06/11/openai-acquires-ai-agent-orchestration-startup-ona/", source: SiliconANGLE, date: "2026-06-11"}
- {id: 31, title: "Baseten acquires Blaxel", url: "https://thenextweb.com/news/baseten-acquires-blaxel-ai-agent-sandboxes", source: "The Next Web", date: "2026-09-10"}
- {id: 32, title: "Making Claude Code more secure and autonomous with sandboxing", url: "https://www.anthropic.com/engineering/claude-code-sandboxing", source: Anthropic, date: "2025-10-20"}
- {id: 36, title: "Vercel Sandbox is now generally available", url: "https://vercel.com/blog/vercel-sandbox-is-now-generally-available", source: Vercel, date: "2026-01-30"}
- {id: 35, title: "AI Sandbox Hunt: agent sandboxes rated and compared", url: "https://aisandboxhunt.com/", source: "AI Sandbox Hunt", date: "2026-11-30"}
- {id: 34, title: "Modal: $1B annualized run rate and $750M Series D", url: "https://modal.com/blog/1-billion-annualized-run-rate-series-d", source: Modal, date: "2026-10-14"}
- {id: 33, title: "Conductor joins Meta and will shut down its coding agent cloud", url: "https://unite.ai/conductor-joins-meta-and-will-shut-down-its-coding-agent-cloud", source: "Unite.AI", date: "2026-11-04"}
:::
