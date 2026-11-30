---
eyebrow: REPORT · SOLANA MEV
domain: crypto
title: "Optimistic Spam, Deleted Lookup Tables and Watching Agents: What a Solana LST Arbitrage Duel Does and Does Not Prove"
deck: One searcher's account of an arms race on Solana is a single anecdote. The protocol, the infrastructure market and the agent-security literature say which parts generalize.
lede: |
  In a post dated 30 November 2026, as read through a third-party mirror, the Solana operator @ospopen says a rival with a faster shred feed beat his liquid-staking-token (LST) arbitrage, and that the rival's AI agent then copied his transactions and lookup table and recovered within minutes of his deleting it.[^1,2] A second account, @0xpsyche1, distills three lessons: move decision logic on-chain and send ahead of predictable events, treat MEV as an agent-versus-agent contest, and isolate permissions with a signer whitelist.[^1] This article tests each lesson against protocol documentation, academic measurement and incident reports, as of 2026-11-30.
stats:
  - {label: Bot tx failure rate (Solana), value: 58.43%, note: "vs 6.22% for humans"}
  - {label: Jito protocol revenue, value: $1.28M, note: "Q2 2026, -45% QoQ"}
  - {label: Probabilistic search on Base, value: 23%, note: "of arb activity, 95% of spam"}
  - {label: Net profit per AI zero-day exploit, value: $109, note: "SCONE-bench sweep"}
---

:::callout(kind=info, label="Direct answer")
- **The anecdote is one-sided and unverified.** Everything about the duel comes from one participant's post; the rival, the on-chain transactions and the profit figures are not published in the thread.[^2]
- **Lesson 1 (spam ahead of the event) is well supported as a strategy class,** but the evidence says it is an infrastructure-and-fee contest, not a clever-code one.[^3,5,4]
- **Lesson 2 (agent versus agent) is plausible and thinly evidenced.** The best measurement we found says cheaper code creates more entrants, while winning still depends on private order flow, latency and capital.[^20]
- **Lesson 3 (permission isolation) is the strongest.** A reported 2026 incident drained roughly $7.5M from a famous Ethereum bot through its own approvals, not a key leak.[^19]
:::

## 01. What the thread actually asserts

**Thesis: the seed is a first-person field report plus an AI-assisted summary, and only part of it is checkable.** The original post says the operator ran an on-chain LST strategy, that a rival with better infrastructure and a shred feed about 100 ms faster took the profits, and that he changed his code and won some trades back.[^2] He then reports the rival copied his transactions and his address lookup table (ALT), that he deleted the ALT so the rival's transactions would fail, and that the rival's AI agent, monitoring his wallet around the clock, adapted within minutes.[^2] He fell back to blind spam while running his own AI against the rival.[^2]

The second post turns this into three lessons and claims a rival's ALT change can be parsed, rebuilt on-chain and redeployed in about 10 minutes.[^1] That "10 minutes" figure is the commentator's, not a measurement; the original post says "within minutes" and shows one screenshot.[^1,2] The second post also closes by disclosing that its own paragraph was written by a Gemini-branded model, a reminder that the summary layer is machine-written and not independent corroboration.[^1]

| Claim in thread | Who says it | Independent check found |
|---|---|---|
| Rival had a ~100 ms faster shred feed | @ospopen[^2] | Plausible: vendors claim tens to 100+ ms gains,[^11] but no measurement of this pair |
| Rival copied txs and ALT | @ospopen[^2] | Mechanically possible; ALTs are public on-chain[^6] |
| Rival AI agent adapted in minutes | @ospopen[^2] | No public case found; agents as MEV actors are modelled, not documented[^21] |
| ALT rebuilt in ~10 minutes | @0xpsyche1[^1] | Not verifiable |

**Counterpoint:** a single operator's account of a loss is exactly where attribution to "AI" is cheapest; a rival could equally be a human-run scripted bot with good alerts. **Why it matters:** the rest of this article treats the thread as a hypothesis generator, not as evidence.

## 02. The shred race: where the 100 ms actually comes from

**Thesis: the cited edge is an infrastructure product market that changed under searchers' feet this autumn.** Shreds are the pieces from which Solana blocks are assembled, and Jito's ShredStream fed them to nodes straight from producing validators. Chainstack's own ten-minute, single-node test reported 37% more slots in the optimal timing window and three times fewer missed slots.[^14] That is a vendor's short test, not a benchmark of arbitrage profit.

