---
eyebrow: REPORT · SOFTWARE · AI AGENTS
title: "Forma, the '800x smaller Blender': what a 953 MB denominator, an archived 1.1 MB snapshot and a one-task Mistral run do and do not prove"
deck: A tweet announced a 1.1 MB Rust rewrite of Blender for AI agents. The repository behind it is real, fast and already partly corrected by its own users. The headline ratios are another matter.
domain: software
lede: |
  On 2 December 2026 at 19:02 UTC, the account @WrongNebula posted a video and a claim: a Rust rewrite of Blender, about 1.1 MB, "800x smaller", 77x faster, 100x less RAM, up to 15.5x fewer tokens, "made by agents, for agents" [^1]. The post gathered roughly 8,200 likes and 11,700 bookmarks [^1]. The repository, forma, had been created 53 minutes earlier [^4]. This article reads the repository's own README, benchmark and verification reports, issue tracker and release notes, then places the numbers beside independent facts about Blender, bpy and the code-CAD tools an agent could use instead.
stats:
  - {label: Stars within about 27 h, value: "4,527", note: "at fetch, 2026-12-03 evening UTC or later"}
  - {label: Tweet size claim, value: "1.1 MB", note: "README now says 1.7-1.8 MB"}
  - {label: Tweet RAM claim, value: "100x", note: "README now says 16-36x"}
  - {label: Token claim "up to", value: "15.5x", note: "12-model total is 3.49x"}
---

## 01. The answer in five lines

The tweet's thesis is that a purpose-built, agent-facing geometry engine can replace headless Blender for a class of tasks at a tiny fraction of the cost. The evidence supports a narrower and more interesting claim than the one tweeted.

:::kv
- {term: "Is the project real?", def: "Yes. A GPL-3.0 Rust repository created 2026-12-02 with a CLI, a WASM package and an MCP server exposing four tools [^2,3,4]."}
- {term: "Is the speed claim sound?", def: "For the native binary, probably: an outside issue reporter reproduced about 14 ms and byte-identical output [^10]. A second outside reviewer could not build the native binary and measured about 7x on the npm/WASM build [^23]."}
- {term: "Are the size and RAM ratios sound?", def: "No, not as tweeted. The 1.1 MB and 2.16 MB figures come from an archived v0.2 snapshot; an outside measurement found 2.2 MB (1.8 MB stripped) and 13.5 MB, and the owner revised the README the same night; a further outside run measured 72 MB against 471 MB (6.5x) on the WASM build [^6,10,11,23]."}
- {term: "Is 15.5x a representative token saving?", def: "No. It matches a single-task Mistral run; the 12-model total is 3.49x on completion tokens and about 2.3x on total API tokens [^3,5]."}
- {term: "Is it a Blender rewrite?", def: "No. It is a polyhedral mesh kernel; rigging, animation, baking and a PBR renderer are out of core scope [^8]."}
:::

The rest of the article takes each ratio apart, asks whether the comparison is fair to Blender, asks what an agent would actually choose between, and ends with what would break this reading.

## 02. Where each tweeted number comes from

The tweet gives five ratios. Every one of them can be traced to a file in the repository, and none of them traces to the repository's current README.

### The chronology matters

:::timeline
- {date: "2026-12-02 18:09 UTC", headline: "Repository created", body: "created_at 2026-12-02T18:09:07Z; default branch main, language Rust, GPL-3.0 [^4]."}
- {date: "2026-12-02 19:02 UTC", headline: "Tweet posted", body: "Rust rewrite of Blender, 1.1 MB, 800x smaller, 77x faster, 100x less RAM, up to 15.5x fewer tokens [^1]."}
- {date: "2026-12-02 23:32 UTC", headline: "Issue #12 filed", body: "An outside user measures a 2.2 MB binary and 13.5 MB peak RAM and questions the 'B-rep' wording [^10]."}
- {date: "2026-12-02 23:48 UTC", headline: "Issue #12 closed", body: "Closed 16 minutes after filing; the owner cites two commits released in v0.4.1 [^10,11]."}
- {date: "2026-12-03 20:55 UTC", headline: "Latest push at fetch time", body: "pushed_at 2026-12-03T20:55:43Z, with 64 open issues and PRs counted by the API [^4]."}
:::

