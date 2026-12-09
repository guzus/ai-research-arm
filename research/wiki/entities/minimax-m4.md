---
slug: minimax-m4
title: MiniMax-M4
type: entity
aliases: ["MiniMax-M4", "MiniMax M4", "MiniMax Sparse Attention 2"]
tags: [minimax, open-weights, moe, long-context]
description: MiniMax's 2.74T-parameter open MoE (66B active, 1M context) described in arXiv 2612.11484, with RL specialists merged by on-policy distillation and Ascend 950DT inference.
created_at: 2026-12-09
timestamp: 2026-12-09T00:00:00Z
sources:
  - {title: "ARA daily digest 2026-12-09", path: research/digest/2026-12-09-digest.md}
  - {title: "MiniMax-M4 technical report", url: "https://arxiv.org/abs/2612.11484"}
---

**MiniMax-M4** is the successor line to [[minimax-m3]] and [[minimax-m3-1-flash]].
Per the technical report (arXiv 2612.11484) it is a **2.74T-parameter open MoE
with 66B active parameters and a 1M-token context**. It uses MiniMax Sparse
Attention 2 and SSD-offloaded KV caches. RL specialists are merged through
multi-teacher on-policy distillation, and inference runs on Huawei Ascend 950DT
(ARA digest 2026-12-09).

## Why it matters
- Another Chinese lab shipping frontier-scale [[open-weights]] on domestic
  silicon, in the context of [[federal-ai-policy]] pressure on PRC models.
- Compare [[moonshot-kimi-k3]] (2.8T / 104B active).
- Benchmark results and licence terms are not in today's inputs.
