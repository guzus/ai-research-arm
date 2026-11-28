---
eyebrow: ANALYSIS · AI MARKET NARRATIVES
title: "Where Pricing Power Lives: Testing the 'AI Erases the Moat' Trope Against the Situational Awareness Letter"
deck: An OpenAI researcher says the new Situational Awareness letter misdescribes where real estate, NVIDIA and Amazon get their pricing power. We checked each claim against filings, papers and market data.
domain: finance
lede: |
  On 28 November 2026 Adam Majmudar, an OpenAI researcher, posted a thread arguing that Leopold Aschenbrenner's latest Situational Awareness LP investor letter repeats a pattern common in AI market predictions: mischaracterise where a business gets its pricing power, say AI will replace the visible part, declare the moat gone.[^1] This article does not take the thread's side by default. It separates what the letter actually says from what has been reported about it, tests each of the thread's three examples against primary data, and then asks what the thread leaves unanswered.
stats:
  - {label: Letter date (reported), value: 24 Nov 2026, note: "Q3 investor letter, ~167 pp reported"}
  - {label: Fund Q3 net return (reported), value: "-65%", note: "July alone -67%"}
  - {label: Land share of US home value, value: "~40-50%", note: "estimates vary by method"}
  - {label: NVIDIA Q3 FY27 revenue, value: $115.8B, note: +103% YoY}
---

:::callout(kind=info, label="Direct answer")
The thread is **mostly right on real estate, partly right on NVIDIA, and half-right on Amazon and DoorDash**, but it does not engage the letter's strongest premise. Three findings drive that verdict, and each is cited in the sections below.

- **Real estate:** land is roughly 40-50% of US residential value in most estimates and about 88% in San Francisco in one 2004 estimate, so cheaper construction cannot move the value that sits in land. The thread's Baumol argument, however, is the weakest link in its own chain.[^23,24,25]
- **NVIDIA:** the moat is broader than CUDA (networking, supply commitments, packaging allocation), which supports the thread. But it is also more exposed than the thread implies: gross-margin guidance falls about three points and commitments reportedly reached roughly $390B.[^18,58]
- **Amazon and DoorDash:** the Citrini post the thread paraphrases says nothing about Amazon in the version we retrieved, and its DoorDash claim is narrower than "anyone can code an app."[^9]
- **Unresolved:** if recursive self-improvement is real, the thread's survivors (physical networks, regulation, positional scarcity) are a bet on how long society and supply chains slow the transition, not a proof of immunity.[^32]
:::

## 01. What was actually said, and what is only reported

**Thesis: the thread is a critique of a confidential document known mostly through secondary summaries, and several widely repeated details are unverified.**

The thread's author is a verified account whose bio reads "research @openai // on leave @penn." It was posted on 28 November 2026 and had drawn roughly 106,000 views at the time we retrieved it.[^1] It makes three specific arguments, which this article treats as separate, testable claims:

- **Real estate.** Majmudar disputes the claim that most property value comes from structures; he says high-end value is mainly location, scarce because of zoning and compounding network effects, and that Baumol's cost disease would make such places scarcer relative to the rest of the economy.[^1]
- **NVIDIA.** He calls the letter's argument more directionally valid, but says NVIDIA's strengths include supplier networks, networking technology and compounding operational and capital scale, beyond CUDA and software talent.[^1]
- **Citrini.** He questions that DoorDash dies because anyone can code an app, and that Amazon dies because agents shop; Amazon's edge, he says, is its physical logistics network.[^1]

The letter itself is confidential. One secondary account dates it 24 November 2026 and describes it as the fund's fifth investor letter, marked not to be forwarded without written consent.[^3] ZeroHedge reports 167 pages and attributes to it the statements that superintelligence arrives in 2028, that real estate collapses because robots make buildings cheap, and that the fund will not short or use prime-broker leverage going forward.[^2] We found no first-hand copy. The widely circulated page-113 quote that NVIDIA "cannot survive in its current form for more than a few years" is attributed by one search-indexed secondary summary and was not confirmed against a page we could open; treat it as reported, not verified.[^2]

Two details commonly repeated about the fund are weaker than they look. First, the "stocks to avoid" list (NVIDIA, Broadcom, AMD, ASML, TSMC and others) is ZeroHedge's characterisation; two other summaries we read do not mention it.[^2,3] Second, the fund's most recent 13F-HR, filed 16 November 2026 for the quarter ended 30 September, lists no NVIDIA, AMD, Broadcom, ASML or TSMC line and no puts.[^4] Its reported value is about $1.58B, of which about 66% is call options, with SharonAI the largest line at roughly 28%.[^4] So "the fund is short NVIDIA" is not supported by the filing, and the letter's own text (per ZeroHedge) says the fund is not shorting.[^2,4]

:::timeline
- {date: 2026-03-31, headline: "Reported put exposure", body: "A commentator's reading of the Q1 13F puts about $8.5B of puts on NVDA, AMD, AVGO, ASML, TSM and others, roughly 62% of that filing."}
- {date: 2026-06-30, headline: "Peak reported book", body: "13F value about $20.2B; over $11B long exposure mainly in SanDisk and Micron per CNBC as cited."}
- {date: 2026-07-31, headline: "July drawdown", body: "Fund reports -67% net for the month; block sale of public positions reported on 29-30 July."}
- {date: 2026-09-30, headline: "Q3 13F", body: "Reported value about $1.58B; no NVDA line, no puts."}
- {date: 2026-11-24, headline: "Q3 letter dated", body: "Fund reports -65% net for Q3, +88.5% YTD through 30 September."}
:::

