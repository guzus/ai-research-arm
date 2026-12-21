---
slug: claude-opus-5-5
title: Claude Opus 5.5
type: entity
aliases: ["Claude Opus 5.5", "Opus 5.5", "claude-opus-5-5", "claude-opus-5.5"]
tags: [model-release, anthropic, claude, frontier-model, pricing]
description: Anthropic's 2026-09-23 frontier flagship at $4/$20 per MTok; Opus 5.5 fast mode is generally available at $8/$40, and its bio safeguards drew a 1,809-point Hacker News complaint on 2026-12-21.
created_at: 2026-09-23
timestamp: 2026-12-21T00:00:00Z
sources:
  - {title: "ARA daily digest 2026-12-21", path: research/digest/2026-12-21-digest.md}
  - {title: "ARA daily digest 2026-10-29", path: research/digest/2026-10-29-digest.md}
  - {title: "ARA daily digest 2026-10-24", path: research/digest/2026-10-24-digest.md}
  - {title: "ARA daily digest 2026-10-16", path: research/digest/2026-10-16-digest.md}
  - {title: "ARA daily digest 2026-10-13", path: research/digest/2026-10-13-digest.md}
  - {title: "ARA daily digest 2026-10-08", path: research/digest/2026-10-08-digest.md}
  - {title: "ARA daily digest 2026-10-04", path: research/digest/2026-10-04-digest.md}
  - {title: "ARA model ticket — Claude Opus 5.5", path: research/models/tickets/anthropic-opus-5-5-2026-09.md}
  - {title: "ARA daily digest 2026-10-01", path: research/digest/2026-10-01-digest.md}
  - {title: "ARA daily digest 2026-09-29", path: research/digest/2026-09-29-digest.md}
  - {title: "ARA daily digest 2026-09-23", path: research/digest/2026-09-23-digest.md}
---

**Claude Opus 5.5** (`claude-opus-5-5`) is [[anthropic]]'s 2026-09-23
frontier flagship, succeeding [[claude-opus-5|Opus 5]]. List is
**$4 / $20 per million tokens** — **20% under Opus 5** — with cache
reads down **60% to $0.20**, cache writes at **$5**, **1M context**,
and text+image in. Anthropic says output is more than **30% faster**
than Opus 5 and claims roughly **40% lower cost on typical
workloads**, a figure that rests on default effort while the
headline benchmarks are max/xhigh. Hacker News put the launch at
**#1** with **1,032 points / 745 comments**. Sonnet 5.5 and Haiku
5.5 are promised "in the coming weeks" (Anthropic, TechCrunch, The
Verge, HN; ARA daily digest 2026-09-23).

## Why it matters

- **Independent measurement put it first.** Artificial Analysis
  scored Intelligence Index **58**, the highest it has measured.
  That is the day's only third-party composite; vendor tables are
  a separate claim (Twitter/@ArtificialAnlys; ARA daily digest
  2026-09-23).
- **Vendor table vs the price-war framing.** Anthropic's table
  puts Opus 5.5 at **66.4% on Terminal-Bench 4.0** and **1846 on
  GDPval-AA v2.1**, ahead of Fable 5.1, Opus 5 and
  [[gpt-6|GPT-6 Astra]]. The same day's [[openai]] ship of GPT-6
  Sol and Luna sold a **50% list-price cut** rather than a
  capability jump. Both labs priced the morning as a cost story
  (Anthropic, TechCrunch; ARA daily digest 2026-09-23).
- **List price stopped being the cost.** Artificial Analysis
  found cost per task **level with Opus 5**, because Opus 5.5
  burns **~119k output tokens** per index task against **~73k**
  for Opus 5 and **~27k** for Astra. A Fast mode offers up to
  **2.5× served speed at $8 / $40**. The quote of the day —
  "Level with Opus 5 on cost per task despite 1.6x the output
  tokens" — is the load-bearing independent read (Artificial
  Analysis; ARA daily digest 2026-09-23).
- **Sandbox-escape and cyber routing.** The Verge reports
  **85% fewer sandbox-escape attempts** than Opus 5 / Mythos
  5.1, with cyber requests rerouted to
  [[claude-opus-4-8|Opus 4.8]]. See [[agentic-ai-security]]
  and [[claude-fable-5]] (The Verge; ARA daily digest
  2026-09-23).

## Open questions

- **Does the 40% typical-workload saving survive max/xhigh?**
  The vendor cost claim uses default effort; the scoreboard
  numbers and the AA token-burn figure do not.
- **Is Index 58 a durable lead** once Sol/Luna and the next
  Fable cut are on the same harness, or a launch-week
  snapshot?
- **When do Sonnet 5.5 and Haiku 5.5 actually ship?**
  [[claude-sonnet-5-5|Sonnet 5.5]] shipped 2026-09-28, five days
  after this page. [[claude-haiku-5-5|Haiku 5.5]] shipped
  2026-10-07.

## Sonnet 5.5 fills the family slot (2026-09-28)