The tweet was posted roughly four and a half hours before the first outside measurement, and the corrections landed in the repository, not in the tweet. Anyone quoting the tweet is therefore quoting a pre-correction state.

### Size: 800x versus 530x

The README's current headline table lists Blender at 953 MB and Forma at "~1.7–1.8 MB native, ~0.8 MB WASM", a ratio the table gives as about 530x [^3]. The tweeted 800x is what 953 MB divided by 1.2 MB yields; 1.2 MB is the figure in the repository's own "About" description ("A 1.2 MB pure-Rust rewrite of headless Blender") [^4]. Issue #12's author built commit `75961be` on Linux x86_64 and found the release binary was "2.2 MB, or 1.8 MB stripped, not 1.2 MB", noting that 1.2 MB corresponds to `forma.wasm` [^10]. The archived verification report lists a "1.1 MB binary" against 953 MB [^6]. So the tweeted 1.1 MB is the v0.2 number, and the repository's current measured native size is about 1.7 to 2.2 MB depending on stripping [^3,10,11].

A second wrinkle: PR #4 recorded that the npm package's `wasm/forma.wasm` was 542,545 bytes while main's was 593,003 bytes, a stale artifact predating documented features [^9]. An outside reviewer who installed version 0.4.2 from npm measured the WASM file at 769,256 bytes (0.77 MB), consistent with the README's "about 0.8 MB" but not with the tweeted 1.1 MB [^3,23]. Size claims for a repository that had 70 commits within a day or so of creation are a moving target, which is the reason to date them [^2].

### RAM: 100x versus 16-36x

The verification report records "2.16 MB peak RSS" against Blender's 223 MB [^6]; that ratio is about 103x, which is the tweeted "100x". Issue #12 measured the flange example at 13.5 MB [^10]. The owner's reply put the README at "6.1 MB on macOS arm64" and "13.5 MB on Linux x86_64", and the README now states 16x to 36x [^3,11]. The headline ratio shrank by a factor of three to six after one outside measurement. A separate outside run on the npm/WASM build, on a four-core Xeon with Blender 5.3 and the README's flange example, measured 72 MB against 471 MB, about 6.5x [^23]. RAM ratios therefore depend heavily on which build is measured and what the Blender arm loads.

### Tokens: where 15.5x comes from

The README says "up to 15.5×" without explanation [^3]. Its per-model table shows the maximum reduction belongs to Mistral Large 4 at 15.47x, going from 10,270 to 664 completion tokens, and that row covers one paired task: `flange_plate`, 1-shot Forma against 3-turn bpy, before a provider HTTP 400 ended the run [^3,5]. The second-best figure is a Hy4-flash run at 14.03x, with reasoning set to none rather than low [^3].

The 12-model total is 294,661 completion tokens for bpy against 84,551 for Forma, a 3.49x reduction [^3]. On total API tokens the totals are 395,846 against 171,788, and the extended report puts that at 2.30x [^3,5]. The headline "up to" is therefore the maximum of a set that includes an n=1 row. The outside reviewer ran one Codex agent task per tool and found Forma used more input tokens (184,916 against 84,065) with similar output tokens (1,872 against 1,677) and near-identical wall time, and says that sample of one proves nothing either way [^23].

:::rank-list
- {label: "mistral-large-4-0 (n=1 task)", value: "15.47x", pct: 100, highlight: true}
- {label: "hy4-flash (reasoning none)", value: "14.03x", pct: 91}
- {label: "claude-opus-5.5", value: "12.77x", pct: 83}
- {label: "gpt-6.2-astra", value: "6.09x", pct: 39}
- {label: "grok-4.7", value: "5.25x", pct: 34}
- {label: "gpt-6.2-sol", value: "5.02x", pct: 32}
- {label: "gemini-4-hydrogen", value: "3.64x", pct: 24}
- {label: "claude-haiku-5.5", value: "3.05x", pct: 20}
- {label: "qwen4-max", value: "3.04x", pct: 20}
- {label: "gemini-4-neon", value: "2.82x", pct: 18}
- {label: "glm-5.4", value: "2.28x", pct: 15}
- {label: "deepseek-v4.1-flash", value: "1.94x", pct: 13}
:::

