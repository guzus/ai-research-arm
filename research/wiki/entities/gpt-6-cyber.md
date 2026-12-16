---
slug: gpt-6-cyber
title: GPT-6 Cyber
type: entity
aliases: ["GPT-6 Cyber", "GPT 6 Cyber", "Dynamic Weird Machine Programming"]
tags: [openai, cybersecurity, exploit-generation, vendor-claim]
description: OpenAI's cyber-defender GPT-6 variant; an OpenAI-run case study says it got code execution against an NGINX HTTP/2 bug in every trial by adapting at runtime, single-source and unreproduced.
created_at: 2026-12-16
timestamp: 2026-12-16T00:00:00Z
sources:
  - {title: "ARA daily digest 2026-12-16", path: research/digest/2026-12-16-digest.md}
---

**GPT-6 Cyber** is the cyber-focused variant of [[gpt-6|GPT-6]], following the
gated defender line started by [[gpt-5-6|GPT-5.6-Cyber]]. On 2026-12-16 [[openai|OpenAI]]
published a case study ("Dynamic Weird Machine Programming") on it.

## What was reported

- The model got **code execution against an NGINX HTTP/2 vulnerability in every
  trial** by reading leaked heap state mid-run and choosing its next step at
  runtime. A scripted exploit consistently failed on the same bug.
- OpenAI argues defenders should **re-score "hard to exploit" bugs**, proposing
  impact = exploitation reliability × exposed systems × their importance. Its
  line: "An attacker may no longer need to create a single exploit that works
  across every configuration."
- A third-party summary says F5 shipped fixes in NGINX 1.31.9 and 1.30.7; check
  that against F5's advisory before relying on it.

## Caveats

This is a **single-source vendor demo** with no independent reproduction. The
same digest notes Allstate attributing an outage to AI-driven attacks and a new
attack class aimed at coding agents. See [[agentic-ai-security]] for the wider
storyline (OpenAI blog, @OpenAI, @extrapolatorai, TechCrunch; ARA daily digest
2026-12-16).
