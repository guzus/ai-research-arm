---
eyebrow: Policy · Export Controls · Nvidia
title: "Leakage, under oath: what Jensen Huang's Senate testimony, Megaspeed and Fleet Intelligence reveal about AI-chip enforcement"
deck: Nvidia's chief executive conceded that servers carrying his company's chips are being smuggled into China. The Megaspeed record shows why the US enforcement system, and Nvidia's own new tracking tool, keep catching the problem after the fact.
domain: policy
lede: |
  On December 3, 2026, Jensen Huang told the Senate Banking Committee, under oath, that he does "believe that computers are being smuggled, with our chips in it." Eighteen months earlier he had said there was "no evidence of any AI chip diversion." What changed in between is a single Singapore-registered customer, Megaspeed. It reportedly kept receiving Blackwell-class hardware through server makers after Nvidia put it on an internal "no sell" list, and Washington took about 17 months to blacklist it. Nvidia's answer is Fleet Intelligence. It began as an opt-in GPU-health service and is now a contractual condition for overseas cloud operators. This piece separates what Huang actually conceded from what lawmakers say he conceded, reconstructs the Megaspeed paper trail, and tests whether Fleet Intelligence can close the gap it was rebranded to close.
stats:
  - {label: Post-block Nvidia hardware to Megaspeed unit, value: ">$800M", note: "NYT, Oct 2025–Feb 2026"}
  - {label: "Nvidia FY25 revenue billed to Singapore", value: "18%", note: "shipments there <2%"}
  - {label: GPUs under Fleet Intelligence, value: "100k+", note: "as of 2026-11-30"}
  - {label: BIS export control officers abroad, value: "11", note: "as of July 2025"}
---

:::callout(kind=info, label="Short answer")
- **What Huang admitted:** that *systems* containing Nvidia chips are being smuggled into China, with "leakages" placed downstream of Nvidia's direct customers. He did **not** admit that Nvidia knowingly sold to a diverter, and he still says he does "not believe" Megaspeed diverted chips[^1,2,3].
- **What Megaspeed shows:** a private "no sell" list does not stop hardware that reaches a buyer through server makers. Reporting puts post-block shipments at more than $800M[^15], with a reported 50,000-unit gap in Nvidia's own reconciliation[^13]. The government's Entity List action came only on Nov 23, 2026[^12].
- **What Fleet Intelligence shows:** Nvidia's tool can attest identity and, reportedly, approximate location on Blackwell and newer parts. It cannot see a chip that never moves but is rented by a Chinese user, or the installed base of older chips[^27,32].
- **Bottom line:** enforcement still runs on after-the-fact discovery (trade records, loan filings, warranty databases, press investigations), not on controls that prevent diversion.
:::

## 1. What Huang actually conceded, and what he did not

The headline "Huang admits chip leakage" is accurate as far as it goes. The legal content of the admission, though, is narrower than the political reaction suggests. Before the Senate Banking Committee on December 3, Huang told Chairman Tim Scott: "Regretfully, I do believe that computers are being smuggled, with our chips in it"[^3,2]. He placed the problem away from Nvidia. "The leakages did not happen from Nvidia shipping our chips that were diverted to China," he said, describing them as "somewhere down the road from our customers' customers' customer"[^2]. The only concrete instance he offered was a system maker "who had employees that work to divert some computer systems"[^1].

His written statement kept the knowledge standard on belief: "It is my belief that Nvidia has not sold restricted chips to any customer it believed was diverting or would divert chips to China"[^1]. On Megaspeed specifically he said "I do not believe MegaSpeed diverted chips to China," while adding that "we want to get to the bottom of it ourselves"[^2].

:::quote(attr="Jensen Huang, Senate Banking Committee testimony, Dec 3, 2026")
Regretfully, I do believe that computers are being smuggled, with our chips in it.
:::

The wording moved between the two chambers. Huang's closed-door session with House Foreign Affairs and the Select Committee on China ran on Tuesday, December 1. His House opening statement said "Megaspeed did not divert chips to China, to the best of my knowledge" and that Nvidia "has complied with all applicable export control and national security laws"[^5]. Two days later the Senate version no longer carried that flat Megaspeed denial or the blanket compliance line. It instead rested on what Huang "believed" and added a concession about smuggling[^1]. The edit matters legally. A belief is harder to prove false than a factual assertion, and the change comes as investigators are asking what Nvidia knew.

Lawmakers describe the House session in stronger terms. Ranking Member Gregory Meeks said "Mr. Huang admitted under oath that he now agrees that some NVIDIA chips had been diverted to China." House Foreign Affairs Chair Brian Mast called it "a willful blindness to the crossroads of national security and his chips"[^4]. Select Committee Chair John Moolenaar said Huang "dropped his longstanding argument that chip smuggling is 'fake news'" and has "begun moderating his opposition to legislation"[^4,7]. No transcript of the closed session has been released, so these are characterizations by members of Congress, not Huang's own words.

### The 2025 baseline

Huang's position eighteen months ago is what makes the testimony news. In May 2025, in Taipei days before Computex, he told Bloomberg: "There's no evidence of any AI chip diversion." He argued that a Grace Blackwell system is "nearly two tonnes" and that host governments "monitor themselves very carefully"[^6]. The same week he called US export controls "a failure"[^57]. At the hearing, Senator Elizabeth Warren used that record directly: "You seem to have lied about it to the public, to the federal government, and to your investors." Huang replied: "I made statements that were truthful"[^2,8].

:::compare
- {role: "MAY 2025", name: "Huang to Bloomberg", value: "No evidence of any diversion"}
- {role: "DEC 1, 2026", name: "House statement", value: "Megaspeed did not divert, to best of knowledge"}
- {role: SUBJECT, name: "Senate, Dec 3, 2026", value: "Computers are being smuggled, with our chips"}
:::