:::note
Completion-token reduction, bpy tokens divided by Forma tokens, per the README's cross-lab table at low reasoning, six tasks per model unless noted. Model names are as the README states them [^3].
:::

The distribution is the useful object. Eleven of twelve rows sit between 1.9x and 14x, and the median is near 4x. Counting total API tokens rather than completion tokens, GLM-5.4 moved the wrong way, from 9,380 to 11,632 [^3]. A token saving is real on average and uneven by model, which is what one expects when the benefit is that the model writes a 115-token pipe expression instead of a 644-token Python script [^3].

### Speed: 77x is plausible for the native binary, 7x was measured on WASM

The README gives 1,306.8 ms for Blender's cold-start eval plus GLB export and 16.9 ms for Forma, a 77x gap (89x on a batch flange at 5.4 ms) [^3]. Issue #12's author, using their own Linux build, wrote that the speed claim held at about 14 ms and that output was byte-identical across runs [^10]. A second outside reviewer could not build the native binary, so the 77x figure went unverified, and measured about 0.12 s against 0.83 s (roughly 7x) on the npm/WASM build with five runs each [^23]. What the README times is a cold process start of a full application against a minimal static binary: that is a startup comparison between two different kinds of program, not an equal-workload comparison (my characterisation; the archived verification report is itself a v0.2 snapshot and says its figures predate later features) [^3,6].

:::callout(kind=info, label="Reading the table")
Three of the five tweeted ratios (size, RAM, tokens) were revised, qualified or unsupported by the repository's own later documents within a day. The speed ratio was reproduced for the native binary by one outside user and measured at about 7x on WASM by another. The 800x figure is the 1.2 MB description string divided into 953 MB.
:::

## 03. Is 953 MB the right denominator?

The thesis of this section: the ratio is accurate arithmetic against an install nobody would ship to an agent.

The README's baseline is "stock headless Blender 5.3.0 (`bpy`)" at a 953 MB install [^3]. That is a footprint of an unpacked full application, not the artifact a pipeline pulls. The `bpy` 5.3.0 wheel on PyPI, released 10 November 2026, is 427.5 MB for Linux x86-64, 356.3 MB for Windows x86-64 and 254.5 MB for macOS ARM64, and requires CPython 3.13 exactly [^12]. The blender.org Linux download for 5.1.2, dated 19 May 2026, is listed at 378 MB [^21]. The honest size ratio for "what I download and run" is therefore roughly 200x to 250x against the wheel (427.5 MB over 1.8 MB is about 240x), not 800x, and 953 MB is the on-disk expansion.

None of this makes the order of magnitude wrong. A 1.8 MB static binary against a 250 to 400 MB download is two orders of magnitude, and the right framing is that the compared things are not the same kind of program [^10,12]. Blender carries a renderer, sculpting, animation, a video sequencer, a Python runtime and its add-on ecosystem. The relevant question for an agent is not "which is smaller" but "does the subset I need fit in the smaller thing."

:::slope(left-label="Blender-side figure", right-label="Forma-side figure", unit=MB)
| Item | Blender | Forma |
|------|---------|-------|
| README install vs native binary (stripped) | 953 | 1.8 |
| PyPI Linux wheel vs native binary (stripped) | 427.5 | 1.8 |
| blender.org Linux 5.1.2 download vs native | 378 | 1.8 |
:::

:::source
Blender 953 MB: forma README [^3]. Wheel: PyPI [^12]. Download: blender.org [^21]. Forma 1.8 MB stripped native: issue #12 and README [^10,3].
:::

The other denominator concern is process cost. Cold-start timing for bpy includes interpreter start, add-on registration and scene creation. A long-lived Blender process, as in the popular MCP integration, pays that once. That integration runs an add-on socket server inside a live Blender and exposes twelve tools, including `execute_blender_code` and viewport `look` [^13]. For an agent making dozens of edits per session, the amortised comparison is edit latency inside a warm process, which the repository's cold-start table does not measure. The README gives the benchmark's invocation details nowhere: the extended report documents no Blender flags, no Python version and no RAM or size measurement method [^5].

## 04. How the benchmark was built, and what it can bear