Jito ended ShredStream on 5 September 2026 and pointed users to DoubleZero Edge.[^14,12] Edge, announced in public beta on 16 April 2026, is a paid multicast feed of Solana shreds over a private fibre network; its launch claims were an average edge of about 6 ms, up to 20 ms in Europe and 80 ms in the US under congestion, and over 100 ms in Asia (all company-reported).[^11] Triton's May 2026 write-up says Edge wins about 90% of races when a DoubleZero-connected leader produces shreds, but it was "Written with DoubleZero" and Triton runs Edge, so it is not independent.[^13] On 9 September DoubleZero removed unauthorized retransmitters and claimed a 70%-plus lead over all competitors, a self-reported scoreboard figure; one removed party publicly disputed the removal.[^12]

:::timeline
- {date: "2026-04-16", headline: "DoubleZero Edge public beta", body: "Multicast shred feed over private fibre; Jito among participants."}
- {date: "2026-05-20", headline: "Triton write-up", body: "Claims Edge wins ~90% of races for connected leaders; co-written with DoubleZero."}
- {date: "2026-09-05", headline: "Jito ShredStream ends", body: "Users pointed to DoubleZero Edge."}
- {date: "2026-09-09", headline: "Unauthorized retransmitters removed", body: "DoubleZero claims 70%+ lead; disputed by one party."}
- {date: "2026-10-21", headline: "Alpenglow Votor live", body: "Epoch 1064, slot 459,653,000; Anza targets 150 ms finality."}
:::

The structural point is that the "better infrastructure" the operator lost to is now a subscription with a paywall, and the enforcement action in September shows its owners are actively policing free-riding.[^12] Alpenglow's Votor replaced TowerBFT on 21 October at slot 459,653,000, but Rotor, which would replace Turbine's shred propagation, is not scheduled, so the shred path that searchers race on has not yet been redesigned.[^15]

**Counterpoint:** all of the latency figures come from parties that sell or participate in the product.[^11,13,12] **Why it matters:** if the first lesson is "change architecture instead of shaving milliseconds," it is partly an admission that the millisecond market is now expensive and contested.

## 03. Lookup tables: why "delete the ALT" buys minutes, not victory

**Thesis: an ALT is a public compression dictionary, so copying it is cheap and deleting it is a speed bump.** Solana transactions are limited to 1,232 bytes of packet data; a lookup table holds up to 256 addresses so a transaction can reference accounts by one-byte index instead of 32-byte key, at a cost of 34 bytes per table referenced.[^6] Tables are append-only, new entries need one slot to warm up, and signers cannot be loaded through a table.[^6] A route-heavy arbitrage transaction plausibly needs such a table, so a rival that reads yours would save real work (ARA inference).

:::kv
- {term: "Max addresses per table", def: "256 (u8 index)"}
- {term: "Transaction packet data", def: "1,232 bytes"}
- {term: "Cost per table lookup", def: "34 bytes + 1 byte per index"}
- {term: "Warm-up for new entries", def: "1 slot"}
- {term: "Mutability", def: "Append-only; deactivate then close"}
- {term: "Signers via table", def: "Not allowed"}
:::

Deleting is not instantaneous. The design proposal says a table can be deactivated at any time but remains usable until the deactivation slot leaves the slot-hashes sysvar; only then can it be closed.[^6] That grace period exists precisely so in-flight transactions are not censored.[^6] So the operator's deletion could only strand a rival's transactions that referenced a table which had already been fully closed, or force the rival to rebuild; it does not prevent the rival from reading the replacement table once he deploys it. This is consistent with the thread's own result: the rival recovered.[^2]

**Counterpoint:** the thread does not say whether the operator deactivated or closed the table, so the actual disruption window is unknown.[^2] **Why it matters:** table-level sabotage is a tempo tactic; durable advantage has to come from something the rival cannot read off the chain.

## 04. Optimistic spam: the evidence for blind sending

**Thesis: probabilistic spam is both widespread and rational on cheap, fast chains, and it is a fee-and-latency contest.** In a study of more than 1.5 billion failed Solana transactions across over 72 million blocks, classified bots failed 58.43% of their transactions (about 453.5M failed against 322.6M successful) versus 6.22% for classified humans.[^3] The largest error category, "price or profit not met," was 47.99% of failures, a proxy for arbitrage that did not clear; failed transactions also sit deeper in blocks (median position 592 versus 529).[^3] By ARA arithmetic on the paper's table, classified bots are about 30% of all failures, because many accounts were unclassified.[^3]