The timeline's sources differ in reliability. The March put exposure and June value come from a blog's reading of 13F history; the July figures come from press coverage; only the September 13F is a primary document.[^4,5,7]

:::note
Fund return figures (July -67%, Q3 -65%, YTD +88.5% through 30 September) are reported by secondary outlets citing the letters, not verified against fund statements.[^3,5]
:::

## 02. The anatomy of the trope, and its empirical track record

**Thesis: the four-step pattern the thread describes is real and recurring, but the market's reactions to it have a mixed record, so "the narrative was wrong" is not a safe default either.**

The pattern, in the thread's words, runs: mischaracterise the essence of a business, declare AI will replace the visible part, conclude the moat is gone, then assert that anyone truly "AGI-pilled" knows the business will be worthless in five years.[^1] We can test the first three steps against dated episodes from 2025-2026. The list below ranks the reported one-day moves; these are intraday or reported figures and outlets differ.

:::rank-list
- {label: "LegalZoom (3 Feb, Anthropic legal plugin)", value: "-19%", pct: 100}
- {label: "Thomson Reuters (3 Feb)", value: "-16% to -18%", pct: 90}
- {label: "RELX (3 Feb)", value: "-14%", pct: 74}
- {label: "Wolters Kluwer (3 Feb)", value: "-13%", pct: 68}
- {label: "WTW (9 Feb, insurance app)", value: "-12%", pct: 63}
- {label: "Aon (9 Feb)", value: "-9.3%", pct: 49}
- {label: "Mastercard (23 Feb, Citrini, intraday)", value: "-6.3%", pct: 33}
- {label: "Visa (23 Feb, Citrini, intraday)", value: "-4.5%", pct: 24}
:::

:::source
eWeek on the legal-plugin selloff; Insurance Journal on 9 February brokers; Invezz via TradingView on 23 February. Intraday figures; closes differ by outlet.[^39,38,10]
:::

What happened next is not uniform:

- **Visa:** fiscal 2026 net revenue reached a reported record of about $46B, up 15%, and the stock rose 8.3% on the report to above $400, an all-time high; it had been down more than 15% year to date in late March.[^47] (We could not open the Nasdaq page and rely on a search summary.)
- **Thomson Reuters:** Q3 organic revenue grew 10%, but Legal growth slowed to 9%, Legal margin fell to 46.6% from 49% on AI spending, and adjusted EPS of $0.81 missed an expected $0.89, so the bear case is not refuted.[^48]
- **ServiceNow:** Q3 subscription revenue grew 21%, yet a Q4 cRPO guide below the Street sent shares down about 17% after hours; one tracker puts the year-to-date decline near 41%.[^49]
- **Wealth managers:** LPL and Raymond James fell more than 8% on a small tax-tool launch, and by early April LPL was down more than 22% from that date, so the shock did not mean-revert.[^44]
- **NVIDIA after DeepSeek:** NVDA fell 17% on 27 January 2025, a $589B market-cap loss, then reported fiscal 2026 revenue of $215.9B, up 65%.[^45]

One honest summary is that the *information-service and per-seat software* shocks have proved stickier than the *payments-network* shock, which is consistent with the thread's taxonomy: businesses priced on intelligence hold up worse than those priced on networks.[^1] But that is a pattern across a handful of cases, not a law, and the fund's own record is a caution about the other side of the trade, covered in section 08.

:::callout(kind=warn, label="Source caveat")
Several of the price figures above come from search-result summaries or aggregator pages rather than exchange data. The sandbox for this run could not reach Yahoo Finance, so no live price series are charted; every price figure is a reported one.
:::

## 03. Real estate: what the land-share evidence says

**Thesis: the evidence supports the thread's central premise that location, not structure, is where most value sits, but its Baumol argument conflates two different claims.**

The letter, per ZeroHedge, says real estate collapses because robots make buildings cheap and factories can go in the desert, the ocean or space.[^2] The decisive empirical question is how much of property value is structure versus land.

- Davis and Palumbo, in a Federal Reserve working paper, estimate land at about 50% of housing value across 46 large metros at end-2004, up from 32% in 1984.[^23]
- Davis and Heathcote estimate land under 1-4 unit structures averaged 38% of housing stock value from 1970 to 2003, and land prices were about twice as volatile as existing-home prices.[^24]
- Albouy and Ehrlich estimate land's cost share at about one-third in a structural model, and argue the 51% residual figure may absorb regulatory costs.[^25]
- A summary of Davis, Larson, Oliner and Shui's FHFA work reports about 40% nationally for 2012-2019, with a county range from 7.7% to 54.3%; we only saw this through a wiki summary and did not open the FHFA paper.[^61]

:::slope(left-label=1984, right-label=2004, unit="% land share")
| Market | 1984 | 2004 |
|---|---|---|
| 46-metro average | 32 | 50 |
| San Francisco | 75 | 88 |
| Minneapolis-St. Paul | 12 | 46 |
:::

:::source
Davis and Palumbo, Federal Reserve FEDS 2006-25. City figures are from a search summary of the paper and should be verified against the PDF; Manhattan and the Hamptons are not in the sample.[^23]
:::

Two details matter for the thread's argument. First, the thread is right that where land share is highest, cheaper construction cannot help much: land cannot be substituted away, and Albouy and Ehrlich find substitution between inputs inelastic.[^25] Second, the new-home cost structure in the NAHB survey shows why low-land-share markets are different: for new suburban production homes, construction was 64.4% of the sales price in 2024 and the finished lot 13.7%.[^26]

