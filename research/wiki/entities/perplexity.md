---
slug: perplexity
title: Perplexity
type: entity
aliases: ["Perplexity AI", "Perplexity Computer", "pplx-decider-27b", "pplx-decider"]
tags: [search, agents, ai-application, funding, decision-model]
description: AI search-and-agent company; raised at a $35B valuation with Nvidia joining (2026-12-15) and published findings that a strong-plus-cheap model pair beats automatic routers on agent tasks.
created_at: 2026-08-25
timestamp: 2026-12-15T00:00:00Z
sources:
  - {title: "ARA daily digest 2026-12-15", path: research/digest/2026-12-15-digest.md}
  - {title: "ARA daily digest 2026-10-17", path: research/digest/2026-10-17-digest.md}
  - {title: "ARA daily digest 2026-10-02", path: research/digest/2026-10-02-digest.md}
  - {title: "ARA daily digest 2026-09-16", path: research/digest/2026-09-16-digest.md}
  - {title: "ARA daily digest 2026-09-06", path: research/digest/2026-09-06-digest.md}
  - {title: "ARA daily digest 2026-08-26", path: research/digest/2026-08-26-digest.md}
  - {title: "ARA daily digest 2026-08-25", path: research/digest/2026-08-25-digest.md}
  - {title: "ARA model ticket — NVIDIA/Perplexity investment talks", path: research/models/tickets/nvidia-perplexity-investment-2026-08.md}
  - {title: "ARA daily digest 2026-08-13", path: research/digest/2026-08-13-digest.md}
---

**Perplexity** is the AI search-and-agent company whose **Perplexity Computer**
workflow-automation agent has become its revenue engine — and whose growth
trajectory just landed it in [[nvidia|NVIDIA]]'s crosshairs as an equity
investment target.

## Why it matters

- **NVIDIA opens equity talks above $30B (2026-08-25).** Per The Information,
  NVIDIA is in **talks to invest in Perplexity at a valuation above $30B** — a
  **>50% step-up from the last round** — in a deal that "may even include a new
  technology licensing agreement." The reported business justification is
  revenue: **annualized revenue up from under $250M at the start of 2026 to
  over $750M**, attributed largely to adoption of **Perplexity Computer**. Two
  caveats govern the sourcing: circulating revenue figures differ by roughly
  4×, so **the valuation is the only sourced number**; and the deal is **talks,
  not a signed round**, with no term sheet or company statement (The
  Information via Twitter/X; ARA daily digest 2026-08-25).
- **The position it would complete.** Inside a single week NVIDIA is reported
  to have licensed [[poolside|Poolside]]'s training stack, raised AI-server
  prices ~17%, and now to be buying equity in an application-layer company
  that rents its compute — the "owning both sides of the invoice" structure
  this wiki trades as the [[ai-capex]] financing pattern. If the revenue
  figure holds, it is also the sharpest datapoint yet on **agent products
  converting to revenue**, not just model capability.
- **The Nemotron precedent (2026-08-13).** NVIDIA already distributes through
  Perplexity: **Nemotron 3.5 Lightning went live on the Perplexity Agent API**
  at $0.0115/$0.17 per million tokens — the cheapest widely-distributed
  agent-model rate card of the cycle — making Perplexity the routing-layer
  outlet for NVIDIA's open-weights play (ARA daily digest 2026-08-13). See
  [[open-weights]] and the analogous routing-layer repricing tracked on
  [[openrouter]].

## Open questions

- **The revenue gap.** $250M → $750M annualized in ~7 months is the entire
  justification for a 50–60% valuation step-up, and it is as yet unsourced —
  the valuation is the only firm number on the table.
- **A technology license over a check?** The Information's framing has the
  conversation "moved off a license-and-hire and onto a check" — whether the
  equity stake carries a licensing component (as in the Poolside structure)
  is unresolved.

## NVIDIA co-launches the local agent runtime — and gifts a DGX Station (2026-08-26)