The thesis: the benchmark is a useful smoke test that the author designed around the tool being tested, and it reads as a lead, not a result.

### Design

The cross-lab study uses twelve models from nine labs, six tasks (`flange_plate`, `pipe_tee`, `beveled_enclosure`, `hex_nut`, `subdiv_mug`, `pedestal_bowl`), up to three turns, at low reasoning effort, and checks output independently with `trimesh` and `scipy`: Chamfer distance, Hausdorff-99, generalised winding-number volumetric IoU, and watertight and non-manifold checks [^3,5]. A separate 12-task, four-family, 144-trial suite and a reasoning-effort sweep over four models complete the set [^3]. The tasks are exact-dimension prismatic parts with holes, bevels, shells and one subdivision mug, which are precisely what a polyhedral boolean kernel with semantic selectors is built for.

### Headline results

The aggregate over 67 paired trials gives Pass@1 of 55.2% for bpy and 67.2% for Forma, Pass@3 of 79.1% against 95.5%, and mean IoU 0.768 against 0.944 [^3]. The 12-task suite gives Pass@1 and Pass@3 of 68.8% and 85.4% for bpy against 81.2% and 97.9% for Forma, median code tokens of 644 against 115, and mean IoU 0.8421 against 0.9814 [^3].

:::slope(left-label="bpy", right-label="Forma", unit="%")
| Metric | bpy | Forma |
|--------|-----|-------|
| Pass@1, 67 paired trials | 55.2 | 67.2 |
| Pass@3, 67 paired trials | 79.1 | 95.5 |
| Pass@1, 12-task suite | 68.8 | 81.2 |
| Pass@3, 12-task suite | 85.4 | 97.9 |
:::

:::source
forma README benchmark tables [^3]. Author-run; not independently reproduced as of 2026-12-04.
:::

### What the extended report does not document

The extended report states the scope, the task list, the turn limit and the verification method, and cites a raw log at `bench/results/matrix_trials.jsonl` [^5]. It does not document the prompts for either arm (so it is unknown whether bpy received an API cheat sheet while Forma received its spec), the content of retry feedback, temperature, seeds, or how reasoning levels were set, and it has no limitations section [^5]. It cites both 67 paired trials in one aggregate and 254 paired matrix trials elsewhere, and its per-model denominators are uneven [^5].

### Specific threats

First, the Forma arm moved during the study. A footnote says Haiku's 3/6 Pass@1 rose to 6/6 after "ring-preserving bevel fixes" in v0.2 and later releases (the extended report's text and table disagree on the earlier figure) [^3,5]. Fixing the tool against failures observed in the benchmark is ordinary engineering, and it also means the benchmark is partly a development set. Nothing equivalent could be done for bpy.

Second, the arms were not symmetric in turns in at least one case: the Mistral row is described as 1-shot Forma against 3-turn bpy [^3]. Third, the 79.1% to 95.5% gap is a Pass@3 comparison, and Pass@1, the number that matters for an agent that cannot see its own failure, is 55.2% against 67.2% [^3].

Fourth, tokens are not cost. The reasoning-effort sweep is where the economics show, and it is the strongest part of the README.

:::bar-chart(title="Cost of the 4-model reasoning sweep, bpy vs Forma", subtitle="USD per sweep level; 12 to 24 tasks per level", orientation=vertical, mode=grouped, value-unit=$)
categories: none, low, medium, high
bpy: 0.100, 0.402, 0.693, 1.285
Forma: 0.012, 0.132, 0.202, 0.326
:::

:::source
forma README reasoning-effort scaling table; reported cost reductions 8.57x, 3.05x, 3.44x, 3.95x [^3]. Task counts differ by level (12 at none, 24 elsewhere), so absolute levels are not comparable across the x-axis.
:::

The cost gap at each level is 3x to 8.6x, and bpy's Pass@3 stays at 83.3% across all four levels while Forma's runs 91.7%, 100%, 100% and 95.8% [^3]. The one level where more reasoning did not help Forma, `high`, is also the level where the extended report's own takeaway ("Forma at high is dominated by medium") sits uneasily with 19/23 against 20/24 passes in its table [^5].