:::donut(center-label="New home price")
- {label: "Construction cost", value: 64.4}
- {label: "Finished lot", value: 13.7}
- {label: "Builder margin", value: 11.0}
- {label: "Other (remainder)", value: 10.9}
:::

:::source
NAHB Cost of Construction Survey, fall 2024, average price $665,298; "other" is our residual. New suburban production homes only; understates land in coastal or infill markets.[^26]
:::

So the letter's logic would be closer to correct in the low-land-share markets of the Midwest and the new-build suburbs, which is where structures are most of the price, and badly wrong in prime coastal markets. The thread is right about that gradient.

**The Baumol problem.** The thread says cost disease would make scarce places scarcer *relative to the rest of the economy*.[^1] The evidence is subtler. Baumol-style stagnation describes sectors whose productivity lags; construction is a sector whose measured productivity has lagged: Goolsbee and Syverson report raw BEA data showing value added per worker in construction roughly 40% lower in 2020 than 1970 (the figure came via a summary of the paper; the abstract confirms the stagnation finding).[^27] That is an argument that building is hard to cheapen, not that prime land becomes relatively scarcer. For the thread's claim to hold, one needs rising incomes in the AI-boom economy and a fixed supply of desirable locations, which is Hirsch's positional-goods logic rather than Baumol's.[^29]

**Zoning is a double-edged moat.** Land value in the highest-priced metros is partly a regulatory rent. Hsieh and Moretti estimate that housing constraints lowered aggregate US growth by more than 50% over 1964-2009 across 220 metros (model-dependent).[^28] If an AI-rich government liberalised zoning, that rent could fall, which means "location is scarce because of zoning" is both the thread's argument for durability and a reason the durability is political, not physical.

:::callout(kind=info, label="What would change this")
Robot construction would need to cut structure costs by more than the land share of value for the thread's conclusion to fail, and historical prefab and 3D printing evidence shows little cost-down at scale: modular is about 1-3% of single-family homes, and a university review puts printed framing and drywall at only about 20% of a house's cost (both from search summaries; we did not fetch the underlying pages).
:::

## 04. NVIDIA: the moat is wider than CUDA, but also more exposed

**Thesis: the thread's supply-chain and scale argument is supported by NVIDIA's own Q3 FY2027 numbers, which also contain evidence a bear can use.**

NVIDIA reported Q3 FY2027 revenue of $115.8B, up 103% year on year, of which Data Center was $107.6B; GAAP gross margin was 74.8%, and Q4 guidance was $130.0B plus or minus 3%.[^18] Operating cash flow was $48.25B and free cash flow $43.78B, against $22.09B a year earlier.[^18] Inventory rose to $39.7B from $21.4B at the start of the year, a rise of $18.3B.[^18]

On the thread's specific points:

- **Networking.** The CFO said networking exceeded $21B in the quarter, up from $8.2B a year earlier; that is about 18% of revenue by our arithmetic. The split into InfiniBand and Ethernet is The Next Platform's estimate, not company-reported.[^19]
- **Supplier lock-in.** One reported figure puts supply and capacity commitments at about $390B at 25 October, up from $119B in April; that is about 7x the company's $53.5B in cash and marketable securities.[^58] We saw this only through a secondary summary and a rival outlet's different figure looked like a typo, so verify it against the 10-Q commitments note before relying on it.
- **Packaging.** Morgan Stanley and DigiTimes estimates cited in a search summary put NVIDIA at about 60% of 2026 CoWoS capacity, with Broadcom about 15% and AMD about 11%. The sources conflict and are low-confidence.[^59]

:::stats
- {label: "Q3 FY27 revenue", value: "$115.8B", note: "+103% YoY"}
- {label: "Networking (CFO)", value: ">$21B", note: "~18% of revenue; was $8.2B"}
- {label: "Inventory", value: "$39.7B", note: "from $21.4B in January"}
- {label: "Q4 gross-margin guide", value: "71-72%", note: "vs 74.8% in Q3"}
:::

**The bear's side of the same data.** The Q4 gross-margin guide of 71.0-72.0% is about three points below Q3, which is consistent with memory costs or pricing pressure.[^18] Custom ASICs are about 27% of AI server units (TrendForce) but only about 10-18% of revenue; Broadcom guided to about $56B of AI semiconductor revenue for fiscal 2026 and says it sees a line of sight to over $100B in 2027.[^20] Revenue share overstates NVIDIA's share of deployed compute when in-house chips are counted.

**Can AI write away CUDA?** The research record cuts both ways. The original KernelBench found frontier models matched the PyTorch baseline in under 20% of cases.[^21] A July 2026 successor, Atrex-Bench, found the top vanilla model reaches only about 10% of hardware roofline on production operators, and says correctness alone overstates capability.[^22] Both are about GPU kernels broadly, not specifically about replacing CUDA, and AMD's vendor-reported agent results (3.42x and 7.02x average speedups) are against reference Triton or HIP kernels, not against NVIDIA's own libraries.[^60] On this evidence the software moat is eroding at the margin but has not been shown to be gone, which is the thread's position.

:::callout(kind=warn, label="Not in the thread's scope")
A CNBC report, which we saw only through a search summary, says Jensen Huang resigned as CEO in November 2026 and that NVIDIA's role as financier of AI infrastructure is under scrutiny.[^63] The earnings release names CFO Colette Kress as interim CEO and CFO.[^18] If accurate, "operational scale" and "process power" are being tested at the top of the organisation, which neither the letter nor the thread addresses.
:::