- **"Portable Computer" ships: orchestrator, subagents and harness all local on
  DGX Spark (2026-08-26).** Perplexity and [[nvidia|NVIDIA]] shipped
  **Portable Computer**, an agent stack running **entirely locally on DGX
  Spark** — orchestrator, subagents and harness — with the shipping model list
  in the **27B-class tier (PPLX 27B, Qwen 3.8 27B, Nemotron 3.5 Lightning
  "coming soon")**. The commercial read is explicit: this is **"the good-enough
  local tier as a supported product, not frontier capability leaving the
  cloud"** — the local-inference answer to the data-residency demand side of
  [[ai-capex]], and the same distribution logic as the Nemotron-on-Agent-API
  precedent on this page (ARA daily digest 2026-08-26).
- **NVIDIA gifted Perplexity a DGX Station (2026-08-26).** Per Perplexity's
  CEO, **NVIDIA gifted the company a DGX Station** the same day — a gesture
  datapoint on the equity-talk relationship (see the 2026-08-25 >$30B entry
  above), consistent with NVIDIA deepening the customer relationship beyond a
  check (ARA daily digest 2026-08-26).

## Perplexity Computer opens Astra and Fable seats (2026-09-06)

CEO Aravind Srinivas posted that **Perplexity Computer now runs
[[astra|GPT-6 Astra]] and [[claude-fable-5|Claude Fable]]** for Pro
and Max subscribers (03:39–03:41 UTC). **Comet was not listed as
live** in that cycle. This is the seat opening promised on the
Astra launch day, not a new product. See [[astra]] (Twitter; ARA
daily digest 2026-09-06).

## Ninth Circuit: the CFAA covers persons, not agents (2026-09-16)

The Ninth Circuit issued the **first circuit opinion on agentic AI
under the CFAA**. In *Amazon v. Perplexity*, the court vacated the
injunction: "it was the user who 'accessed' [[amazon]]'s computers,
with the help of Perplexity's AI agent," and the CFAA "contemplates
access by a person," not a tool, "however advanced it is." Narrow
and fact-specific — contract and tort claims are still live below.
See [[federal-ai-policy]] and [[agentic-ai-security]] (ARA daily
digest 2026-09-16).

## pplx-decider-27b and the Decisions API (2026-10-02)

- **Perplexity open-sourced pplx-decider-27b** and shipped a
  Decisions API at **$0.04 per million input tokens with free
  output**. It was the third open decision-model release in a day,
  after Cloudflare's Apache-2.0 Clef / Clef-flash and AutoTrust's
  JEV-27B-VL; [[amazon|AWS]] also released Strands Decider 2B. All
  quality claims so far are self-reported. See [[jev]] and
  [[open-weights]] (Twitter, TechCrunch, HN 334 pts; ARA daily
  digest 2026-10-02).
- **HN priced the "free output" claim as omission.** Commenters
  called "decision model" a rebrand of discriminative classifiers,
  and one priced Jev at **$12.60 versus Clef at $72 per million
  300-token decisions**. Treat the wave as a product-category
  contest, not a verified quality ranking (Hacker News; ARA daily
  digest 2026-10-02).

## Argon for all users; decider v1.2 (2026-10-17)

- **Perplexity rolled
  [[gemini-4-argon|Gemini 4 Argon]]
  out to all users**, citing
  **0.802** on its own WANDR
  benchmark against **0.735** for
  [[astra|GPT-6 Astra]]. WANDR is
  first-party, not an independent
  composite (ARA daily digest
  2026-10-17).
- **pplx-decider v1.2 (27B) and
  decider-flash (4B)** shipped at
  **2¢ and 1¢ per M tokens**, a
  follow-on to the 2026-10-02
  27B drop. TechCrunch reports
  [[jev]] is Vercel's
  fastest-adopted model ever in
  the same decision-model wave
  (ARA daily digest 2026-10-17).

## $35B round with Nvidia; strong-plus-cheap beats routers (2026-12-15)

- **Perplexity raised at a $35B valuation, with [[nvidia|Nvidia]] joining
  the round** — the equity stake that was "in talks" above $30B on
  2026-08-25 now shows up as a closed raise, at a higher mark. The
  digest gives no round size or lead (TechCrunch, The Decoder; ARA daily
  digest 2026-12-15).
- **Perplexity published findings that pairing a strong model with a
  cheap one beats automatic routers on agent tasks.** This is
  first-party research, relevant to the routing economics tracked on
  [[openrouter]] and the orchestration thesis of [[sakana-ai]], whose
  Fugu Max v2 shipped the same day (The Decoder; ARA daily digest
  2026-12-15).
