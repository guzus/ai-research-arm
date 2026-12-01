---
title: "THE AGI AWARENESS POST"
kicker: "Your Daily Artificial Intelligence Briefing"
date: "December 1, 2026"
edition: "All Sources Edition"
volume: "2026"
number: "335"
deck: "An interactive newspaper edition generated from the daily AI digest."
---

:::paper-index
- label: "Lead"
  target: "#lead-top-story"
- label: "Stories"
  target: "#briefs-stories"
- label: "Signals"
  target: "#meter-signal-mix"
:::

:::lead(id="lead-top-story", label="Top Story", title="Anthropic releases four theoretical lattice-cryptography papers")
the lead paper (283 pages) gives a quasi-polynomial quantum algorithm against the module lattices under ML-KEM and ML-DSA, found by an internal Claude model and checked with a Lean 4 formalization. The 21-member Cryptography Incident Review Group (CIRG) calls the attack "galactic": at ML-KEM-512 it costs far more than 2^1000 quantum operations, and Anthropic says there are no practical consequences for today's systems (ARA Generative Research; Twitter: @AndrewCurran).

OpenAI proposes limits on superintelligence: OpenAI published two principles for keeping people in control, and Sam Altman said capability limits relative to humans should rise only as confidence in safety grows. OpenAI also disclosed that it paused training and evaluation of its most capable models in September (Twitter: @OpenAI, @sama).

Anthropic delays next Claude pretraining six weeks: per @AndrewCurran's reading of a new Dario Amodei essay, the run moves from November to January to make room for security and alignment work. That puts two frontier labs publicly arguing for slowing down on the same day (Twitter: @AndrewCurran).

Claude Security now runs as a GitHub Action: it reviews pull requests for vulnerabilities, can block merges and triages SARIF scanner findings. Separately, Claude Code Projects expanded to Team and Enterprise plans (Twitter: @ClaudeDevs).
:::

:::briefs(id="briefs-stories", title="Stories", columns=2)
- headline: "Anthropic's lattice papers turn the rumor into a narrower result"
  tag: "Breaking"
- headline: "CIRG says keep migrating to post-quantum cryptography"
  tag: "Breaking"
- headline: "Press tied the result to ML-KEM before release"
  tag: "Breaking"
- headline: "\"Claude Opus 5.6\" leak videos remain rumor only"
  tag: "Models"
- headline: "Anthropic's monthly roundup still tops its channel"
  tag: "Models"
- headline: "Two frontier labs argue for pacing on the same day"
  tag: "Policy"
- headline: "A new model for disclosing AI-found cryptanalysis"
  tag: "Policy"
- headline: "No new arXiv digest since 2026-11-22; the lane has not updated"
  tag: "Research"
- headline: "The lead lattice paper approximates SVP within a linear factor"
  tag: "Research"
- headline: "Three companion papers strengthen unstructured lattices"
  tag: "Research"
:::

:::news-meter(id="meter-signal-mix", title="Signal Mix")
- label: "Breaking news"
  value: 75
  display: "3 items"
  tone: hot
- label: "Model releases"
  value: 75
  display: "3 items"
  tone: watch
- label: "Research highlights"
  value: 80
  display: "4 items"
  tone: research
- label: "Funding and compute"
  value: 75
  display: "3 items"
  tone: market
:::

:::quote(label="Quote of the Day")
"We need limits on how smart superintelligence can get relative to people." — Sam Altman (@sama), 30 November 2026
:::