## 05. Citrini, DoorDash and Amazon: correcting the paraphrase

**Thesis: the thread's DoorDash and Amazon claims are rebutting a compressed version of Citrini's scenario, and the real DoorDash risk is demand-side disintermediation, not coding.**

The Citrini post, "The 2028 Global Intelligence Crisis," was published 22 February 2026 and says of itself that it is "a scenario, not a prediction."[^9] Its DoorDash passage says a competent developer could deploy a functional competitor in weeks, with new entrants passing 90-95% of the delivery fee through to the driver, and it names "habitual intermediation" as the moat that agents destroy.[^9] In the version we retrieved, the post does not mention Amazon; our two exact-word searches of the page returned nothing, though the retrieval tool summarises pages, so this should be checked against the live page.[^9] Amazon appears in critics' rebuttals, such as Willen's.[^12] The thread's phrasing, "anyone can code Amazon," is therefore a critic's paraphrase, not Citrini's text.

Market reaction on Monday 23 February was real: DoorDash fell about 7% intraday, according to Invezz, with Visa, Mastercard, ServiceNow and Blackstone also lower.[^10] Citadel Securities' Frank Flight rebutted the macro thesis, and Fortune reported that Indeed software-engineer postings were up 11% year on year.[^11]

**What DoorDash's numbers show.** DoorDash's Q3 2026 release reports 993 million orders, up 28% (17% excluding Deliveroo), marketplace GOV of $33.9B up 36%, revenue of $4,616M up 34%, and a net revenue margin of 13.6% against 13.8% a year earlier.[^14] On the earnings call, CEO Tony Xu said third-party AI agents had placed "several hundred" orders cumulatively since they went live (not a Q3-only count, and excluding DoorDash's own Ask DoorDash), against roughly 993 million total Q3 orders.[^13] The stock, however, closed at $179.00 after the print, still down about 21% year to date.[^13] Fundamentals strengthened while the equity did not recover, which is evidence for a risk premium rather than for evaporating demand. We found no evidence of a successful AI-coded delivery entrant in 2026; that is a negative from search, not proof.[^13]

:::stats
- {label: "DoorDash Q3 orders", value: "993M", note: "+28%; +17% ex-Deliveroo"}
- {label: "Third-party agent orders", value: "several hundred", note: "cumulative, per CEO on Q3 call"}
- {label: "Net revenue margin", value: "13.6%", note: "vs 13.8% a year ago"}
- {label: "Stock YTD", value: "~-21%", note: "close $179.00 on 29 Oct"}
:::

**What Amazon's numbers show.** The thread says Amazon's edge is physical logistics. Amazon's own Q3 2026 release shows operating income of $28.1B, of which AWS contributed $17.8B, about 63% by our arithmetic on 23% of sales.[^15,16] Online-store sales grew 2% to $68.5B, third-party seller services 9% to $46.5B, and advertising 11% to $19.6B.[^15] Amazon reports more than 1.5 billion items delivered same-day or overnight in the quarter, but station counts and the logistics profit line are not disclosed.[^15] So the logistics moat is evidenced in speed and volume, but the profit that investors capitalise comes from AWS, advertising and the marketplace layered on top of it. The thread's claim is directionally defensible and not provable from the filings.

:::bar-chart(title="Amazon operating income by segment, Q3", orientation=horizontal, value-unit=$, value-suffix=B)
categories: Q3 2025, Q3 2026
North America: 4.8, 8.7
International: 1.2, 1.6
AWS: 11.4, 17.8
:::

:::source
Amazon Q3 2026 results release (29 October 2026). Segments sum to $28.1B in Q3 2026.[^15,16]
:::

**Agents are not a hypothetical to Amazon.** The company renamed its shopping assistant Alexa for Shopping, reports use by more than 400 million customers over 12 months, and a search-summary tally says it now bars 99 outside AI crawlers and agents, up from 3 in 2024.[^15] Its lawsuit against Perplexity over the Comet shopping agent produced a preliminary injunction in March 2026 that the Ninth Circuit reversed in August, finding the Computer Fraud and Abuse Act claim unlikely to succeed.[^17] That ruling weakens the legal basis for blocking user-directed agents and is the clearest sign that the demand-side threat is real, even if "anyone can code Amazon" is not.

## 06. Where the thread's conclusion holds: businesses priced on intelligence

**Thesis: the thread's closing claim, that intelligence-priced businesses will suffer, is where the empirical record is strongest.**

The thread concludes that businesses whose pricing power comes from intelligence, such as consulting, will suffer, while those backed by physical network effects, process power, regulation or positional scarcity should keep pricing power.[^1] The cleanest cases of damage are businesses whose product was answers:

- **Chegg:** Q2 2025 revenue fell 36% to $105.1M and subscribers fell 40% to 2.6M, and the company cut staff 22% in May 2025 and 45% in October 2025.[^40] Barchart argued Chegg was declining before ChatGPT, so attribution is partial.[^40]
- **Stack Overflow:** the site received 3,862 questions in December 2025, down 78% year on year against more than 200,000 a month in 2014 (single search-summary source; other outlets give a different December figure).[^46]
- **Fiverr:** Q2 2026 active buyers fell 21.9% to 2.7M and marketplace revenue fell 15.5%, per search summaries.[^55]

The case for consulting is weaker than the thread implies. Accenture's fiscal 2026 revenue was $74.2B, bookings were a record $84.5B, and Q4 revenue grew 6% in dollars; the stock had fallen about 32% in 2026 before a 19% jump on results (search-summary evidence).[^52] McKinsey says it runs about 25,000 AI agents alongside roughly 40,000 humans.[^53] Indian IT services shed about $115B of market value in four months while guiding to 1-4% growth, but a regional confound and a small estimated deflation rate (2-3% a year in one broker's estimate) complicate the attribution.[^54]