**Counterpoint.** Huang's defense is not frivolous. A statement that there is "no evidence" can be true when made and overtaken by later evidence; Nvidia's own block on Megaspeed came only the following month[^13]. And smuggling of whole servers by third parties is consistent with his long-held claim that Nvidia itself complies with the law. Senators' attacks such as Scott's "You can be part of the clean-up crew or the cover-up crew" and Jack Reed's charge of "strategic ignorance" are rhetoric, not findings[^1].

**Why it matters.** Under the Export Administration Regulations, liability attaches to "knowledge," and that includes "an awareness of a high probability" of a fact, not just certainty[^46]. A defense built on what Huang *believed* is narrower than the legal test, which is why the documentary record on Megaspeed now matters more than his testimony.

## 2. Megaspeed: the anatomy of a suspected leak

Megaspeed is the case that turned a policy argument about smuggling into a documented supply-chain failure. It began as 7Road International, the overseas arm of a Chinese gaming and cloud company. A 2025 New York Times investigation reported that "the owners of 7Road include the Chinese central government and several local governments"[^16]. The company was renamed Megaspeed International in 2023. In November 2023 it was acquired by Swiftdata Pte Ltd, owned by Singaporean Tan Yong Pong, and Alice Huang stepped down as managing director[^10].

:::kv
- {term: Registered, def: "Singapore (incorporated 2015 as 7Road International; renamed 2023)"}
- {term: Owner after Nov 2023, def: "Swiftdata Pte Ltd (Tan Yong Pong)"}
- {term: Key operating unit, def: "Speedmatrix Sdn Bhd, Johor, Malaysia"}
- {term: Nvidia status, def: "Internal no-sell list from June 2025"}
- {term: US status, def: "Entity List, effective 2026-11-23, presumption of denial"}
- {term: Singapore status, def: "Investigation into Megaspeed and six people ongoing"}
:::

According to the joint Commerce–Justice statement as reported, Commerce began investigating Megaspeed in 2024. It asked Nvidia for its Megaspeed sales records in 2025, after which Nvidia placed Megaspeed on its "no sell" list. BIS then ran an end-use check and interviewed Alice Huang, and the Justice Department "took the lead role in the criminal investigation"[^58,13]. Nvidia says the ban took effect in June 2025 and remains in place[^13]. No charges have been announced in the United States.

Singapore has gone further on the record than Washington. Its police said on October 30, 2026 that "investigations into Megaspeed are ongoing," and that between February 2025 and July 2026 four people and four companies had been charged with defrauding server suppliers[^11]. The Ministry of Home Affairs said police and the Attorney-General's Chambers had found insufficient evidence to charge Alice Huang. She received a stern warning for knowingly giving inaccurate information, and she has been barred from re-entering the country[^9]. MHA also said she "was not investigated for espionage"[^9].

:::timeline
- {date: "2023-11", headline: "Swiftdata acquires Megaspeed", body: "Alice Huang steps down as managing director."}
- {date: "2024", headline: "Commerce probe opens", body: "Per the Nov 2026 joint Commerce–DOJ statement."}
- {date: "2025-02", headline: "Singapore server-fraud raids", body: "9 arrested, 22 locations raided."}
- {date: "2025-05", headline: "Huang: no evidence of diversion", body: "Bloomberg interview in Taipei."}
- {date: "2025-06", headline: "Nvidia no-sell list", body: "BIS end-use check follows."}
- {date: "2025-11", headline: "17,544 GB300 imported", body: "Malaysian trade records, per Bloomberg."}
- {date: "2026-02-26", headline: "Alice Huang leaves Singapore", body: "Passport returned; re-entry barred."}
- {date: "2026-11-12", headline: "Huang resigns as CEO", body: "Nvidia 8-K; reinstatement announced Nov 23."}
- {date: "2026-11-23", headline: "Entity List", body: "Seven Megaspeed-linked entities listed."}
- {date: "2026-12-03", headline: "Senate testimony", body: "Huang concedes servers are smuggled."}
:::

The Entity List rule names seven entities: Megaspeed International, Swiftdata and Apex Enterprise Solutions in Singapore, Speedmatrix, MSFusion and PT Megaspeed, and Megaspeed (Thailand). It imposes a license requirement for every item subject to the EAR, citing "significant risk of these entities being or becoming involved in the diversion of advanced computing commodities"[^12]. The rule does not mention Nvidia.

**Counterpoint.** None of this is a finding that Megaspeed diverted chips to China. The joint statement reportedly says only that crimes may have occurred, Megaspeed says there is "no evidence of any violations," and Singapore's charges concern false statements to suppliers, not US export law[^9,10]. Reporting that Alice Huang was an intelligence asset relies on anonymous sources, and Beijing calls it a pretext[^53,56].

**Why it matters.** The government's own timeline shows US officials knew enough to ask Nvidia for records in 2025[^58]. Formal legal restriction did not arrive until November 2026. For about 17 months, Nvidia's voluntary block was the main control in place.

## 3. How hardware kept flowing after "no sell"

The central enforcement lesson of Megaspeed is that a chipmaker's no-sell list governs its own invoices, not the server makers who build its chips into racks. The New York Times, using ImportGenius trade data, reported that "a Megaspeed subsidiary in Malaysia received more than $800 million in Nvidia A.I. technology … almost all of it listed as containing Blackwell chips" between October 2025 and February 2026, after the block. The Times added that "Nvidia has not explained why the shipments to Megaspeed continued"[^15].