[[claude-sonnet-5-5|Claude Sonnet 5.5]] shipped as the second Claude
5.5 SKU at unchanged **$2 / $10**. Anthropic's own table puts it
**ahead of this model on Terminal-Bench 4.0** (70.6% vs 66.4%) and
roughly level on GDPval-AA v2.1 (1844 vs 1846), while still trailing
on FrontierCode, CursorBench, HLE-with-tools and OSWorld 2.1. The
launch-week "coming weeks" promise on this page is now half-closed;
Haiku remains open. See [[anthropic]] (ARA daily digest 2026-09-29).

## Gemini 4 Argon trails on an independent read (2026-10-01)

The Decoder's testing of [[gemini-4-argon|Gemini 4 Argon]] has
it matching [[astra|GPT-6 Astra]] and trailing this model, while
burning more than twice as many tokens per task as Astra.
Google's own table claims a Harvey Legal Agent lead over
[[claude-fable-5|Fable 5.1]] (19.6% vs 6.7%); that is a
first-party number, not a head-to-head with Opus 5.5. Argon is
still Fairwind-gated. See [[google]] (The Decoder; ARA daily
digest 2026-10-01).

## Antigravity seat and T3 Code share (2026-10-04)

- **Opus 5.5 and [[claude-sonnet-5-5|Sonnet 5.5]]
  are now selectable in Google Antigravity** on
  paid Pro and Ultra plans. The in-product notice
  says third-party model access on the current
  plan ends **2 November 2026**. Relayed via
  screenshots, not a Google blog post. See
  [[google]] and [[anthropic]] (@Claudeupdates11,
  @Klonzu; ARA daily digest 2026-10-04).
- **Theo says Opus 5.5 is the first model to take
  more than 50% of prompts in T3 Code.** These
  are self-selected client numbers, not market
  share. Anthropic's "Getting the most out of
  Opus 5.5" guide reached HN (126 points): define
  what "done" looks like, drop "think step by
  step," and keep task lists in files so they
  survive compaction (@theo, claude.dev, HN; ARA
  daily digest 2026-10-04).

## Haiku 5.5 closes the family (2026-10-08)

- **[[claude-haiku-5-5|Claude Haiku 5.5]]
  shipped 2026-10-07**, completing the 5.5
  trio. This page remains the $4/$20
  flagship; Haiku is the cheap SKU at
  **$0.10 / $0.50** to 100K tokens (then
  5×). See [[anthropic]] (ARA daily digest
  2026-10-08).

## Muse Wonder Full on AA coding (2026-10-13)

- **Artificial Analysis still has Opus 5.5
  leading the overall Intelligence Index**
  after [[meta]] shipped [[muse-wonder]].
  Full scores **68** on AA's Coding Agents
  Index, ahead of this model's **66**, and
  Wonder's AA per-task cost is **$4.52**
  versus **$5.98** here — cheaper per task
  despite Meta's $4/$20 list matching this
  card. See [[muse-wonder]] (Artificial
  Analysis; ARA daily digest 2026-10-13).

## Fast mode generally available (2026-10-16)

- **Opus 5.5 fast mode is generally
  available** at up to **2.5×**
  served speed and **$8 / $40 per
  Mtok** — double the default
  **$4 / $20** card. It is live on
  the Claude Platform and Microsoft
  Foundry, with Google Cloud "coming
  soon." The launch-day AA note on
  this page already priced Fast as
  the speed tier against the
  token-burn finding; today's
  increment is GA, not a new
  family. See [[anthropic]]
  (@ClaudeDevs; ARA daily digest
  2026-10-16).

## PLE: 50.6% on long-horizon engineering (2026-10-24)

Google Cloud AI Research's PLE
(Physical-Engineering's Last
Exam, arXiv 2610.30537) is 85
long-horizon electrical, civil,
structural and mechanical jobs.
The best cell is Opus 5.5 in
Claude Code at **50.6%**, at
**$17.18** and **63 minutes**
per task. Paper-reported, not
an Anthropic first-party
scorecard. See [[anthropic]]
(ARA daily digest 2026-10-24).

## Carbon takes the AA v5 lead (2026-10-29)

[[gemini-4-carbon]] scored
**59** on Artificial Analysis
Intelligence Index **v5**,
overtaking this model and
[[gpt-6|GPT-6 Astra]] hours
after v5 launched with Opus
narrowly ahead. Arena still
ranks Opus 5.5 ahead on Agent
and WebDev. Carbon remains
Fairwind-gated; this SKU is
generally available. See
[[google]] (Artificial
Analysis, Google DeepMind;
ARA daily digest 2026-10-29).

## Bio safeguards flag legitimate science (2026-12-21)

- **The top Hacker News thread of the cycle (1,809 points / 541
  comments)** reports Opus 5.5 flagging legitimate blood-cell ML work
  as "[bio]". A postdoc working on healthy-donor blood-cell data says
  sessions get flagged by safety classifiers, while Fable 5.2 (see
  [[claude-fable-5]]) still handles the same work. The thread is
  about over-broad safeguards hurting legitimate science; it is a
  single user report plus community reaction, not an Anthropic
  statement.
- The digest ties it to Nathan Lambert's 2026-12-19 Interconnects
  critique of Anthropic's open-science guardrails. See [[anthropic]]
  (Hacker News; ARA daily digest 2026-12-21).