Macro-level labour evidence supports the thread's direction but not an apocalypse. Stanford's Canaries in the Coal Mine update reports workers aged 22-25 in AI-exposed occupations 19% below trend through June 2026, while saying it finds no evidence of widespread, economy-wide displacement; the authors call the results descriptive, not causal.[^36] The earlier Eloundou et al. exposure study estimated that 80% of workers could have at least 10% of tasks affected.[^35] Anthropic's January 2026 Economic Index reports that augmentation made up 52% of Claude.ai conversations and automation 45%.[^37]

:::stack-bar(legend=true)
- {label: "Augmentation", pct: 52}
- {label: "Automation", pct: 45}
- {label: "Other", pct: 3}
:::

:::source
Anthropic Economic Index, January 2026, Claude.ai conversations; "other" is our residual.[^37]
:::

**Why the physical-moat survivors are a selected sample.** Businesses that fit the thread's survivor categories, such as Visa (network effects) and CME (regulated exchange), posted growth in 2026, but that is a survivorship sample.[^47,50] Morningstar's own count is a caution: it reportedly upgraded 18 moat ratings and downgraded 59 in the first half of 2026, mostly tied to AI, which we saw only through a search summary.[^51] The moat framework is the right tool, but the ratings are being revised in the direction the trope predicts.

## 07. The steelman the thread does not answer

**Thesis: the thread attacks the letter's examples, not its premise, and the premise is where the argument is strongest.**

Aschenbrenner's 2024 essay predicted AGI by 2027 on about five orders of magnitude of effective compute, and argued that robots will not be a barrier because "robo-factories" could produce more of themselves in an unconstrained way.[^31,32] It concedes a few years of delay from robotics and society, which is where a critic would push.[^32] The scenario in which factories go "to the desert, the ocean or space," as ZeroHedge paraphrases the letter, is an extrapolation of that premise, not a new claim.[^2]

Evidence that the capability trend is real, from sources we fetched:

- METR's time-horizon work shows a post-2023 doubling of about 131 days and a post-2024 doubling of about 89 days, against a headline of roughly seven months since 2019; METR itself says the trend is sensitive to task composition and the confidence intervals are very wide.[^33]
- Epoch AI estimates OpenAI's run rate at over $40B in August 2026, up from $13B a year earlier, and Anthropic's at $65B by end of July (as cited), with combined revenue rising from $30B to $105B in 2026.[^34]
- The Forecasting Research Institute found 339 experts gave realised AI outcomes 24.6% probability on four benchmarks, and put top-lab annual recurring revenue at $100B against forecasts of $16-25B, though its own method is acknowledged to be biased toward finding underestimates.[^41]

:::bar-chart(title="Combined OpenAI + Anthropic run-rate revenue", subtitle="Per Epoch AI", orientation=vertical, value-unit=$, value-suffix=B)
categories: Aug 2025, Aug 2026
Combined: 30, 105
:::

Two caveats. First, we could not verify the "$1 trillion AI revenue by next year" claim attributed to the letter; the figure traces in search results to the 2024 essay's "trillion-dollar cluster," which is capex, not revenue. Second, a combined $105B is more than 5x short of $1 trillion, and Anthropic books gross cloud-resold token revenue, which inflates the comparison.[^34]

**Why the economics literature cuts both ways.** Korinek and Suh find that under rapid automation reproducible capital's excess returns are competed away, while irreproducible scarce factors bottleneck wages, which would favour the thread: land is the textbook irreproducible factor.[^42] But the same literature says wages follow an inverse U against automation and that full automation collapses the factor price frontier, so the thread's survivors survive until the automation frontier reaches them.[^42] Epoch's GATE model assumes tasks are gross complements, which preserves rents on unautomated tasks, and Davidson's median takeoff from 20% to 100% automation is about three years, which is slower than the essay (both are model outputs, not data).[^57,62]

**Moats have broken fast, including positional ones.** NYC taxi medallions, a licence-based scarcity moat, fell from about $1.3M (2013-14) to about $160K by 2018 per search summaries of NPR and CBS reporting, though lending-driven inflation before Uber is part of the story.[^56] The thread's categories are not safe by label; each depends on a specific barrier, and regulatory barriers can be repealed.

## 08. The fund's own record: why a wrong thesis and a wrong trade differ

**Thesis: the fund's drawdown is evidence about leverage and concentration, not about whether the letter's premise is right.**

The fund reportedly returned +439% in the first half of 2026, then -67% in July, with a reported 4-5x leverage and a block sale to Citadel at a discount of more than 10%.[^7] A separate report says it came into July 1.6x long and 1x short, then covered all shorts and sold about half its public longs on 29-30 July, and that net equity fell from about $45B to about $10B.[^6] The 13F value fell from about $20.2B at 30 June to about $1.58B at 30 September.[^4,5]

That record cuts two ways. For the thread, it shows the strongest AGI-aligned fund in the market could not time the transition; a thesis with a multi-year horizon cannot be traded with 4-5x leverage. For the letter, a forced deleveraging loss is not evidence that the premise is wrong, and the Forecasting Research Institute's finding that experts underestimated AI progress is consistent with the AGI-pilled side being right on direction and wrong on sizing.[^41] The thread's pattern may be real *and* the fund may be right about the transition.

