---
slug: ai-cryptanalysis-restrictions
title: AI Cryptanalysis Restrictions
type: theme
aliases: ["Anthropic cryptanalysis ban", "AI-crypto security policy", "Claude cryptography ban"]
tags: [policy, cryptography, usage-policy, ai-safety]
description: Anthropic's Usage Policy, effective 2026-12-08, bans using Claude to develop new attacks on widely deployed cryptography; cryptographers push back while the NSA reportedly fears AI-enabled code-breaking.
created_at: 2026-12-09
timestamp: 2026-12-09T00:00:00Z
sources:
  - {title: "ARA daily digest 2026-12-09", path: research/digest/2026-12-09-digest.md}
---

**What changed.** [[anthropic]]'s Usage Policy, effective 2026-12-08, prohibits
using Claude to break widely deployed cryptography or to develop "novel or
improved techniques" against factoring, discrete logs and lattice schemes
(RSA, elliptic curves, post-quantum lattices). Implementation work, teaching and
explaining published results stay allowed. It follows the 2026-12-05 joint
statement from Anthropic and [[openai]] promising stronger safeguards against
helping attack widely used cryptography (TechCrunch, The Verge, The Decoder,
Simon Willison; ARA digest 2026-12-09).

## Why it matters
- **Capability-gated policy moves into pure math.** Earlier gating focused on
  cyber exploitation ([[claude-fable-5]], [[gpt-5-6]] Cyber tiers; see
  [[agentic-ai-security]]). This extends restriction to a research field itself.
- **Pushback from researchers.** "Un cri de Coeur chiffre" argues that
  restricting LLM use in crypto research is harmful (196 HN points). The same
  day the NYT reported the NSA fears AI could threaten encryption.
- **Defensive side moves too.** [[hugging-face]] rolled out post-quantum SSH on
  the Hub within the same day.

## Open questions
- How "novel or improved techniques" is enforced and classified in practice.
- Whether other labs adopt matching clauses; no primary source for that yet.
- Interaction with [[federal-ai-policy]] and any government role: none stated in
  today's inputs.