Fifth, the models. The benchmark lists models the README names as claude-opus-5.5, gpt-6.2-astra, gemini-4-neon and others, tested "Sept–Dec 2026" [^5]. A reader cannot rerun them without matching access, and the raw JSONL is the only way to audit individual trials [^5,22].

### What would make it a result

An independent party reproducing a subset with the same prompts, a symmetric turn budget, a warm-process Blender arm, and non-author-designed tasks would convert this from a lead into a result. As of 4 December, the issue tracker I read contains reproducibility reports about size, RAM and geometry, but none that rerun the model benchmark [^9,10]. The one outside write-up I found (3 December, v0.4.2) says it did not repeat the benchmark and ran one agent task per tool as a smoke test [^23].

## 05. Correctness: strict mode is the product, and the tracker shows its limits

The thesis: the design bet is that rejecting bad geometry and rolling back is worth more to an agent than a richer feature set, and users broke the bet within a day.

Forma's pitch to agents is `--strict`: every operation is checked for watertightness and non-manifold edges, and failures roll back automatically, so the agent can skip checkpoints [^7]. The verification report supports this narrowly. Across 11,000 fuzzed operations in 1,000 episodes there were zero panics and zero NaNs, unconstrained watertightness was 94.4% (about 5.6% non-watertight), and a strict run of 500 operations was 100% watertight [^6]. Byte-identical replays came from canonical face ordering [^6]. In the same report a coplanar cube union is watertight in forma but reported broken in Blender's FLOAT boolean mode (22 non-manifold edges, volume 8.0 against the true 12.0) [^6]. That is a real property of the exact-versus-float solver choice, not a deficiency in Blender generally. Blender is listed among the users of the Manifold library, whose stated goal is "guaranteed manifold output" [^14].

The tracker's first 16 items, filed within about 30 hours of launch, show where the guarantee leaks [^9]:

- Issue #1: `--strict` reported `WT=ok NM=0` for overlapping pattern copies (volume 3.000 against a true 2.000) and for a zero-size box; Blender found non-manifold edges in two of the cases [^9].
- Issue #8: a batch cut with eight holes gave NM=5 where seven holes or one-at-a-time cuts worked [^9].
- Issue #10: `shell(open_top=true)` on a loft returned genus 5 and still passed strict [^9].
- Issue #11: loft-minus-loft cuts failed once sections reached about seven per level [^9].
- Issue #5: shallow cuts through a curved rim produced a non-manifold result; strict caught and rolled it back, which is the intended behaviour [^9].

All but the open items were closed, and PR #13 replaced a bounding-box test that wrongly refused valid thin parts [^9]. The pattern is healthy: external users stress-tested within a day and the owner reacted. But a tool whose selling line is "strict by default" had two documented cases of strict passing bad output, which means the 100% figure applies to the kernel paths the fuzzer exercised [^6,9]. The verification report itself states that no real slicer was installed, so printability was inferred from `trimesh.is_volume` and slice-contour closure [^6].

### "B-rep" and STEP

The repository tagline originally described a "3D B-rep modeling engine" [^4]. Issue #12 pointed out that STEP output holds flat faceted faces: the flange export has 676 planar triangles and no cylindrical surfaces, so CAD tools show holes as polygons [^10]. The owner changed the language to "polyhedral mesh engine" and "faceted ISO 10303-21 planar-face solids (no analytic cylinders/NURBS)" [^11]. The SKILL file tells agents the same: output is "faceted .step", not true CAD surfaces [^7]. For a consumer who needs to machine a part or edit a hole diameter in a CAD package, that distinction is the difference between a usable file and a dead end. The About line still reads "3D B-rep modeling engine" in the API metadata I fetched [^4], which suggests wording drift persists in secondary surfaces.

## 06. Why the idea is sound anyway

The thesis: the tool is a good fit for a real and under-served niche, which is cheap, deterministic, text-addressable geometry inside an agent loop.

### The token argument is structural, not statistical

Anthropic's engineering team has documented that agents loading all tool definitions upfront can "process hundreds of thousands of tokens before reading a request", and that presenting MCP servers as code APIs reduced one workflow from 150,000 tokens to 2,000 [^18]. MCP tool definitions carry a name, description and input schema into the model's context [^17]. Forma's README budgets its schema at 723 `o200k` tokens across four tools (`eval`, `inspect`, `tx`, `export`), and says its language spec costs about 485 tokens [^3]. By contrast, the live-Blender integration exposes twelve tools [^13]. Smaller surface, fewer tokens before the first action: that argument does not depend on the benchmark.