:::compare
- {role: LOWEST, name: "July 2026 return", value: "-67%"}
- {role: HIGHEST, name: "H1 2026 return", value: "+439%"}
- {role: SUBJECT, name: "YTD through 30 Sep", value: "+88.5%"}
:::

## 09. What could break this article's thesis

**Thesis: the strongest challenges are to our verification level and to the premise of the thread's framework.**

- **Verification limits.** The letter was not read first-hand. Several figures here (Morningstar rating changes, Accenture, Indian IT, NVIDIA commitments and CoWoS shares, Davis-Palumbo city shares) rest on search-result summaries and are flagged where used. The sandbox for this run could not reach Yahoo Finance, EDGAR full-text search or Polymarket, so no live price series or prediction-market quotes are included.
- **Ranking claim, not a causal one.** Our reading that information-service shocks have been stickier than network shocks rests on about a dozen cases and does not control for rates, sector rotation or earnings.
- **The thread's framework may be right today and wrong later.** If automation reaches physical tasks on the essay's timeline, land and network rents survive only as long as zoning, permitting, power interconnection and chip supply keep the transition slow; those are exactly the frictions the letter's premise says will not bind.[^32]
- **Selection.** Visa, Mastercard and Costco grew in 2026, but they are a sample picked after the fact; Morningstar's reported downgrade count (59 versus 18 upgrades) is the better test.
- **Prices move on narratives.** DoorDash's fundamentals strengthened in Q3 while the stock stayed down about 21% year to date, so the market is paying a risk premium that a rebuttal of the coding claim does not remove.[^13,14]
- **Red-team pass.** An adversarial pass tried to falsify three load-bearing claims: Citrini does not name Amazon, the fund's 13F shows no NVIDIA or put positions, and DoorDash's Q3 order figures. The first two were unbroken; the third needed a correction, which is now in section 05 (the "several hundred" agent orders are cumulative, not a Q3 count). The 13F check leaned on a secondary source rather than the filing itself.

:::statement(attr="ARA Research")
The thread is right that pricing power must be located before it can be declared dead, and wrong to treat the location as settled.
:::