:::compare
- {role: BOTS, name: "Classified bots", value: "58.43% fail"}
- {role: HUMANS, name: "Classified humans", value: "6.22% fail"}
- {role: SUBJECT, name: "Failed price/profit checks", value: "47.99% of failures"}
:::

Helius's introduction to Solana MEV states that over 50% of Solana transactions are failed arbitrages that are still positive expected value because fees are low; the page is undated and its nearby data is from early 2024, so treat it as dated.[^4] On Base, a 2026 model and classifier from Flashbots-affiliated authors finds probabilistic search is 23% of arbitrage activity but 95% of spam and 20% of gas, and that Flashblocks and higher fee floors disfavor broad probabilistic scanners.[^5]

:::bars
- {label: "Share of arbitrage activity", value: "23%", pct: 23}
- {label: "Share of Base gas", value: "20%", pct: 20}
- {label: "Share of spam", value: "95%", pct: 95}
:::

The on-chain-decision variant in the thread's first lesson, where the contract decides at execution whether the trade is profitable and reverts otherwise, is the cheap-failure design these papers describe: an attempt that fails the profit check costs fees, not capital.[^3,5] That is an inference from the mechanism, not a claim either paper makes about LST epoch trades.

**Counterpoint:** spam is not free at scale. Helius's own framing depends on low fees, and the Base paper shows regime changes can eject the strategy.[^4,5] **Why it matters:** the lesson holds only while the fee floor and block ordering stay as they are.

## 05. The LST epoch trade and the shrinking tip pool

**Thesis: epoch-boundary LST repricing is a deterministic event, which is why it attracts spam, but the Jito-side revenue pool that funded it is much smaller than in early 2025.** Jito documents the jitoSOL rate as total pool lamports divided by pool token supply; staking rewards are applied at each epoch boundary, about every two days, and MEV rewards are handled by TipRouter from a snapshot at the epoch's final slot.[^8] The rate is therefore a step function known in advance, which is the "predictable event" the second post cites.[^1] The article does not claim any dollar size for this specific trade; we found no public estimate and the thread gives none.[^2]

What changed is the surrounding MEV market; protocol revenue and tip volume are separate measures. Jito's protocol revenue fell to about $1.28M in Q2 2026, down 45% from Q1 2026 and from a $26.1M peak in Q1 2025; tip volume of about $9.9M roughly halved while transactions stayed near 1.045 billion, and BAM reached 33% of Solana stake with Harmonic around 21%.[^9]

:::slope(left-label="Q1 2025", right-label="Q2 2026", unit="$M")
| Item | Q1 2025 | Q2 2026 |
|------|------|------|
| Jito protocol revenue | 26.1 | 1.28 |
:::

By ARA arithmetic that is a roughly 95% decline over five quarters, and the summary's own headline is that tip extraction and transaction count have stopped moving together.[^9]

**Counterpoint:** the source is a secondary summary of a paid advisory report, and revenue is a protocol take, not searcher profit.[^9] **Why it matters:** more spam into a smaller tip volume plausibly means thinner margins for every entrant, human or agent.

## 06. Are agents really the new competitors?

**Thesis: agents demonstrably lower the cost of writing and exploiting contracts, but the public evidence that they win MEV auctions is thin.** Anthropic's SCONE-bench of 405 historically exploited contracts found ten models produced working exploits for 207 (51.11%), worth $550.1M in simulation, with exploit revenue on 2025 problems doubling roughly every 1.3 months.[^16] Run live on 2,849 recently deployed contracts, two models found two novel zero-days worth $3,694; the GPT-5 sweep cost $3,476, about $1.22 per run, leaving $109 average net profit per exploit.[^16] The A1 paper reports a 63% success rate on the VERITE benchmark, tested on 36 real contracts, with up to $8.59M extracted per exploit, and an economic model in which attacking becomes profitable near $6,000 of exploit value versus about $60,000 for defenders to break even.[^17]

:::rank-list
- {label: "SCONE-bench: share of 405 contracts exploited", value: "51.1%", pct: 51, highlight: true}
- {label: "Post-cutoff problems exploited", value: "55.8%", pct: 56}
- {label: "A1 success on VERITE benchmark", value: "63%", pct: 63}
:::

