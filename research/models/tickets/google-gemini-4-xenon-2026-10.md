---
slug: google-gemini-4-xenon-2026-10
title: "Gemini 4 Xenon — rumored Google model beyond Gemini 4 Carbon"
company: "Google / DeepMind"
model: "Gemini 4 Xenon (rumored)"
status: closed
status_note: |
  Single-source leak relay (@Its_lakshya_ai, 2026-10-30 13:09 UTC). It claims a model named Gemini 4 Xenon
  that would beat Anthropic's unreleased Claude Fable 5.5 and push several benchmarks near their limits. The
  post also invokes recursive self-improvement and says it could be served at around $2 input / $10 output per
  1M tokens. The post itself says none of this is verified.

  The only first-party-adjacent hint (per @RyanYanBuilds) is Gemini researcher Zachary Nado's "Gemini
  [redacted] isn't yet here though", posted in reply to a comment about an unreleased Claude model. It gives no
  name, benchmark or date. The review calls claims that it beats Carbon or shows RSI an overreach of what Nado
  said.
expected: "TBD — no date, artifact or Google statement."
labels:
  - frontier-model
  - rumor
  - google
verification: unverified
sources:
  - https://x.com/Its_lakshya_ai/status/2116155634240696697
  - https://x.com/RyanYanBuilds/status/2116126460033540551
created_at: 2026-10-30
updated_at: 2026-12-10
closed_at: 2026-12-10
closed_reason: stale-rumor-unverified
history:
  - ts: 2026-10-30
    change: "Created — RUMORED / unverified. @Its_lakshya_ai relays a leak naming Gemini 4 Xenon as a model beyond Gemini 4 Carbon: claimed to beat Claude Fable 5.5, priced around $2/$10 per 1M tokens, with RSI framing. The post itself says it is unverified. The only adjacent hint is Gemini researcher Zachary Nado's 'Gemini [redacted] isn't yet here though' (via @RyanYanBuilds), which names nothing. No artifact, so rumored."
  - ts: 2026-12-10
    change: "Closed — stale-rumor-unverified (was rumored / unverified). No primary source or second corroboration has appeared since the last entry on 2026-10-30, well past the ~15-cycle threshold. Status note and history are preserved; open a successor ticket if first-party evidence surfaces."
---
Opened because the name is now circulating as a distinct artifact after Gemini 4 Argon
([[google-gemini-4-2026-09]], released) and Gemini 4 Carbon ([[google-gemini-4-carbon-2026-10]],
announced, gated). It follows the same element-codename pattern.

The evidence is weak. One relay account makes the specific claims (beats Claude Fable 5.5, ~$2/$10 pricing,
"RSI"). The one named Google person, Zachary Nado, said only that an unnamed Gemini "isn't yet here".
@RyanYanBuilds' review warns that some of the current Gemini speculation traces back to the same few posts.

Advance to in-testing on a concrete artifact (console/quota listing, SDK string, arena codename tied to
Xenon). Advance to confirmed on a Google or DeepMind statement. Close as stale-rumor-unverified if nothing
corroborates it within ~15 cycles.