Bloomberg, using Malaysian trade records, reportedly found that Megaspeed imported "at least 17,544 of Nvidia's GB300 chips, worth about $787m, in November 2025." It also reportedly found that the count Nvidia gave US officials of chips sold to Megaspeed through hardware partners "was 50,000 units short"[^13]. Reuters reviewed internal records and reported that Speedmatrix's largest purchases came through Aivres, a California server maker with ownership ties to Inspur, which the US blacklisted in 2023. The biggest was "an $804m order for 249 Nvidia GB300 modules in July 2025," one month after Nvidia's block[^14].

The reported dollar figures are not comparable: they mix deals, imports, purchases and projections, and server value is not chip value. Their range is still useful.

:::bars
- {label: "Reuters: deals in internal records", value: "$13.3B", pct: 100}
- {label: "The Information (via Fortune): hardware moved", value: "$7.5B", pct: 56}
- {label: "NYT 2025: first-year purchases", value: "~$2B", pct: 15}
- {label: "NYT 2026: after the no-sell block", value: ">$800M", pct: 6}
- {label: "Aivres single order, July 2025", value: "$804M", pct: 6}
:::

:::source
Reuters via The Next Web[^14]; Fortune[^10]; New York Times reposts[^16,15]. Values as reported; ARA scaling to the largest figure.
:::

The physical trail reached China. In late November Bloomberg reported Blackwell-class racks at a Shanghai site. One GB300 rack had been pledged as collateral for a Chinese bank loan, and its serial number matched a Gigabyte NVL72 in a public warranty database[^17]. Gigabyte said at a Taipei press conference that the rack was a sample shipped in late 2025 to an unnamed Malaysian customer under an export permit. It said "no one knows how the machine ended up in Shanghai" and called itself "also a victim"[^18]. Supermicro said Megaspeed "is not, and has never been, a Supermicro customer"[^19].

:::callout(kind=warn, label="Legal gap")
Before the Nov 23, 2026 listing, Megaspeed was not a restricted party. Shipments of advanced chips to Malaysia needed no BIS license until new country-wide licensing took effect on Nov 19, 2026[^48,18]. Nvidia's no-sell list was a commercial decision with no legal force over third-party server makers. So post-block shipments through server makers were not, in themselves, violations; any exposure turns on what the parties knew.
:::

BIS's May 2025 guidance closed part of that gap on paper. It warned that "ignoring a red flag may provide evidence of a 'reason to know'," and it listed red flags such as a data center that "does not or cannot affirm it has the infrastructure"[^47]. The guidance does not address server makers or distributors as a separate channel, and that is the channel Megaspeed used.

**Counterpoint.** Most post-block figures come from news organizations' reading of trade data, not from government findings. The Next Web notes it has not independently verified Bloomberg's numbers, and Reuters says the records do not show hardware reaching China[^13,14]. The Shanghai serial-number match ties the rack to its manufacturer, not to the shipper.

**Why it matters.** If the reported 50,000-unit gap holds, Nvidia could not fully reconcile where its chips went in a channel it says it was watching. That is the gap that legislation and Fleet Intelligence are both now trying to close.

## 4. The billing-versus-shipping blind spot in Nvidia's own filings

Nvidia's SEC filings show why Singapore-routed sales were hard for outsiders to read, and why the company later changed how it reports geography. In the fiscal 2025 10-K, Nvidia wrote that "Singapore represented 18% of fiscal year 2025 total revenue based upon customer billing location." It added: "Customers use Singapore to centralize invoicing while our products are almost always shipped elsewhere," and "Shipments to Singapore were less than 2% of fiscal year 2025 total revenue"[^20].

:::exhibit(num="Exhibit 1", title="Nvidia revenue billed to Singapore vs China (incl. Hong Kong)", subtitle="$ billion, billing-location basis", source="Nvidia FY2025 10-K, XBRL segment note; ARA analysis")
:::bar-chart(title="Billing-basis revenue", orientation=vertical, mode=grouped, value-unit=$, value-suffix=B)
categories: FY2023, FY2024, FY2025
Singapore: 2.29, 6.83, 23.68
China incl. HK: 5.79, 10.31, 17.11
:::
:::

Singapore billings grew more than tenfold between fiscal 2023 and fiscal 2025, from $2.29B to $23.68B, overtaking billed China revenue[^21]. In the second quarter of fiscal 2026, the last on the old basis, Singapore was 22% of revenue. Nvidia added that "over 99% of controlled Data Center compute revenue billed to Singapore was for orders from U.S.-based customers"[^22]. That figure covers only "controlled" products, so it says nothing about China-headquartered buyers of uncontrolled parts billed through Singapore.

Nvidia has since moved to geographic reporting "based on the location of the headquarters of direct customers," and its later filings recast prior years on that basis[^24,23]. Comparing fiscal 2025 on both bases shows where the Singapore billings went. China-headquartered revenue was $25.05B, against $17.11B billed in China, a difference of about $7.9B[^23,21].

:::slope(left-label="FY25 billing basis", right-label="FY25 HQ basis", unit=$B)
| Region | FY25 billing basis | FY25 HQ basis |
|---|---|---|
| United States | 61.3 | 77.5 |
| China incl. HK | 17.1 | 25.0 |
| Taiwan | 20.6 | 23.6 |
| Singapore | 23.7 | 0 |
:::

:::source
Nvidia FY2025 10-K and FY2026 10-K XBRL geographic tables[^21,23]. The two bases reconcile to the same $130.5B total.
:::

The most recent 10-Q, for the second quarter of fiscal 2027, reports China-headquartered revenue of $7.88B in the quarter, up from $3.99B a year earlier[^24]. Separately, Nvidia said on November 17 that it is "no longer shipping licensed Hopper data center products to China"[^54].