Second, the language is built for generation. Statements are pipes (`box(4, 2, 0.4) | cut(cyl(0.5, 1.0))`), operations take semantic selectors such as `vertical`, `top_rim` and `top` rather than integer edge indices, and the skill file says never to guess indices [^7]. A grammar in GBNF form is shipped for constrained decoding [^3]. The measured 644 to 115 median code-token drop (5.60x) is the expected consequence of replacing Python object plumbing with a domain language [^3].

Third, determinism and rollback fit agent loops: byte-identical output across runs and transactional undo make retries cheap and testable [^6,10].

### The fair competitors are not Blender

A rewrite of Blender is the wrong frame. The README's comparison table lists only bpy as the baseline [^3]. For the task class it benchmarks (parametric prismatic parts with holes and bevels) an agent has other choices:

:::cols
**Code-CAD on OpenCASCADE.** CadQuery (Apache-2.0, about 6.2k stars) is a Python library built for headless scripting, with STEP, STL, 3MF and DXF output and a conda-first install; pip wheels support Python 3.9 to 3.12 only [^15]. build123d (Apache-2.0, about 4k stars) is a CadQuery descendant with a stateless algebra mode and selectors that return sortable shape lists [^16]. Both produce true B-rep, which Forma's STEP does not [^7,15,16].

**OpenSCAD and Manifold.** OpenSCAD (about 10.8k stars) compiles a CSG script to a model, supports a Manifold backend, and ships WebAssembly builds that run headless [^20]. Manifold is Apache-2.0 C++ with JavaScript, Python and Rust bindings and a guaranteed-manifold boolean [^14]. trimesh (MIT) offers boolean operations through Manifold3D or Blender, and is itself what the Forma benchmark uses as its independent checker [^3,19].
:::

None of these was a benchmark arm in the README tables I read [^3,5]. Whether a 115-token Forma pipe beats a 150-token build123d script on pass rate is unmeasured. What can be said is that the agent-facing niche is genuinely crowded in the sense that capable alternatives exist, and open in the sense that none was designed around token budgets, semantic selectors and an automatic rollback loop.

### It is not Blender

The roadmap places a headless PBR renderer, rigging, skinning, shape keys, animation retargeting and map baking out of core scope, as separate companion apps [^8]. Forma's renderer is a zero-GPU four-view PNG studio view, and `.blend` export requires an optional Blender bridge [^3,7]. A pipeline that needs materials, animation or photorealistic output still needs Blender. A pipeline that needs "make this part, check the clearance, export a mesh" may not.

## 07. Adoption, provenance and licence

The thesis: the attention is real and partly a function of the packaging, the licence is a feature for some users and a constraint for others, and "made by agents" cuts both ways.

The repository had 4,527 stars and 367 forks at fetch time, after its 2026-12-03 20:55 UTC push and so within roughly 27 hours of creation, with an API open-issue count of 64 [^4]. The tweet's engagement at fetch was 8,208 likes, 11,713 bookmarks, 663 retweets and 688,098 views [^1]. The bookmark count exceeding likes by about 40% is the usual signature of a reference-to-return-to post, not of verification [^1]. The author's account had about 8,137 followers and described itself as "Gamedev, 3D, AI and shitposting" [^1]. Star counts and bookmarks measure interest in the claim; they do not measure replication.

The licence is GPL-3.0-or-later [^3,4]. Blender and the `bpy` module are also GPL-3.0 [^12], so a user embedding Forma gets the same copyleft obligations they already carry with bpy, while permissive alternatives (CadQuery, build123d, Manifold, trimesh) impose none [^14,15,16,19]. For a commercial agent product that links the kernel, that is a decision, not a footnote.