None of this is MEV competition. The closest dataset is AIDA (November 2026), which pairs an AI-outage registry with 5,041,034 verified MEV transactions: active arbitrage addresses quadrupled between late 2024 and late 2026, sandwich attackers declined, the top fifty addresses still handled two thirds of trades, and outages delayed new bot deployments while deployed bots kept running.[^20] Its stated conclusion is that cheaper code lowers the barrier to building MEV contracts while winning execution still depends on private order flow, latency and capital.[^20] A September 2026 modelling paper treats agents as both extractors and MEV targets and finds moderate randomization cuts exposure by over 50%, but it is a modelling and backtest paper on 23,000 historical swaps, not an incident record.[^21]

The Ethereum concentration data points the same way: three searchers captured about three quarters of CEX-DEX arbitrage volume and value, and searcher profit depends on builder integration.[^18] On Solana, a cluster study found HumidiFi-invoking transactions were net-positive 62.3% of the time versus 21.0% otherwise, a roughly 3x gap within one 12-address cluster that the report frames as association, not causation, with profit measured only as a wrapped-SOL balance change, not a fully netted account.[^10]

:::bars
- {label: "Top-3 share of CEX-DEX arb value (Ethereum)", value: "~75%", pct: 75}
- {label: "Net-positive txs with HumidiFi (cluster)", value: "62.3%", pct: 62}
- {label: "Net-positive txs without HumidiFi", value: "21.0%", pct: 21}
:::

**Counterpoint:** an agent that rewrites a bot within minutes still needs a faster feed and a venue edge to win; the paper that comes closest says so itself.[^20,10] **Why it matters:** the plausible reading of the thread is "agents compress the code-maintenance loop," not "agents win auctions."

## 07. Permission isolation: the lesson with real incident data

**Thesis: an arbitrage contract that anyone can drive is a liability, and a 2026 incident shows the attack surface is the bot's own logic.** In June 2026 an attacker drained about $7.5M from the bot associated with jaredfromsubway.eth. The Block, citing Blockaid, reports the bot was baited by 66 counterfeit tokens imitating WETH, USDC and USDT; it granted approvals to attacker-controlled helper contracts, left 16 live WETH allowances of about 92.16 WETH each, and a coordinator contract later withdrew in one transaction.[^19] Blockaid said it was not a phishing attack, a private-key compromise or a flaw in a widely used DeFi protocol; a claim of $15M loss came from an account commentators flagged as likely an impersonator.[^19]

This supports the thread's third lesson in spirit: authority separation (a strict signer whitelist, minimal approvals) addresses the class where the executor can be induced to act. It does not speak to the specific case in the thread, where the leak was information (public transactions and a public table), not authority.[^6,19] No reporting we found shows the Ethereum attacker used an LLM.[^19]

**Counterpoint:** a signer whitelist protects against third parties calling your contract; it does nothing against a rival reading your public transactions.[^6] **Why it matters:** the permission lesson and the copy lesson are separate defenses with separate threat models.

## 08. What could break the thesis

**Thesis: four independent weaknesses could invalidate the thread's framing.**

- **Evidence base.** The core narrative is one operator's account with an AI-written gloss; no on-chain transactions, profit figures or rival identity are provided.[^1,2]
- **Cause of the loss.** The thread attributes the loss to an agent, but the public Solana evidence we found measures venue access and feed latency, not agent quality, so the attribution is untested.[^10,11]
- **Strategy half-life.** The Base paper shows fee floors and ordering changes can eject spam strategies, and Alpenglow plus a later Rotor could alter the shred race itself.[^5,15]
- **Vendor-sourced latency.** DoubleZero's 70% and Triton's 90% figures come from participants and have not been replicated independently.[^12,13]

Red-team pass: the three top claims tested (Jito revenue collapse, ShredStream shutdown on 5 September, 58.43% bot failure rate) were unbroken. The thread's own content could be read only through a third-party mirror, and a later verifier fetch of the X post failed, so it remains unconfirmed against the original.

:::note
The seed posts were read through a public mirror, not the authenticated CLI. Quoted paraphrases are ARA's wording. Volatile figures are as of 2026-11-30 unless dated otherwise.
:::