**Counterpoint.** None of this is evidence of diversion. Billing through a regional treasury hub is ordinary corporate practice, and the extra $7.9B attributed to China on the headquarters basis may reflect Chinese companies' legitimate offshore subsidiaries buying uncontrolled products. Nvidia does not say where those sales were billed.

**Why it matters.** For two years the market's main public dataset on where Nvidia hardware went was organized by invoice address. That signal could not distinguish a US hyperscaler's treasury hub from a Singapore shell buying for Johor data centers. The headquarters basis is better, but it still measures the direct customer and not, in Huang's phrase, the "customers' customers' customer."

## 5. Fleet Intelligence: what it is, and what it cannot see

Fleet Intelligence is Nvidia's main concrete answer to smuggling, and its history shows how far the company has moved. Huang told the Senate that Nvidia "developed and deployed new technology called Fleet Intelligence to help detect and prevent chip smuggling," and conceded that "no company alone can stop smuggling"[^1].

When Nvidia announced the software on December 10, 2025, it described "an opt-in, customer-installed service that monitors GPU usage, configuration and errors." It stated that "NVIDIA GPUs do not have hardware tracking technology, kill switches and backdoors"[^25]. The same day Reuters reported that the software would use "the time delay in communicating with servers run by Nvidia to give a sense of the chip's location," with accuracy comparable to internet geolocation[^30]. Nvidia never confirmed that mechanism on the record. In August 2025 its security chief had drawn a line: "optional software features, controlled by the user, are not hardware backdoors"[^31].

The product became generally available in May 2026 as a free, open-source, read-only agent[^26]. Its scope is narrow: attestation works only on Blackwell and Vera Rubin parts[^26,29]. Hopper-generation parts, which make up much of the installed base already in question, get telemetry only.

On November 30, 2026, one day before Huang's House interviews, Nvidia recast the tool as a compliance control:

:::kv
- {term: Fleet Intelligence, def: "Required for non-US neocloud providers; verifies product identity and location for BIS audits"}
- {term: Coverage, def: "Over 100,000 datacenter GPUs (as of 2026-11-30)"}
- {term: Post-shipment checks, def: "Continued customer-site verification; no frequency stated"}
- {term: Remote access, def: "Apply Commerce remote-access rules worldwide; support statutory authority"}
- {term: New roles, def: "Chief Compliance Officer; VP of Global Intelligence and National Security"}
:::

:::source
Nvidia press release, Nov 30, 2026[^28]. The Register reports Nvidia declined to answer follow-up questions and that the advanced features are limited to Blackwell, Rubin and newer[^29].
:::

### The ceiling on location verification

From first principles, latency-based location checks have a hard asymmetry. Signals in fiber cannot travel faster than light, so a relay can make a chip look farther away but never closer. That gives a round-trip time measured against a key held inside the GPU a real lower bound on distance. It does not stop three common evasion patterns. Georgetown's CSET states the core limit directly: "the system cannot detect diversion to an unauthorized user where the chip's physical location remains unchanged," and "a PLV system can only detect diversion after it has already occurred"[^32].

| Evasion pattern | Does Fleet Intelligence help? |
|---|---|
| Rack moved after a passing check | Only if the chip keeps reporting; going silent looks like an outage |
| Chinese user rents capacity in Malaysia | No; the chip never moves (now a licensing question under the Nov 2026 rule) |
| Hopper-era installed base | No attestation; telemetry only[^27] |
| Server maker sells to an unenrolled buyer | Only non-US neoclouds are required to enroll[^28] |
| Rack physically in Shanghai, still pinging | Yes, if enrolled and the signing key is intact |

Scale matters too. Nvidia's 100,000-GPU coverage figure[^28] is small next to independent estimates of smuggled volume.

:::iso
- {label: "Fleet Intelligence coverage, Nov 2026 (each = 10k GPUs)", glyph: "▪", count: 10}
- {label: "CNAS median smuggled estimate, 2024 alone", glyph: "▪", count: 14}
- {label: "Epoch median smuggled compute through 2025, H100-equivalents", glyph: "▪", count: 66}
:::

:::source
Nvidia[^28]; CNAS[^41]; Epoch AI[^45]. Units are not identical: Epoch counts H100-equivalents, CNAS counts chips.
:::

**Counterpoint.** CSET also judges location verification technically feasible and rates ping-based approaches as the most robust option, at an estimated $3.1M–$28.8M a year using owned landmark servers[^32]. The Semiconductor Industry Association calls blanket on-chip mandates "untested, and potentially infeasible"[^34]. Nvidia shipping a working version weakens that claim. China's regulator has already treated location features as a security threat: the Cyberspace Administration summoned Nvidia over alleged H20 "backdoor" risks in July 2025[^61].

**Why it matters.** Fleet Intelligence turns location from a promise into an audit log, which is real progress. But it is a contractual condition Nvidia sets, not a legal mandate. It covers new chips and one class of customer, and it is blind to the remote-rental channel. It is a detective control, not a preventive one.

## 6. An enforcement apparatus outsized by the trade it polices

The US government's enforcement record on AI chips is real but small relative to estimated volumes, and almost all of it is reactive. The largest case, announced in March 2026, charged three people tied to a US server manufacturer with diverting "at least approximately $510 million worth" of servers containing Nvidia GPUs to China. The servers came out of about $2.5B ordered by a Southeast Asian buyer, and the defendants allegedly "staged dummy servers to mislead inspectors"[^35].

:::rank-list
- {label: "Supermicro-linked diversion (SDNY), Mar 2026, alleged", value: "$510M", pct: 100, highlight: true}
- {label: "Greg Lui / Earthmade (CD Cal), Oct 2026, alleged", value: ">$300M", pct: 59}
- {label: "Operation Gatekeeper (SD Tex), guilty plea", value: "$160M", pct: 31}
- {label: "Geng & Yang / ALX (CD Cal), Aug 2025", value: "tens of $M", pct: 8}
- {label: "Tampa–Alabama ring (MD Fla), PRC funding received", value: "$3.89M", pct: 1}
:::