The "made by agents, for agents" label shows in the repository's structure: `AGENTS.md`, `llms.txt`, `SKILL.md`, a grammar file, an MCP server and an offline sandbox kit are first-class files [^3,22]. The tracker shows a matching pattern, with external contributors filing precise, reproducible bugs and one contributor proposing a contributor framework within 30 hours [^9]. An agent-built codebase of this size (70 commits on main at the time of the repository-page capture [^2]) has a correctness surface that the author's own fuzzing and verification scripts, written in the same repo, can only partly cover [^3,6].

## 08. What would break this reading

The thesis: four things could change the conclusion, and one of them has already moved it.

:::callout(kind=warn, label=Counter-arguments)
**1. The ratios may be understated, not overstated.** The real alternative to a cold bpy start for many agents is a hosted render farm or a warm Blender with MCP. If a reader's baseline is a 12-tool live-Blender session, per-edit latency and context cost could favour Forma by more than the cold-start ratio suggests, though the repository did not measure it [^3,13].
:::

**2. The benchmark may generalise better than I assume.** The tasks are narrow, but a 3x to 8.6x cost gap across all four reasoning levels, with Forma's Pass@3 at or above bpy's 83.3% at every level, is consistent in direction [^3]. A single independent reproduction would settle whether the gain survives a different prompt and a different Blender arm.

**3. The correctness story may be worse than the tracker suggests.** Two documented cases of strict mode passing a bad result in the first 30 hours, plus a 94.4% unconstrained watertight rate, imply residual silent failures in geometry classes nobody has fuzzed [^6,9]. If an agent trusts `WT=ok` and ships a part, the cost of one false pass is higher than the token savings.

**4. Maturity.** The version is 0.4.x, the tracker shows 64 open items, the wasm artifact once drifted behind main, and several documentation claims were already wrong at launch [^4,9,10]. A tool at this stage can be excellent or abandoned by January; the data cannot tell which.

**Red-team pass.** An adversarial reviewer tried to falsify the three claims the article leans on hardest. The size-and-RAM correction survived, confirmed by issue #12 and the README; the reviewer's best counter-evidence is the outside run that measured only about 6.5x less RAM on the WASM build, which this article now reports [^10,3,23]. The 15.5x-is-one-task claim survived: no source contradicts the README arithmetic, and the same outside run saw Forma use more input tokens in a single task [^3,23]. The 200x to 250x size-against-the-wheel claim found no contradiction; PyPI and blender.org agree on the sizes, with the caveat that a native binary and a Python wheel that pulls a Python 3.13 runtime are different kinds of artifact [^12,21].

## 09. Verdict and the checks I would run

The tweet's single sentence compresses a defensible project and several indefensible ratios. What survives scrutiny is this:

:::statement(attr="ARA Research")
Forma is a real, fast, agent-shaped geometry kernel that is 100x to 250x smaller than the Blender you would actually download, uses 6x to 36x less memory depending on who measured it, and about 3.5x fewer completion tokens on its own benchmark. It is not an 800x, 100x or 15.5x story, and it is not a Blender rewrite.
:::

Four checks would convert it into a decision for a team:

1. Rerun the six tasks with a symmetric three-turn budget, identical prompts for both arms, and a warm-process Blender arm via an MCP session [^3,5,13].
2. Add build123d and OpenSCAD with Manifold as arms using the same trimesh checker [^16,19,20].
3. Fuzz the geometry classes behind issues #1, #8, #10 and #11 (patterns, batch cuts, shelled lofts) and measure false `WT=ok` rate under strict mode [^9].
4. Decide the licence question before adopting: GPL-3.0-or-later against Apache-2.0 and MIT alternatives [^3,14,15,16,19].

Why this matters: the agent tooling market keeps pricing tools by a ratio against the incumbent. This case shows the ratio can be accurate arithmetic on the wrong baseline, and that the author's own tracker can correct a headline in hours while the viral post never is. The durable lesson is to cite the date and commit of a repository number, and to read the issue tracker before the README.