:::references
- {id: 1, title: "adammaj (Adam Majmudar) on X: Situational Awareness letter thread", url: "https://x.com/MajmudarAdam/status/2126636258093137935", source: "X", date: "2026-11-28"}
- {id: 2, title: "After Losing 65%, Leopold Aschenbrenner Pens 167-Page Letter Predicting Worthless Nvidia", url: "https://www.zerohedge.com/markets/after-losing-65-leopold-aschenbrenner-pens-167-page-letter-predicting-worthless-nvidia", source: "ZeroHedge", date: "2026-11-28"}
- {id: 3, title: "Leopold Aschenbrenner's Q3 letter to investors", url: "https://news.sulat.com/2026/11/28/situational-awareness-letter/", source: "Sulat AI & Tech News", date: "2026-11-28"}
- {id: 4, title: "Situational Awareness LP Form 13F-HR information table, Q3 2026", url: "https://www.sec.gov/Archives/edgar/data/2045724/000093583626000610/form13fInfoTable.xml", source: "SEC EDGAR", date: "2026-11-16"}
- {id: 5, title: "The rise and fall of Situational Awareness", url: "https://www.davemanuel.com/2026/11/17/the-rise-and-fall-of-situational-awareness/", source: "Dave Manuel", date: "2026-11-17"}
- {id: 6, title: "Situational Awareness fell 67% in July and removed all leverage, letter shows", url: "https://www.implicator.ai/situational-awareness-fell-67-in-july-and-removed-all-leverage-letter-shows/", source: "implicator.ai", date: "2026-08-03"}
- {id: 7, title: "How Situational Awareness fell 67% in a month while still up 80% on the year", url: "https://dealroom.co/news/142507-how-situational-awareness-fell-67-in-a-month-while-still-up-80-on-the-ye/", source: "Dealroom", date: "2026-07-31"}
- {id: 8, title: "Situational Awareness 13F reveals an $11 billion AI bet that unraveled in under a month", url: "https://247wallst.com/investing/2026/08/17/situational-awareness-13f-reveals-an-11-billion-ai-bet-that-unraveled-in-under-a-month", source: "24/7 Wall St.", date: "2026-08-17"}
- {id: 9, title: "The 2028 Global Intelligence Crisis", url: "https://www.citriniresearch.com/p/2028gic", source: "Citrini Research", date: "2026-02-22"}
- {id: 10, title: "Citrini's thought exercise on AI sparks selloff in Visa, DoorDash, others", url: "https://www.tradingview.com/news/invezz:7b7a11a5b094b:0-citrini-s-thought-exercise-on-ai-sparks-selloff-in-visa-doordash-others/", source: "Invezz via TradingView", date: "2026-02-23"}
- {id: 11, title: "Citadel demolishes viral doomsday AI essay", url: "https://fortune.com/2026/02/26/citadel-demolishes-viral-doomsday-ai-essay-citrini-macro-fundamentals-engels-pause/", source: "Fortune", date: "2026-02-26"}
- {id: 12, title: "Contra Citrini", url: "https://theautomatedoperator.substack.com/p/contra-citrini", source: "The Automated Operator", date: "2026-02-24"}
- {id: 13, title: "Out of 993 million DoorDash orders, AI agents only placed a few hundred", url: "https://247wallst.com/investing/2026/10/30/out-of-993-million-doordash-orders-ai-agents-only-placed-a-few-hundred/", source: "24/7 Wall St.", date: "2026-10-30"}
- {id: 14, title: "DoorDash Q3 2026 results, Exhibit 99.1", url: "https://www.sec.gov/Archives/edgar/data/0001792789/000179278926000062/proddashex991-pressrelease.htm", source: "SEC EDGAR", date: "2026-10-28"}
- {id: 15, title: "Amazon.com Announces Third Quarter Results", url: "https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/", source: "Amazon IR", date: "2026-10-29"}
- {id: 16, title: "Amazon Q3 2026 earnings report", url: "https://aboutamazon.com/news/company-news/amazon-earnings-q3-2026-report", source: "Amazon", date: "2026-10-29"}
- {id: 17, title: "Ninth Circuit reverses Amazon injunction against Perplexity", url: "https://www.engadget.com/2230471/", source: "Engadget", date: "2026-08-04"}
- {id: 18, title: "NVIDIA Announces Financial Results for Third Quarter Fiscal 2027", url: "https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/", source: "NVIDIA IR", date: "2026-11-17"}
- {id: 19, title: "NVIDIA Q3 FY27 earnings coverage", url: "https://nextplatform.com/a/5310669", source: "The Next Platform", date: "2026-11-17"}
- {id: 20, title: "Custom AI ASICs examined, from Broadcom to MTIA", url: "https://www.tomshardware.com/tech-industry/semiconductors/custom-ai-asics-examined-from-broadcom-to-mtia", source: "Tom's Hardware", date: "2026-05-21"}
- {id: 21, title: "KernelBench: Can LLMs Write Efficient GPU Kernels?", url: "https://arxiv.org/abs/2502.10517", source: "arXiv", date: "2025-02-14"}
- {id: 22, title: "Atrex-Bench", url: "https://arxiv.org/abs/2607.14541", source: "arXiv", date: "2026-07-16"}
- {id: 23, title: "The Price of Residential Land in Large US Cities", url: "https://www.federalreserve.gov/econres/feds/the-price-of-residential-land-in-large-us-cities.htm", source: "Federal Reserve Board", date: "2006-06-01"}
- {id: 24, title: "The Price and Quantity of Residential Land in the United States", url: "https://www.federalreserve.gov/econres/feds/the-price-and-quantity-of-residential-land-in-the-united-states.htm", source: "Federal Reserve Board", date: "2004-06-01"}
- {id: 25, title: "Albouy and Ehrlich, Housing Productivity and the Social Cost of Land-Use Restrictions", url: "https://nber.org/papers/w18110", source: "NBER", date: "2018-08-01"}
- {id: 26, title: "Cost of constructing a home in 2024", url: "https://eyeonhousing.org/2025/01/cost-of-constructing-a-home-in-2024/", source: "NAHB", date: "2025-01-23"}
- {id: 27, title: "Goolsbee and Syverson, Fighting the Last War on Construction Productivity", url: "https://www.nber.org/papers/w30845", source: "NBER", date: "2023-01-10"}
- {id: 28, title: "Hsieh and Moretti, Housing Constraints and Spatial Misallocation", url: "https://www.nber.org/papers/w21154", source: "NBER", date: "2017-05-01"}
- {id: 29, title: "What is a positional good? Recovering Hirsch's insights", url: "https://www.cambridge.org/core/journals/economics-and-philosophy/article/what-is-a-positional-good-recovering-hirschs-insights/044344084B37556691445494C779EC33", source: "Economics & Philosophy", date: "2025-07-14"}
- {id: 30, title: "North American data center demand continues to outpace supply", url: "https://www.cbre.com/press-releases/north-american-data-center-demand-continues-to-outpace-supply-despite-record-construction", source: "CBRE", date: "2026-09-08"}
- {id: 31, title: "From GPT-4 to AGI: Counting the OOMs", url: "https://situational-awareness.ai/from-gpt-4-to-agi/", source: "Situational Awareness", date: "2024-06-04"}
- {id: 32, title: "From AGI to Superintelligence: the Intelligence Explosion", url: "https://situational-awareness.ai/from-agi-to-superintelligence/", source: "Situational Awareness", date: "2024-06-04"}
- {id: 33, title: "Time Horizon 1.1", url: "https://metr.org/blog/2026-01-29-time-horizon-1-1/", source: "METR", date: "2026-01-29"}
- {id: 34, title: "An update on AI's most important number", url: "https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number", source: "Epoch AI", date: "2026-08-27"}
- {id: 35, title: "GPTs are GPTs: An early look at the labor market impact potential of LLMs", url: "https://arxiv.org/abs/2303.10130", source: "arXiv", date: "2023-03-17"}
- {id: 36, title: "Canaries in the Coal Mine", url: "https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/", source: "Stanford Digital Economy Lab", date: "2026-08-12"}
- {id: 37, title: "Anthropic Economic Index report, January 2026", url: "https://www.anthropic.com/research/anthropic-economic-index-january-2026-report", source: "Anthropic", date: "2026-01-15"}
- {id: 38, title: "Insurance broker stocks fall on AI app news", url: "https://www.insurancejournal.com/news/national/2026/02/10/857525.htm", source: "Insurance Journal", date: "2026-02-10"}
- {id: 39, title: "Anthropic legal AI tool hits data and legal-information stocks", url: "https://www.eweek.com/news/anthropic-legal-ai-tool/", source: "eWeek", date: "2026-02-03"}
- {id: 40, title: "Chegg layoffs, CEO Dan Rosensweig, poster child for AI", url: "https://dc.fortune.com/2025/10/28/chegg-layoffs-ceo-dan-rosensweig-poster-child-ai-slashing-staff-shares/", source: "Fortune", date: "2025-10-28"}
- {id: 41, title: "Forecasting Research Institute: AI expert accuracy", url: "https://mixed-news.com/en/forecasting-research-institute-leap-ai-expert-accuracy/", source: "Mixed", date: "2026-09-25"}
- {id: 42, title: "Korinek and Suh, Scenarios for the Transition to AGI", url: "https://arxiv.org/abs/2403.12107", source: "arXiv", date: "2024-03"}
- {id: 43, title: "Travel agents, Occupational Outlook Handbook", url: "https://www.bls.gov/ooh/sales/travel-agents.htm", source: "BLS", date: "2025"}
- {id: 44, title: "Wealth manager stocks sink as Altruist releases AI tax tool", url: "https://www.thinkadvisor.com/2026/02/10/wealth-manager-stocks-sink-as-altruist-releases-ai-tax-tool/", source: "ThinkAdvisor", date: "2026-02-10"}
- {id: 45, title: "Nvidia loses $589 billion in market cap after DeepSeek release", url: "https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-loses-usd589-billion-in-market-cap-broad-stock-plunge-triggered-by-deepseek-ai-release", source: "Tom's Hardware", date: "2025-01-27"}
- {id: 46, title: "Dramatic drop in Stack Overflow questions as devs look elsewhere for help", url: "https://devclass.com/ai-ml/2026/01/05/dramatic-drop-in-stack-overflow-questions-as-devs-look-elsewhere-for-help/4079575", source: "DevClass", date: "2026-01-05"}
- {id: 47, title: "Visa soars post-earnings, outlook positive despite AI risks", url: "https://www.nasdaq.com/articles/visa-soars-post-earnings-outlook-positive-despite-ai-risks", source: "Nasdaq", date: "2026-10"}
- {id: 48, title: "Thomson Reuters reports third quarter 2026 results", url: "https://finviz.com/news/413999/thomson-reuters-reports-third-quarter-2026-results", source: "Finviz", date: "2026-11-03"}
- {id: 49, title: "ServiceNow shares sink 15% after hours as Q4 cRPO guide lands below street", url: "https://aiweekly.co/alerts/servicenow-shares-sink-15-after-hours-as-q4-crpo-guide-lands-below-street", source: "AI Weekly", date: "2026-10-28"}
- {id: 50, title: "CME Group reports highest Q3 revenue on record", url: "https://www.cmegroup.com/media-room/press-releases/2026/10/21/cme_group_inc_reportshighestq3revenueonrecordforq32026.html", source: "CME Group", date: "2026-10-21"}
- {id: 51, title: "How to measure a company's competitive advantage", url: "https://www.morningstar.com/stocks/how-measure-companys-competitive-advantage", source: "Morningstar", date: "2026"}
- {id: 52, title: "Accenture Q4 results indicate enterprise AI broadening", url: "https://www.constellationr.com/insights/news/accentures-q4-results-indicate-enterprise-ai-broadening", source: "Constellation Research", date: "2026-10-01"}
- {id: 53, title: "McKinsey CEO Bob Sternfels on AI agents and headcount", url: "https://www.aol.com/articles/ceo-bob-sternfels-says-mckinsey-104101693.html", source: "AOL", date: "2026-01"}
- {id: 54, title: "India IT stocks shed $115 bn in four months as earnings disappoint", url: "https://www.outlookbusiness.com/markets/india-it-stocks-shed-115-bn-in-four-months-as-earnings-disappoint", source: "Outlook Business", date: "2026-04-24"}
- {id: 55, title: "Fiverr Q3 2026 earnings", url: "https://www.fiverr.com/news/q3-2026-earnings", source: "Fiverr", date: "2026-10-29"}
- {id: 56, title: "Cities made millions selling taxi medallions; now drivers are paying the price", url: "https://www.npr.org/2018/10/15/656595597/cities-made-millions-selling-taxi-medallions-now-drivers-are-paying-the-price", source: "NPR", date: "2018-10-15"}
- {id: 57, title: "Epoch AI GATE model", url: "https://epoch.ai/gate", source: "Epoch AI", date: "2026"}
- {id: 58, title: "Nvidia supply commitments hit $390B, 7.3x its cash pile", url: "https://fourweekmba.com/ai-nvidia-supply-commitments-hit-390b-7-3x-its-cash-pile/", source: "FourWeekMBA", date: "2026-11-17"}
- {id: 59, title: "Nvidia alone has TSMC advanced packaging lines booked for several years ahead", url: "https://wccftech.com/nvidia-alone-has-tsmc-advanced-packaging-lines-booked-for-several-years-ahead/", source: "Wccftech", date: "2026"}
- {id: 60, title: "GEAK agents family", url: "https://rocm.blogs.amd.com/artificial-intelligence/geak-agents-family/README.html", source: "AMD ROCm blog", date: "2026"}
- {id: 61, title: "Davis, Larson, Oliner and Shui: FHFA land values (summary)", url: "https://www.progress.org/wiki/davis-larson-oliner-shui-fhfa-land/", source: "Progress.org wiki", date: "2019-01-01"}
- {id: 62, title: "Davidson on takeoff speeds", url: "https://www.astralcodexten.com/p/davidson-on-takeoff-speeds", source: "Astral Codex Ten", date: "2023-06"}
- {id: 63, title: "Nvidia CEO resignation and AI financing scrutiny", url: "https://www.cnbc.com/2026/11/13/nvidia-jensen-huang-resignation-ai-financing.html", source: "CNBC", date: "2026-11-13"}
:::