:::source
DOJ Office of Public Affairs releases[^35,36,37,38,39]. Values are alleged or pleaded as stated by DOJ; the Florida figure is funding received, not goods value.
:::

Operation Gatekeeper is the only case among these with a confirmed guilty plea, covering "at least $160 million worth of export-controlled Nvidia H100 and H200" GPUs[^37]. Others are indictments or complaints[^36,38,39]. Singapore's parallel action began with 9 arrests and raids on 22 locations in February 2025, charged as fraud against server suppliers rather than export violations[^40].

Against that docket, outside estimates of smuggled volume are large. CNAS estimated 2024 smuggling at "anywhere from 10,000 to several hundred thousand chips, with a median estimate of around 140,000"[^41]. The Financial Times reported at least $1B of Nvidia chips, led by the B200, entering China in roughly three months of 2025[^42]. Epoch AI's median puts smuggled compute through 2025 at about 660,000 H100-equivalents, roughly a third of China's AI compute[^45].

The people doing the policing are few. BIS had 11 export control officers stationed abroad as of July 2025[^43]. Its fiscal 2027 budget request seeks $450M and 290 new agents[^44]. CNAS noted that the profits from three smuggling cases exceeded twice BIS's enforcement budget at the time[^41].

The policy track has also moved in loops. Commerce rescinded the Biden-era AI Diffusion Rule in May 2025, before it took effect[^63]. In January 2026 it moved H200 licensing for China to case-by-case review[^64]. Then, in November 2026, it issued a rule requiring a license to supply advanced chips to foreign data centers serving more than 12 million aggregate TPP to firms headquartered in China or other D:5 countries[^48,49].

**Counterpoint.** Estimates of smuggled volume are extrapolations with very wide confidence bands. CNAS's range spans more than an order of magnitude[^41]. A budget request is not an appropriation. And prosecutions are a lagging indicator: a rise in cases may reflect better detection, not more smuggling.

**Why it matters.** The cases that exist were mostly found through audits gamed with dummy servers, trade records and tips. Eleven officers abroad cannot check end uses across Southeast Asia's data-center buildout. That is the structural reason Washington is pushing verification work onto Nvidia.

## 7. Governance, politics, and the shape of the response

The Megaspeed affair has done what years of think-tank reports did not: it has turned Nvidia from the leading opponent of chip-tracking rules into a company publicly offering compliance commitments. The corporate sequence is on the record in SEC filings. On November 12, 2026, Nvidia announced that Huang "has resigned as President, Chief Executive Officer, and a member of the Board, effective immediately," with CFO Colette Kress as interim CEO[^50]. NVDA fell about 13% at the open and closed down 4.3% that day[^60]. On November 17 the board created a National Security and Export Control Oversight Committee that meets at least quarterly[^52]. On November 23 Nvidia announced that the board had unanimously reinstated Huang. Citing "recent reporting that Mr. Huang has been the target of a foreign intelligence effort," the board said it was "confident that Mr. Huang's reinstatement poses no national security risk," citing input from "senior levels of the United States government"[^51].

That board finding rests on government assurances it does not describe. The President has publicly backed Huang, comparing his removal to "taking Babe Ruth off the Yankees"[^55], while the Justice Department's Megaspeed investigation remains open. Senator Bill Hagerty gave Nvidia "an F for corporate governance" at the hearing[^1].

On legislation, the Chip Security Act would require location verification for advanced chips. It cleared House Foreign Affairs in March 2026[^33]. It is not law. Senators Jim Banks and Dave McCormick urged adding it and three related bills to the defense authorization bill after the scandal broke[^59]. Beijing calls the spy allegations a pretext: the foreign ministry accused the US of "fabricating so-called spy narratives and using them as a pretext for imposing a technological blockade"[^56].

**Counterpoint.** Politically driven enforcement cuts both ways. The same administration opened H200 licensing for China[^64], and its top official is vouching for the executive whose company is under review. Location-verification mandates also hand China a ready-made argument that US chips contain surveillance features, which could speed its shift to domestic accelerators.

**Why it matters.** Nvidia's new compliance commitments are voluntary and can be reversed. They will outlast the news cycle only if a statute or a BIS rule makes them mandatory.

## 8. What could break the thesis

This article's thesis is that the Megaspeed record shows US AI-chip enforcement is reactive, and that Fleet Intelligence addresses only a slice of the leakage. Four lines of argument could weaken it.

**1. The "admission" may be less than it seems.** The sworn statement concerns third-party smuggling of systems. It does not concede wrongdoing by Nvidia, and the most damaging House characterizations come from a closed session with no transcript[^4]. If the board's investigation or DOJ clears Nvidia's sales process, the story becomes one of downstream criminals, which every export-control regime has.

**2. Megaspeed may not have diverted anything.** Singapore declined to charge Alice Huang[^9], Reuters found no records showing hardware reaching China[^14], and Gigabyte's rack, the strongest physical evidence, has no confirmed link to Megaspeed[^18]. If the DOJ case produces no charges, the post-block shipment figures become evidence of a weak commercial block, not of diversion.

**3. Remote rental, not smuggling, may be the main channel.** Until November 2026, Chinese firms could generally rent restricted compute in foreign data centers without violating export rules[^48]. If most Chinese access came that way, the smuggling debate, and location-tracking of chips that never move, targets the smaller problem. The November remote-access rule may matter more than Fleet Intelligence.