:::references
- {id: 1, title: "Tweet by @WrongNebula announcing forma (mirror API; text, date, engagement)", url: "https://api.fxtwitter.com/WrongNebula/status/2128203228391395390", source: "X via fxtwitter", date: "2026-12-02"}
- {id: 2, title: "wrong-nebula/forma repository", url: "https://github.com/wrong-nebula/forma", source: GitHub, date: "2026-12-04"}
- {id: 3, title: "forma README (benchmark tables, methodology, limits)", url: "https://raw.githubusercontent.com/wrong-nebula/forma/main/README.md", source: GitHub, date: "2026-12-04"}
- {id: 4, title: "GitHub API repository metadata for wrong-nebula/forma", url: "https://api.github.com/repos/wrong-nebula/forma", source: GitHub API, date: "2026-12-04"}
- {id: 5, title: "forma EXTENDED_BENCHMARK_REPORT.md", url: "https://raw.githubusercontent.com/wrong-nebula/forma/main/docs/EXTENDED_BENCHMARK_REPORT.md", source: GitHub, date: "2026-12-04"}
- {id: 6, title: "forma VERIFICATION_REPORT.md (archived v0.2 snapshot)", url: "https://raw.githubusercontent.com/wrong-nebula/forma/main/docs/VERIFICATION_REPORT.md", source: GitHub, date: "2026-12-04"}
- {id: 7, title: "forma SKILL.md (agent skill and Forma-Pipe syntax)", url: "https://raw.githubusercontent.com/wrong-nebula/forma/main/SKILL.md", source: GitHub, date: "2026-12-04"}
- {id: 8, title: "forma ROADMAP.md", url: "https://raw.githubusercontent.com/wrong-nebula/forma/main/ROADMAP.md", source: GitHub, date: "2026-12-04"}
- {id: 9, title: "forma issues and pull requests list (#1-#16)", url: "https://api.github.com/repos/wrong-nebula/forma/issues?state=all&per_page=40&sort=created&direction=asc", source: GitHub API, date: "2026-12-03"}
- {id: 10, title: "forma issue #12: README figures, binary size, peak RAM, B-rep wording", url: "https://api.github.com/repos/wrong-nebula/forma/issues/12", source: GitHub API, date: "2026-12-02"}
- {id: 11, title: "forma issue #12 owner reply (commits ead121e, 53bfeb4; v0.4.1)", url: "https://api.github.com/repos/wrong-nebula/forma/issues/12/comments", source: GitHub API, date: "2026-12-02"}
- {id: 12, title: "bpy 5.3.0 on PyPI (wheel sizes, Python 3.13, GPL-3.0)", url: "https://pypi.org/project/bpy/", source: PyPI, date: "2026-11-10"}
- {id: 13, title: "ahujasid/blender-mcp", url: "https://github.com/ahujasid/blender-mcp", source: GitHub, date: "2026-12-04"}
- {id: 14, title: "elalish/manifold geometry library", url: "https://github.com/elalish/manifold", source: GitHub, date: "2026-12-04"}
- {id: 15, title: "CadQuery", url: "https://github.com/CadQuery/cadquery", source: GitHub, date: "2026-12-04"}
- {id: 16, title: "build123d", url: "https://github.com/gumyr/build123d", source: GitHub, date: "2026-12-04"}
- {id: 17, title: "Model Context Protocol specification: Tools (2025-06-18)", url: "https://modelcontextprotocol.io/specification/2025-06-18/server/tools", source: modelcontextprotocol.io, date: "2025-06-18"}
- {id: 18, title: "Code execution with MCP: building more efficient agents", url: "https://www.anthropic.com/engineering/code-execution-with-mcp", source: Anthropic Engineering}
- {id: 19, title: "trimesh", url: "https://github.com/mikedh/trimesh", source: GitHub, date: "2026-12-04"}
- {id: 20, title: "OpenSCAD", url: "https://github.com/openscad/openscad", source: GitHub, date: "2026-12-04"}
- {id: 21, title: "Blender download page (Linux 5.1.2, 378 MB)", url: "https://www.blender.org/download/", source: blender.org, date: "2026-05-19"}
- {id: 22, title: "forma repository root contents (bench/, docs/, AGENTS.md, llms.txt, SKILL.md)", url: "https://api.github.com/repos/wrong-nebula/forma/contents", source: GitHub API, date: "2026-12-04"}
- {id: 23, title: "Forma is a 3D modeller built for AI agents (independent hands-on review, forma 0.4.2)", url: "https://news.sulat.com/2026/12/03/forma-3d-modeller/", source: Sulat AI & Tech News, date: "2026-12-03"}
:::