:::references
- {id: 1, title: "@0xpsyche1 — three lessons from the LST arbitrage thread", url: "https://x.com/0xpsyche1/status/2127321739936080022", source: "X", date: "2026-11-30"}
- {id: 2, title: "@ospopen — on-chain LST strategy versus a rival's AI agent", url: "https://x.com/ospopen/status/2127272545728835589", source: "X", date: "2026-11-30"}
- {id: 3, title: "Why Does My Transaction Fail? A First Look at Failed Transactions on the Solana Blockchain", url: "https://arxiv.org/abs/2504.18055", source: "arXiv", date: "2025-04-25"}
- {id: 4, title: "Solana MEV: An Introduction", url: "https://www.helius.dev/blog/solana-mev-an-introduction", source: "Helius"}
- {id: 5, title: "To Wait or To Probe: Arbitrage Competition on High-Throughput Blockchains", url: "https://arxiv.org/abs/2606.00720", source: "arXiv", date: "2026-08-04"}
- {id: 6, title: "Versioned Transactions and Address Lookup Tables (design proposal)", url: "https://docs.anza.xyz/proposals/versioned-transactions", source: "Anza docs"}
- {id: 8, title: "JitoSOL technical FAQs", url: "https://www.jito.network/docs/jitosol/faqs/technical-faqs/", source: "Jito Network"}
- {id: 9, title: "Jito Q2 2026: protocol revenue falls 45% to $1.28M as BAM reaches 33% of Solana stake", url: "https://solanacompass.com/news/jito-q2-2026-protocol-revenue-falls-45-to-128m-as-bam-reaches-33-of-solana-stake", source: "Solana Compass", date: "2026-08-10"}
- {id: 10, title: "A tiny cluster of Solana bots unlocked a 3x trading advantage by routing through one proprietary protocol", url: "https://cryptoslate.com/a-tiny-cluster-of-solana-bots-unlocked-a-3x-trading-advantage-by-routing-through-one-proprietary-protocol/", source: "CryptoSlate", date: "2026-08-02"}
- {id: 11, title: "DoubleZero rolls out Edge, a low-latency onchain data delivery service", url: "https://www.theblock.co/post/397715/doublezero-rolls-out-edge-a-low-latency-onchain-data-delivery-service-on-its-global-fiber-depin-infrastructure", source: "The Block", date: "2026-04-16"}
- {id: 12, title: "DoubleZero removes unauthorized shred retransmitters, claims 70%-plus lead", url: "https://solanacompass.com/news/doublezero-removes-unauthorized-shred-retransmitters-claims-70-plus-lead-over-all-competitors", source: "Solana Compass", date: "2026-09-11"}
- {id: 13, title: "Rethinking the network beneath the blockchain", url: "https://blog.triton.one/rethinking-the-network-beneath-the-blockchain/", source: "Triton One", date: "2026-05-20"}
- {id: 14, title: "How to improve Solana RPC latency with ShredStream", url: "https://chainstack.com/how-to-improve-solana-rpc-latency-with-shredstream/", source: "Chainstack", date: "2026-09"}
- {id: 15, title: "Solana Alpenglow is live on mainnet as Anza retires TowerBFT at slot 459,653,000", url: "https://solanacompass.com/news/solana-alpenglow-is-live-on-mainnet-as-anza-retires-towerbft-at-slot-459653000", source: "Solana Compass", date: "2026-10-21"}
- {id: 16, title: "AI agents find $4.6M in blockchain smart contract exploits (SCONE-bench)", url: "https://www.anthropic.com/research/smart-contracts", source: "Anthropic", date: "2025-12-01"}
- {id: 17, title: "AI Agent Smart Contract Exploit Generation (A1)", url: "https://arxiv.org/abs/2507.05558", source: "arXiv", date: "2026-01-12"}
- {id: 18, title: "Measuring CEX-DEX Extracted Value and Searcher Profitability", url: "https://arxiv.org/abs/2507.13023", source: "arXiv", date: "2025-08-03"}
- {id: 19, title: "jaredfromsubway.eth bot drained in counter-MEV honeypot", url: "https://www.theblock.co/post/405464", source: "The Block", date: "2026-06-21"}
- {id: 20, title: "AIDA: An AI Outage Registry with Evidence from On-Chain MEV", url: "https://arxiv.org/abs/2611.01656", source: "arXiv", date: "2026-11-04"}
- {id: 21, title: "When AI Agents Meet MEV: Cross-Chain Arbitrage in the Agentic Economy", url: "https://arxiv.org/abs/2609.17897", source: "arXiv", date: "2026-09-15"}
:::