**4. Demand-side limits.** China blocked H200 imports in January 2026, with customs agents told the chips "are not permitted to enter China"[^62]. Huang has long argued that export controls mainly accelerate Chinese self-sufficiency[^57]. If Chinese policy, not US enforcement, determines how much Nvidia hardware China wants, leakage figures overstate what enforcement can achieve.

Against these: CSET cites estimates of more than 450,000 chips smuggled in 2024–25[^32], and Epoch puts smuggled compute at about a third of China's AI compute[^45]. The reported 50,000-unit reconciliation gap[^13] is the kind of fact that turns "downstream leakage" into a question about what Nvidia knew.

Red-team pass: 3/3 top claims unbroken. An adversarial search found no source contradicting Huang's sworn smuggling concession, the New York Times' post-block shipment figure, or the 10-K's Singapore billing share.

:::statement(attr="ARA Research")
Enforcement of AI-chip export controls is still mostly forensic. Trade records, loan collateral filings and warranty databases found the leak; a private no-sell list did not stop it, and a location-reporting tool covering about 100,000 GPUs cannot yet prevent it.
:::

:::references
- {id: 1, title: "Jensen Huang testimony focuses on affairs, China chip diversion: Live updates", url: "https://www.cnbc.com/2026/12/03/nvidia-ceo-jensen-huang-testimony-live-updates.html", source: CNBC, date: "2026-12-03"}
- {id: 2, title: "Watch Live: Nvidia CEO Jensen Huang testifies at Senate hearing on chip scandal", url: "https://www.cbsnews.com/live-updates/jensen-huang-nvidia-testimony-senate-banking-china-ai-chips/", source: CBS News, date: "2026-12-03"}
- {id: 3, title: "Jensen Huang Senate testimony on Nvidia chip smuggling", url: "https://thenextweb.com/news/jensen-huang-senate-testimony-nvidia-chip-smuggling", source: The Next Web, date: "2026-12-03"}
- {id: 4, title: "Jensen Huang admitted that Nvidia chips had been diverted to China, lawmakers say", url: "https://www.cnbc.com/2026/12/02/jensen-huang-nvidia-chips-china-testimony.html", source: CNBC, date: "2026-12-02"}
- {id: 5, title: "Huang's House opening statement on Megaspeed and Alice Huang", url: "https://cbsnews.com/news/nvidia-jensen-huang-alice-huang-congress-hearing", source: CBS News, date: "2026-12-01"}
- {id: 6, title: "Nvidia CEO sees no evidence of AI chip diversion into China (Bloomberg)", url: "https://www.freemalaysiatoday.com/category/business/2025/05/17/nvidia-ceo-sees-no-evidence-of-ai-chip-diversion-into-china", source: Free Malaysia Today / Bloomberg, date: "2025-05-17"}
- {id: 7, title: "Moolenaar: Jensen Huang has been very naive about the challenge we face from China", url: "https://chinaselectcommittee.house.gov/media/press-releases/moolenaar-jensen-huang-has-been-very-naive-about-the-challenge-we-face-from-china", source: House Select Committee on the CCP, date: "2026-12-01"}
- {id: 8, title: "Nvidia's Jensen Huang Senate hearing: live updates", url: "https://www.bostonglobe.com/2026/12/03/nation/nvidia-jensen-huang-senate-hearing-live-updates/", source: Boston Globe, date: "2026-12-03"}
- {id: 9, title: "MHA statement on Alice Huang and Megaspeed", url: "https://mothership.sg/2026/11/mha-alice-huang-megaspeed/", source: Mothership (relaying MHA), date: "2026-11-12"}
- {id: 10, title: "Megaspeed, Nvidia chips, China, Singapore and Malaysia", url: "https://fortune.com/2026/11/11/megaspeed-nvidia-chips-china-singapore-malaysia/", source: Fortune, date: "2026-11-11"}
- {id: 11, title: "Clarification statement on Wall Street Journal's article", url: "https://www.police.gov.sg/media-hub/news/2026/10/20261030_clarification_statement_on_wall_street_journals_article", source: Singapore Police Force, date: "2026-10-30"}
- {id: 12, title: "Additions to the Entity List (FR Doc. 2026-23999)", url: "https://www.federalregister.gov/documents/full_text/xml/2026/11/25/2026-23999.xml", source: Federal Register / BIS, date: "2026-11-25"}
- {id: 13, title: "Nvidia's Megaspeed ban and GB300 imports (relaying Bloomberg)", url: "https://thenextweb.com/news/nvidia-megaspeed-ban-gb300-imports-bloomberg", source: The Next Web, date: "2026-11-10"}
- {id: 14, title: "Megaspeed records show $13 billion in Nvidia deals (relaying Reuters)", url: "https://thenextweb.com/news/megaspeed-records-13-billion-nvidia-deals-alibaba-reuters", source: The Next Web, date: "2026-12-02"}
- {id: 15, title: "Warning signs at Megaspeed (New York Times, repost)", url: "https://dnyuz.com/?p=348793", source: New York Times via dnyuz, date: "2026-12-01"}
- {id: 16, title: "Megaspeed and Nvidia chips (New York Times investigation, repost)", url: "https://groups.google.com/g/i_love_taiwan/c/qrdtcLCLcKs", source: New York Times repost, date: "2025-10-09"}
- {id: 17, title: "Taiwan's Gigabyte says Nvidia server reportedly in China was shipped to Malaysia", url: "https://techcrunch.com/2026/11/30/taiwans-gigabyte-says-nvidia-server-reportedly-in-china-was-shipped-to-malaysia/", source: TechCrunch, date: "2026-11-30"}
- {id: 18, title: "Gigabyte statement on GB300 rack found in Shanghai", url: "https://focustaiwan.tw/business/202611300010", source: Focus Taiwan (CNA), date: "2026-11-30"}
- {id: 19, title: "Supermicro says Megaspeed was never a customer", url: "https://fortune.com/2026/11/13/nvidia-super-micro-jensen-huang-friend-never-megaspeed/", source: Fortune, date: "2026-11-13"}
- {id: 20, title: "NVIDIA FY2025 10-K, segment information note (R25)", url: "https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/R25.htm", source: SEC EDGAR, date: "2025-02-26"}
- {id: 21, title: "NVIDIA FY2025 10-K, revenue by billing location (R85)", url: "https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/R85.htm", source: SEC EDGAR, date: "2025-02-26"}
- {id: 22, title: "NVIDIA Q2 FY2026 10-Q, segment note (R20)", url: "https://www.sec.gov/Archives/edgar/data/1045810/000104581025000209/R20.htm", source: SEC EDGAR, date: "2025-08-27"}
- {id: 23, title: "NVIDIA FY2026 10-K, revenue by customer headquarters (R84)", url: "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/R84.htm", source: SEC EDGAR, date: "2026-02-25"}
- {id: 24, title: "NVIDIA Q2 FY2027 10-Q, segment note (R20)", url: "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/R20.htm", source: SEC EDGAR, date: "2026-08-26"}
- {id: 25, title: "Optional data center fleet management software", url: "https://blogs.nvidia.com/blog/optional-data-center-fleet-management-software/", source: NVIDIA Blog, date: "2025-12-10"}
- {id: 26, title: "Introducing NVIDIA Fleet Intelligence for real-time GPU fleet visibility", url: "https://developer.nvidia.com/blog/introducing-nvidia-fleet-intelligence-for-real-time-gpu-fleet-visibility-and-optimization/", source: NVIDIA Developer Blog, date: "2026-05-11"}
- {id: 27, title: "Fleet Intelligence agent overview", url: "https://docs.nvidia.com/fleet-intel/agent/overview/", source: NVIDIA Docs}
- {id: 28, title: "NVIDIA announces expanded national security and export controls compliance programs", url: "https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs", source: NVIDIA Newsroom, date: "2026-11-30"}
- {id: 29, title: "Nvidia makes Fleet Intelligence mandatory for overseas neoclouds", url: "https://www.theregister.com/a/5313464", source: The Register, date: "2026-11-30"}
- {id: 30, title: "Nvidia builds location verification tech that could help fight chip smuggling (Reuters)", url: "https://www.thestar.com.my/business/business-news/2025/12/11/nvidia-builds-location-verification-tech-that-could-help-fight-chip-smuggling", source: The Star / Reuters, date: "2025-12-11"}
- {id: 31, title: "No backdoors. No kill switches. No spyware.", url: "https://blogs.nvidia.com/blog/no-backdoors-no-kill-switches-no-spyware", source: NVIDIA Blog, date: "2025-08-05"}
- {id: 32, title: "Tracking AI chips", url: "https://cset.georgetown.edu/publication/tracking-ai-chips/", source: Georgetown CSET, date: "2026-09"}
- {id: 33, title: "House committee passes Chip Security Act", url: "https://chinaselectcommittee.house.gov/media/press-releases/house-committee-passes-chip-security-act", source: House Select Committee on the CCP, date: "2026-03-26"}
- {id: 34, title: "SIA statement on Chip Security Act", url: "https://www.semiconductors.org/sia-statement-on-chip-security-act/", source: Semiconductor Industry Association, date: "2026-03-02"}
- {id: 35, title: "Three charged with conspiring to unlawfully divert cutting-edge US AI technology", url: "https://www.justice.gov/opa/pr/three-charged-conspiring-unlawfully-divert-cutting-edge-us-artificial-intelligence", source: US Department of Justice, date: "2026-03-19"}
- {id: 36, title: "California man arrested for smuggling more than $300 million in export-controlled servers to China", url: "https://www.justice.gov/opa/pr/california-man-arrested-smuggling-more-300-million-export-controlled-computer-servers-china", source: US Department of Justice, date: "2026-10-01"}
- {id: 37, title: "US authorities shut down major China-linked AI tech smuggling network", url: "https://www.justice.gov/opa/pr/us-authorities-shut-down-major-china-linked-ai-tech-smuggling-network", source: US Department of Justice, date: "2025-12-08"}
- {id: 38, title: "Two Chinese nationals arrested on complaint alleging illegal shipments to China", url: "https://www.justice.gov/opa/pr/two-chinese-nationals-arrested-complaint-alleging-they-illegally-shipped-china-sensitive", source: US Department of Justice, date: "2025-08-05"}
- {id: 39, title: "US citizens and Chinese nationals arrested for exporting AI technology", url: "https://www.justice.gov/opa/pr/us-citizens-and-chinese-nationals-arrested-exporting-artificial-intelligence-technology", source: US Department of Justice, date: "2025-11-20"}
- {id: 40, title: "Three men to be charged for fraud by false representation", url: "https://www.police.gov.sg/media-hub/news/2025/02/20250227_three_men_to_be_charged_for_fraud_by_false_representation", source: Singapore Police Force, date: "2025-02-27"}
- {id: 41, title: "Countering AI chip smuggling has become a national security priority", url: "https://www.cnas.org/publications/reports/countering-ai-chip-smuggling-has-become-a-national-security-priority", source: CNAS, date: "2025-06-11"}
- {id: 42, title: "Nvidia AI chips worth US$1 billion entered China despite US curbs, FT reports", url: "https://www.bnnbloomberg.ca/business/company-news/2025/07/24/nvidia-ai-chips-worth-us1-billion-entered-china-despite-us-curbs-ft-reports/", source: BNN Bloomberg / Reuters, date: "2025-07-24"}
- {id: 43, title: "House bill would add export control officers at BIS", url: "https://exportcompliancedaily.com/article/2025/07/18/house-bill-would-add-export-control-officers-at-bis-2507170023", source: Export Compliance Daily, date: "2025-07-18"}
- {id: 44, title: "BIS looks to significantly expand enforcement in FY 2027", url: "https://www.strtrade.com/trade-news-resources/str-trade-report/april/bis-looks-to-significantly-expand-enforcement-in-fy-2027", source: Sandler, Travis & Rosenberg, date: "2026-04"}
- {id: 45, title: "How much AI compute has been smuggled into China?", url: "https://epoch.ai/publications/chip-smuggling", source: Epoch AI, date: "2026-04-29"}
- {id: 46, title: "15 CFR 772.1 — Definitions of terms (knowledge)", url: "https://www.law.cornell.edu/cfr/text/15/772.1", source: Cornell LII / eCFR}
- {id: 47, title: "US Commerce announces new export compliance expectations related to AI", url: "https://www.mayerbrown.com/en/insights/publications/2025/05/us-commerce-department-announces-new-export-compliance-expectations-related-to-artificial-intelligence", source: Mayer Brown, date: "2025-05"}
- {id: 48, title: "BIS interim final rule targets remote access to advanced semiconductors, rescinds AI Diffusion Rule", url: "https://gtlaw.com/en/insights/2026/11/bis-interim-final-rule-targets-remote-access-to-advanced-semiconductors-rescinds-ai-diffusion-rule", source: Greenberg Traurig, date: "2026-11-18"}
- {id: 49, title: "BIS issues rule addressing remote access to American super-intelligence technology", url: "https://bis.gov/press-release/bis-issues-rule-addressing-remote-access-american-super-intelligence-technology", source: Bureau of Industry and Security, date: "2026-11-16"}
- {id: 50, title: "NVIDIA announces CEO transition (8-K Ex. 99.1)", url: "https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvidiaannouncesceotransiti.htm", source: SEC EDGAR, date: "2026-11-12"}
- {id: 51, title: "NVIDIA board reinstates Jensen Huang (8-K Ex. 99.1)", url: "https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000090/nov23pressrelease.htm", source: SEC EDGAR, date: "2026-11-23"}
- {id: 52, title: "NVIDIA board establishes National Security and Export Control Oversight Committee", url: "https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Board-of-Directors-Establishes-National-Security-and-Export-Control-Oversight-Committee/default.aspx", source: NVIDIA Investor Relations, date: "2026-11-17"}
- {id: 53, title: "Nvidia CEO Jensen Huang's affair with alleged Chinese spy: a timeline", url: "https://techcrunch.com/2026/12/01/nvidia-ceo-jensen-huangs-affair-with-alleged-chinese-spy-a-timeline", source: TechCrunch, date: "2026-12-01"}
- {id: 54, title: "Nvidia halts China AI chip shipments despite US approval", url: "https://www.foxbusiness.com/fox-news-tech/nvidia-halts-china-ai-chip-shipments-despite-us-approval", source: Fox Business, date: "2026-11-18"}
- {id: 55, title: "Trump compares Nvidia's Jensen Huang to baseball great", url: "https://foxnews.com/politics/trump-compares-nvidia-jensen-huang-baseball-great-protect-geniuses", source: Fox News, date: "2026-11-29"}
- {id: 56, title: "China says US fabricating Nvidia spy claims to justify tech blockade", url: "https://www.aljazeera.com/news/2026/11/12/china-says-us-fabricating-nvidia-spy-claims-to-justify-tech-blockade", source: Al Jazeera, date: "2026-11-12"}
- {id: 57, title: "Jensen Huang talks AI export controls", url: "https://www.tomshardware.com/tech-industry/semiconductors/jensen-huang-talks-ai-export-controls", source: Tom's Hardware, date: "2025-05-26"}
- {id: 58, title: "US investigates Megaspeed over Nvidia chips", url: "https://thehill.com/policy/technology/6224649-us-investigates-megaspeed-nvidia-chips/amp/", source: The Hill, date: "2026-11-16"}
- {id: 59, title: "Sens. Banks and McCormick urge Congress to add AI chip export bills to defense bill", url: "https://political.org/2026/11/30/sens-banks-and-mccormick-urge-congress-to-add-four-ai-chip-export-bills-to-defense-bill-after-megaspeed-scandal/", source: Political.org, date: "2026-11-30"}
- {id: 60, title: "Nvidia CEO Jensen Huang resigns: live updates", url: "https://www.cnbc.com/2026/11/12/nvidia-jensen-huang-ceo-live-updates.html", source: CNBC, date: "2026-11-12"}
- {id: 61, title: "Beijing summons Nvidia over alleged H20 backdoors", url: "https://www.theregister.com/2025/07/31/beijing_nvidia_backdoors/", source: The Register, date: "2025-07-31"}
- {id: 62, title: "China blocks Nvidia's H200 AI chips despite US export approval (Reuters)", url: "https://www.businessday.co.za/world/international-companies/2026-01-14-china-blocks-nvidias-h200-ai-chips-despite-us-export-approval/", source: BusinessDay / Reuters, date: "2026-01-14"}
- {id: 63, title: "Department of Commerce announces rescission of Biden-era AI Diffusion Rule", url: "https://www.bis.gov/press-release/department-commerce-announces-rescission-biden-era-artificial-intelligence-diffusion-rule-strengthens", source: Bureau of Industry and Security, date: "2025-05-13"}
- {id: 64, title: "Revision to license review policy for advanced computing commodities (FR Doc. 2026-00789)", url: "https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm", source: Federal Register, date: "2026-01-15"}
:::
