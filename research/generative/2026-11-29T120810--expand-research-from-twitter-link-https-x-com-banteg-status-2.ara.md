---
eyebrow: REPORT · SEMICONDUCTORS · GAMING
title: "Is unified memory the wall for unofficial GTA 6 PC ports? The hardware claim is right, the diagnosis isn't proven"
deck: A viral thread blames console unified memory versus PC RAM/VRAM-over-PCIe. The evidence from leak trackers, memory specs and PC port history says the hard problems are elsewhere, for now.
lede: |
  On 29 November 2026, ten days after GTA VI shipped on PS5 and Xbox Series X|S, the developer banteg posted that unofficial PC ports are "hitting an architectural wall" because consoles share one memory pool while a PC splits system RAM and VRAM across PCIe.[^1] The hardware half of that statement checks out against first-party specs. The causal half, that memory topology is what is stopping the ports, has no support in the documented blockers so far.
stats:
  - {label: Leaked Xbox build, value: "~209 GB", note: "as of 2026-11-23"}
  - {label: Repos disabled by DMCA, value: "3,007", note: "2026-11-24"}
  - {label: PS5 peak bandwidth, value: "448 GB/s"}
  - {label: PCIe 4.0 x16, value: "~31.5 GB/s", note: "per direction"}
---

## 01. The short answer

**Thesis: the tweet describes real hardware differences, but the evidence we can verify points to the GPU, shader and system-library layers as the binding constraint for these ports, not memory topology.**

:::kv
- {term: "What the tweet gets right", def: "Consoles share one GDDR6 pool between CPU and GPU, a discrete-GPU PC has separate RAM and VRAM, and the PCIe link between them is far slower than either pool.[^12,14,16]"}
- {term: "What it simplifies", def: "Xbox Series X is not one uniform pool: 10 GB runs at 560 GB/s and 6 GB at 336 GB/s.[^12] Sharing is also not free, since CPU traffic competes with the GPU on one bus.[^15]"}
- {term: "What is documented as blocking the ports", def: "A missing executable at first, shader translation, 64-wide-wavefront shaders, and console system libraries that do not exist on Windows.[^2,4,7,34]"}
- {term: "Where memory does show up", def: "One early boot clip used about 38 GB of system RAM on a 64 GB machine.[^4] That is consistent with, but does not demonstrate, a unified-memory emulation cost."}
- {term: "Verdict", def: "Plausible contributor, unproven cause. Treat the 'wall' as a hypothesis the leak trackers have not yet tested."}
:::

This is a hardware-architecture question wrapped in a news event. The article first fixes what the tweet actually says, then sizes each memory pool, then asks where the leaked-build ports are demonstrably stuck.

:::callout(kind=warn, label="Source caveat")
Birdy had no X accounts configured in this run, so the tweet was read through a third-party mirror that truncated the text after "...across pcie, 32". The reading of "32" as PCIe 4.0 x16's roughly 32 GB/s is our inference, not the author's words.[^1] Many hardware-press pages also returned errors to our fetcher, so several figures below come from the one outlet that loaded and are flagged accordingly.
:::

## 02. What the tweet claims, and what is checkable

**Thesis: the tweet contains three separable claims, and only the first two are checkable against specifications.**

The retrieved text reads: "unofficial gta 6 pc ports are hitting an architectural wall"; consoles "run unified memory (450–560 gb/s shared pools) where cpu and gpu sync is often a shared allocation rather than a physical copy"; a conventional PC "splits system ram and vram across pcie, 32".[^1] The mirror reported 118 likes, 48 bookmarks and about 10,700 views at retrieval, so it is a modest signal, not a consensus.[^1]

The three claims separate cleanly:

1. **Console memory is unified and shared.** Checkable, and true in outline (section 03).
2. **A PC has two pools joined by PCIe.** Checkable, and true for discrete GPUs (section 04).
3. **That difference is why the ports are stuck.** A causal claim. It needs evidence from the ports themselves (sections 05–07).

The scope matters too. These are not ports: no Rockstar source code has been reported, and Take-Two has announced no PC version.[^8] What exists are community efforts to run or recompile a leaked Xbox build, so the engineering problem is closer to emulation than to a developer recompiling for a new target.[^5,33]

## 03. Console memory: unified, but not uniform and not free

**Thesis: the consoles' advantage over a PC is zero-copy sharing, not raw bandwidth, and the tweet's "450–560 GB/s" range hides a split pool on Xbox.**

Microsoft's own specification lists Series X as 16 GB of GDDR6 on a 320-bit bus, "10GB @ 560 GB/s, 6GB @ 336 GB/s".[^12] Series S has 10 GB on a 128-bit bus: "8GB @ 224 GB/s, 2GB @ 56 GB/s".[^13] PS5 is the simple case: 16 GB on a 256-bit interface with a 448 GB/s peak.[^14] The Series X operating system reportedly takes 2.5 GB from the slower pool, leaving games 13.5 GB.[^35]

:::bar-chart(title="Peak memory bandwidth of the pools in question", subtitle="GB/s, vendor-stated peaks; PCIe figures per direction", orientation=horizontal, value-suffix=" GB/s")
categories: PS5 unified, Series X fast 10 GB, Series X slow 6 GB, Series S fast 8 GB, DDR5-6000 dual channel, PCIe 5.0 x16, PCIe 4.0 x16
Peak GB/s: 448, 560, 336, 224, 96, 63, 31.5
:::

:::note
Sources: Microsoft Xbox pages, Wikipedia (PS5, PCIe, DDR5). DDR5 dual-channel is our arithmetic: 48 GB/s per 64-bit channel, times two.[^12,13,14,16,17]
:::

Two details complicate the "shared pool" story.

First, sharing has a cost. On the older PS4, lead architect Mark Cerny said "the first bottleneck you're likely to run into is memory bandwidth", on a single 176 GB/s shared pool.[^15] For PS5, forum reconstructions of Cerny's 2020 talk say CPU traffic costs the GPU more bandwidth than the CPU itself consumes, but we could not retrieve a primary transcript, so no penalty percentage is published here.

Second, "a shared allocation rather than a copy" is an accurate description of a programming model, and the programming model is what a port must reproduce. On a console the CPU can fill a buffer that the GPU reads immediately. On a discrete-GPU PC that same pattern means an upload across PCIe or a mapped window into VRAM.[^20,21]

**Counterpoint.** The tweet's range is a peak figure, and the Series X peak applies to only 10 of 16 GB.[^12] A port that assumes uniform 560 GB/s would be wrong on the console too.

**Why it matters.** The advantage a PC must replicate is the removal of copies and the simplified data flow, not the bandwidth number.

## 04. The PC side: two pools and a narrow bridge

**Thesis: on a discrete-GPU PC the GPU's own memory is faster than a console's, but the link between the pools is 14 to 30 times slower than the pools themselves.**

NVIDIA lists the RTX 5080 at 16 GB with "up to 960 GB/sec" and the RTX 5070 at 672 GB/s.[^18] A PCIe 4.0 x16 link carries about 31.5 GB/s per direction and PCIe 5.0 x16 about 63 GB/s after 128b/130b encoding.[^16] Dividing, a PS5's 448 GB/s is roughly 14 times a PCIe 4.0 x16 link, and an RTX 5080's 960 GB/s is roughly 30 times (our arithmetic from the cited figures).[^14,16,18]

:::rank-list
- {label: "RTX 5080 VRAM (GB/s)", value: "960", pct: 100}
- {label: "RTX 5070 VRAM (GB/s)", value: "672", pct: 70}
- {label: "Xbox Series X fast pool (GB/s)", value: "560", pct: 58}
- {label: "PS5 unified pool (GB/s)", value: "448", pct: 47, highlight: true}
- {label: "PCIe 5.0 x16 (GB/s, one direction)", value: "63", pct: 7}
- {label: "PCIe 4.0 x16 (GB/s, one direction)", value: "31.5", pct: 3}
:::

So the tweet's PC description is correct, and its trailing "32" most plausibly refers to the PCIe 4.0 link rate.[^1,16] But a narrow bridge only matters if traffic across it is large relative to its capacity.

PC unified-memory machines exist and are a useful calibration. Apple lists up to 546 GB/s for M4 Max and over 800 GB/s for M3 Ultra, and NVIDIA lists 273 GB/s of coherent unified memory for DGX Spark.[^24,38,25] Those are Mac and AI-workstation targets, not Windows DirectX gaming targets, so they do not offer a drop-in unified-memory PC for a Series X title.

## 05. When PCIe actually bites: capacity, not bandwidth

**Thesis: measured PCIe scaling is small when VRAM is sufficient and large only when it spills, which makes the PC problem a capacity problem more than a bandwidth problem.**

GamersNexus tested an RTX 5090 across PCIe generations and reported "1-4%" between Gen5 and Gen3 x16, for example 85.5, 84.7 and 83.1 fps in Black Myth: Wukong at 4K.[^27] That card has 32 GB of VRAM, so nothing spills.[^27]

The picture changes when memory is short. Club386, citing Hardware Unboxed testing of an 8 GB RX 9060 XT, reports Indiana Jones falling from 92 fps to 65 fps on PCIe 4.0 x16 and to 46 fps on PCIe 3.0 x16, a 50% loss.[^28] The same article says the 8 GB card trailed the 16 GB card by 32% even on PCIe 5.0, so the cure is capacity, not a faster bridge.[^28]

That matters because the installed base is split. The Steam survey page lists 8 GB at about 26.9% and 16 GB at about 26.4% of surveyed GPUs in October 2026, with 12 GB near 12.9%.[^26] A PC Guide write-up of an earlier month gave similar shares (16 GB 26.92%, 8 GB 25.75%), so treat the two-digit values as approximate; the survey is opt-in and our fetcher rendered the table through a summarizer.[^36]

:::donut(center-label="VRAM")
- {label: "8 GB", value: 26.9}
- {label: "16 GB", value: 26.4}
- {label: "12 GB", value: 12.9}
- {label: "Everything else", value: 33.8}
:::

:::note
Steam Hardware Survey, October 2026, as rendered by a summarizing fetch; "Everything else" is the remainder of 100%.[^26]
:::

**Counterpoint.** A quarter of surveyed users sit at exactly the capacity where PCIe spill hurts, which does support the tweet's spirit. A game tuned to a console's roughly 13.5 GB of game-visible memory would force many of those users to spill.[^35,26] That is a requirements and texture-budget problem a port team solves with settings, not an impossibility.

**Why it matters.** The honest version of the tweet is "a faithful console memory layout will not fit comfortably on 8 GB cards", which is narrower than "an architectural wall".

## 06. What narrows the gap on PC

**Thesis: Microsoft and the GPU vendors have shipped the pieces that make console-style direct writes possible on discrete PCs, and the GDK keeps Xbox titles API-close to Windows.**

- **Resizable BAR.** Discrete GPUs "usually claim a 256 MB I/O region for their frame buffers"; resizing exposes the whole VRAM to the CPU.[^19]
- **GPU upload heaps.** Microsoft's DirectX team described heaps that let the CPU write straight into VRAM, "removing the need to copy data from the CPU to the GPU", needing Resizable BAR on discrete cards, while integrated GPUs "do not have this requirement".[^20] AMD's guide adds the catch: the memory is write-combined, strides over 32 DWORDs "may be 2 times slower than writes to UPLOAD", and apps must check support and fall back.[^21]
- **DirectStorage 1.1.** GPU decompression runs "on all DirectX 12 + Shader Model 6.0 GPUs" on the compute queue, so it competes with rendering.[^22]
- **The GDK.** Microsoft's own page lists D3D12 on PC and D3D12.x on Xbox and says restricting PC "is not and never will be a goal".[^23]

Taken together, the Xbox build is DX12-shaped, which is why an RTX 5080 clip could show the title screen at all.[^3,23] But same API family is not same memory model: D3D12.x exposes console-specific control that a plain PC driver does not.[^23]

:::compare
- {role: LOWEST, name: "PCIe 4.0 x16 link", value: "31.5 GB/s"}
- {role: HIGHEST, name: "RTX 5080 VRAM", value: "960 GB/s"}
- {role: SUBJECT, name: "PS5 shared pool", value: "448 GB/s"}
:::

**Counterpoint.** These features need recent GPUs and BIOS settings, and an unofficial port cannot rely on a shipped title's engine having been rewritten to use them. In a leaked-binary port, the code that decides how buffers are allocated is Rockstar's console code.[^21]

## 07. Where the leaked-build ports are demonstrably stuck

**Thesis: every documented obstacle in the sources we could read is the GPU instruction set, the shader compiler, or missing platform libraries; none of those trackers attributes a failure to memory.**

The facts, as of late November 2026:

:::timeline
- {date: "2026-11-19", headline: "GTA VI launches", body: "PS5 and Xbox Series X|S only; no PC version announced.[^8]"}
- {date: "2026-11-20", headline: "Files distributed", body: "Take-Two's notice says stolen Xbox Series build files were distributed publicly on this date.[^6]"}
- {date: "2026-11-21", headline: "Leonida repo appears", body: "The notice says the repository appeared the next day.[^6]"}
- {date: "2026-11-23", headline: "Executable reportedly released", body: "Notebookcheck reports the group's claim that the missing executable was released on this date.[^2]"}
- {date: "2026-11-24", headline: "DMCA takedown", body: "GitHub disables Leonida's 3,007-repository network.[^6]"}
- {date: "2026-11-27", headline: "Heise: major progress", body: "Some scenes reportedly above 30 FPS; frame pacing and ray tracing broken in all known ports.[^5]"}
:::

Notebookcheck's survey of three GitHub projects, updated 24 November, is the most useful technical record. It notes the main executable was absent from the inspected files.[^7] Leonida reported all 26,503 RDNA 2 shaders translated to SPIR-V, but its own README says that checks structure, not output.[^7] Xbox2Windows verified 851 of 12,101 pixel shaders against controlled output, about 7%.[^7] And 21,545 shaders are wave64 programs built for AMD's 64-wide wavefronts; Nvidia and Intel GPUs run groups of 32, so Leonida emulates the wider waves, exactly for compute and mesh shaders but only approximately for some vertex, pixel and geometry operations.[^7] The article does not mention memory.[^7]

A community wiki says Xbox builds "call into system libraries that do not exist on a normal PC" and that "A shader count is progress, but it is not a frame."[^34] That source is partisan, and its silence on memory proves little by itself.[^34]

Where memory does appear is in two reported clips. An RTX 5080 clip showed 24–25 FPS with 11–12 GB of VRAM in use on a 16 GB card, though commenters suspected the recording was faked.[^3] A separate early boot clip reportedly used 37.7–38.5 GB of system RAM on a 64 GB machine, with lighting and shadows missing.[^4] A reading consistent with the tweet is that a translation layer is staging a console-sized pool in system RAM. A reading consistent with the counter-thesis is that an unfinished port without a memory-budget pass simply allocates freely. The clips cannot distinguish them.[^3,4]

:::callout(kind=info, label="What did not verify")
Reports of a Radeon RX 9070 XT at 52 FPS, and of 8 GB RAM plus 16 GB VRAM "requirements", could not be traced to a page we could read. The only RAM figure we could verify is about 38 GB, and the 16 GB is the RTX 5080's capacity, not a requirement.[^3,4]
:::

**Counterpoint.** Our red-team pass found low-severity signs that memory is at least on some to-do lists: search summaries of pages we could not open describe a community Xbox-emulator project listing unified-memory reimplementation among its work items, and a TechRadar piece framed 16 GB of VRAM as "the real issue at the moment". Neither was readable at source, so we treat them as leads, not evidence. Heise also says the modders credit AI assistance for their speed and that some ports use an open-source compatibility layer called VIctory while others, like Leonida, recompile.[^5] A fast-moving, partly automated effort could still hit a memory wall later, after the shader work lands. Absence of evidence this week is not evidence of absence.

**Why it matters.** The diagnosis decides what to watch: if the wall is shaders, progress will show as shader-verification counts; if it is memory, it will show as RAM and VRAM budgets.

## 08. Precedent: ports and emulators hit memory, but not first

**Thesis: history shows memory-model mismatches cause launch-quality problems in official ports, while emulation projects spend their years on GPU, shader and OS layers.**

*Official ports.* The Last of Us Part I reached PC on 28 March 2023 with a Metacritic score of 59 and a "mostly negative" Steam rating, and Naughty Dog said it would look into crashes tied to possible memory leaks.[^29] It was a PlayStation-first game ported by a team with the developer's tools and source, and it still shipped rough on memory. That supports the tweet's spirit for official ports.

*Rockstar's cadence.* GTA V arrived on PC on 14 April 2015, about 19 months after its September 2013 console release, and Red Dead Redemption 2 on 5 November 2019, about 12 months after console (intervals are our arithmetic from the cited dates).[^30,31] Take-Two's 9 November results release lists no PC release for GTA VI, only generic language about "leveraging opportunities on PC, mobile and other platforms".[^10] If an official PC version comes, those two intervals make a 2027 date plausible, but that is our inference, not a company statement.[^30,31]

*Emulation and recompilation.* shadPS4 describes "emulating a modern AMD GPU" on a Vulkan backend, with firmware modules and OS libraries as the hard parts.[^32] XenonRecomp converts Xbox 360 executables to C++ and states plainly "This project does not provide a runtime implementation."[^33] It also reports that an 8 GB virtual allocation caused "too much memory pressure" and was replaced with a lookup scheme, which is a real memory-layout cost but a solved one.[^33] Neither README presents memory as the gating problem.[^32,33]

**Counterpoint.** Those precedents are CPU-translation cases. The GTA VI target is an RDNA 2 console GPU with an Xbox-specific API surface and a 209 GB asset set, so the weight may shift toward memory once shaders and system calls work.[^7,2]

## 09. Business context: why the pressure is high

**Thesis: GTA VI is large enough that a PC port is an obvious demand signal, but nothing in the company's primary documents promises one.**

Take-Two's own release says GTA VI launched on 19 November 2026 on PS5 and Xbox Series X|S, and does not mention PC.[^8] It reports $3.79B in day-one retail sales and 32.5M pre-release units, company estimates that are not net bookings.[^9] The 9 November results reiterated FY27 net bookings of $8.0–8.2B and said the launch was "ten days away".[^10] The November 2025 results release said Rockstar "will now release" GTA VI on 19 November 2026.[^11]

:::stats
- {label: Day-one retail sales, value: "$3.79B", note: "company estimate, 2026-11-19"}
- {label: Pre-release units, value: "32.5M"}
- {label: FY27 net bookings guide, value: "$8.0–8.2B", note: "reiterated 2026-11-09"}
:::

**Counterpoint.** Take-Two's DMCA notice argues that a "bring your own files" repository is still built for the leaked build, and GitHub disabled the whole 3,007-repository network.[^6] Legal pressure, not engineering, may therefore set the pace for public ports.

## 10. What could break the thesis

**Thesis: three specific findings would overturn the "not memory" conclusion, and one would fully vindicate the tweet.**

- **A tracker attributes a crash or stutter to memory.** In the pages we could read, none does.[^7,34] A project reporting that shaders pass but frames fail on allocation, or that RAM use scales with an emulated console pool, would support the tweet.
- **The 38 GB figure generalizes.** If several independent clips show console-sized RAM use on PCs, the staging explanation gains weight.[^4]
- **A working port needs more than 16 GB of VRAM.** The one hard number we have is 11–12 GB on a 16 GB card, from a clip some commenters doubted.[^3]
- **Vindication.** An official or unofficial port that needs a UMA-class machine (Strix Halo-like parts, or Apple silicon) to run at all would show the architecture is binding.[^24,25]

Against our own conclusion: the sources are thin. Much of the hardware press returned errors to our fetcher, several figures come through summarizing tools, the leak community has incentives to hype, and every performance number is self-reported.[^2,5] We also could not read the tweet in full.[^1] On the red-team pass: of the three claims attacked, one (that no tracker blames memory) drew low-severity contrary leads described above, and two (the 38 GB RAM figure and the absence of an announced PC version) drew no contradiction.[^4,8]

---

:::references
- {id: 1, title: "banteg on X: unofficial GTA 6 PC ports and unified memory (via fxtwitter mirror)", url: "https://x.com/banteg/status/2126990275000029522", source: "X / fxtwitter", date: "2026-11-29"}
- {id: 2, title: "Cyberleek releases GTA 6 Xbox build, making playable PC port more realistic", url: "https://www.notebookcheck.net/Cyberleek-releases-GTA-6-Xbox-build-making-playable-PC-port-more-realistic.1454770.0.html", source: Notebookcheck, date: "2026-11-23"}
- {id: 3, title: "Grand Theft Auto VI launched with Xbox Series X on Windows 11 on GeForce RTX 5080 and 25 FPS", url: "https://en.gamegpu.com/news/igry/grand-theft-auto-vi-s-xbox-series-x-zapustili-s-windows-11-na-geforce-rtx-5080-i-25-fps", source: GameGPU, date: "2026-11-20"}
- {id: 4, title: "GTA VI from the leaked Xbox build runs on PC using about 38 GB of RAM", url: "https://en.gamegpu.com/news/igry/sborka-gta-vi-iz-utekshej-sborki-dlya-xbox-zarabotala-na-pk-s-potrebleniem-okolo-38-gb-ozu", source: GameGPU, date: "2026-11-24"}
- {id: 5, title: "GTA 6: Unofficial PC port makes major progress", url: "https://www.heise.de/en/news/GTA-6-Unofficial-PC-port-makes-major-progress-11540120.html", source: heise online, date: "2026-11-27"}
- {id: 6, title: "DMCA notice: Take-Two Interactive, 2026-11-24", url: "https://github.com/github/dmca/blob/master/2026/11/2026-11-24-take-two.md", source: GitHub DMCA repository, date: "2026-11-24"}
- {id: 7, title: "Can Cyberleek's leaked GTA 6 Xbox build become a PC port? Three GitHub projects are trying without the executable", url: "https://www.notebookcheck.net/Can-Cyberleek-s-leaked-GTA-6-Xbox-build-become-a-PC-port-Three-GitHub-projects-are-trying-without-the-executable.1456848.0.html", source: Notebookcheck, date: "2026-11-24"}
- {id: 8, title: "Rockstar Games announces Grand Theft Auto VI now available", url: "https://www.take2games.com/ir/news/rockstar-games-announces-grand-theft-auto-vi-now-available", source: Take-Two IR, date: "2026-11-19"}
- {id: 9, title: "Grand Theft Auto VI shatters entertainment box office records", url: "https://www.take2games.com/ir/news/grand-theft-auto-vi-shatters-entertainment-box-office-records", source: Take-Two IR, date: "2026-11-20"}
- {id: 10, title: "Take-Two reports results for the second quarter of fiscal 2027", url: "https://www.take2games.com/ir/news/take-two-interactive-software-inc-reports-results-fiscal-4", source: Take-Two IR, date: "2026-11-09"}
- {id: 11, title: "Take-Two reports results for the second quarter of fiscal 2026", url: "https://www.take2games.com/ir/news/take-two-interactive-software-inc-reports-results-fiscal-3", source: Take-Two IR, date: "2025-11-06"}
- {id: 12, title: "Xbox Series X tech specs", url: "https://news.xbox.com/en-us/2020/03/16/xbox-series-x-tech/", source: Xbox Wire, date: "2020-03-16"}
- {id: 13, title: "Xbox Series S", url: "https://www.xbox.com/en-US/consoles/xbox-series-s", source: Microsoft Xbox}
- {id: 14, title: "PlayStation 5", url: "https://en.wikipedia.org/wiki/PlayStation_5", source: Wikipedia}
- {id: 15, title: "Inside the PlayStation 4 with Mark Cerny", url: "https://www.gamedeveloper.com/business/inside-the-playstation-4-with-mark-cerny", source: Game Developer, date: "2013"}
- {id: 16, title: "PCI Express", url: "https://en.wikipedia.org/wiki/PCI_Express", source: Wikipedia}
- {id: 17, title: "DDR5 SDRAM", url: "https://en.wikipedia.org/wiki/DDR5_SDRAM", source: Wikipedia}
- {id: 18, title: "GeForce RTX 50 Series graphics cards announced", url: "https://www.nvidia.com/en-us/geforce/news/rtx-50-series-graphics-cards-gpu-laptop-announcements/", source: NVIDIA, date: "2025-01-06"}
- {id: 19, title: "Resizable BAR support", url: "https://learn.microsoft.com/en-us/windows-hardware/drivers/display/resizable-bar-support", source: Microsoft Learn, date: "2025-07-12"}
- {id: 20, title: "Preview Agility SDK 1.710.0 (GPU upload heaps)", url: "https://devblogs.microsoft.com/directx/preview-agility-sdk-1-710-0/", source: DirectX Developer Blog, date: "2023-03-30"}
- {id: 21, title: "Using D3D12_HEAP_TYPE_GPU_UPLOAD", url: "https://gpuopen.com/learn/using-d3d12-heap-type-gpu-upload/", source: AMD GPUOpen, date: "2024-06-26"}
- {id: 22, title: "DirectStorage 1.1 now available", url: "https://devblogs.microsoft.com/directx/directstorage-1-1-now-available/", source: DirectX Developer Blog, date: "2022-11-07"}
- {id: 23, title: "Microsoft Game Development Kit introduction", url: "https://learn.microsoft.com/en-us/gaming/gdk/docs/gdk-dev/intro/introduction", source: Microsoft Learn, date: "2026-07-07"}
- {id: 24, title: "Apple introduces M4 Pro and M4 Max", url: "https://www.apple.com/newsroom/2024/10/apple-introduces-m4-pro-and-m4-max/", source: Apple Newsroom, date: "2024-10-30"}
- {id: 25, title: "NVIDIA DGX Spark", url: "https://www.nvidia.com/en-us/products/workstations/dgx-spark/", source: NVIDIA}
- {id: 26, title: "Steam Hardware & Software Survey", url: "https://store.steampowered.com/hwsurvey/", source: Valve, date: "2026-10"}
- {id: 27, title: "NVIDIA RTX 5090 PCIe 5.0 vs 4.0 vs 3.0 x16 scaling benchmarks", url: "https://gamersnexus.net/index.php/gpus/nvidia-rtx-5090-pcie-50-vs-40-vs-30-x16-scaling-benchmarks", source: GamersNexus, date: "2025-02-13"}
- {id: 28, title: "AMD RX 9060 XT 8GB performance drops by up to 50% using older PCIe slots", url: "https://www.club386.com/amd-rx-9060-xt-8gb-performance-drops-by-up-to-50-using-older-pcie-slots/", source: Club386, date: "2025-06-12"}
- {id: 29, title: "The Last of Us Part I", url: "https://en.wikipedia.org/wiki/The_Last_of_Us_Part_I", source: Wikipedia}
- {id: 30, title: "Grand Theft Auto V", url: "https://en.wikipedia.org/wiki/Grand_Theft_Auto_V", source: Wikipedia}
- {id: 31, title: "Red Dead Redemption 2", url: "https://en.wikipedia.org/wiki/Red_Dead_Redemption_2", source: Wikipedia}
- {id: 32, title: "shadPS4 README", url: "https://github.com/shadps4-emu/shadPS4", source: GitHub, date: "2026-11-29"}
- {id: 33, title: "XenonRecomp README", url: "https://github.com/sonicnext-dev/XenonRecomp", source: GitHub, date: "2026-11-29"}
- {id: 34, title: "GTA 6 PC port guide", url: "https://cyberleek.wiki/guides/gta-6-pc-port", source: Cyberleek community wiki, date: "2026-11"}
- {id: 35, title: "Xbox Series X allocates 13.5 GB of memory to games", url: "https://gamingbolt.com/xbox-series-x-allocates-13-5-gb-of-memory-to-games", source: GamingBolt, date: "2020-03"}
- {id: 36, title: "16GB VRAM continues to grow in latest Steam survey", url: "https://www.pcguide.com/news/16gb-vram-continues-to-grow-in-latest-steam-survey-widening-the-gap-to-12gb-and-8gb-graphics-card-owners/", source: PC Guide, date: "2026-08"}
- {id: 37, title: "Xbox Series X", url: "https://www.xbox.com/en-US/consoles/xbox-series-x", source: Microsoft Xbox}
- {id: 38, title: "Apple reveals M3 Ultra", url: "https://www.apple.com/newsroom/2025/03/apple-reveals-m3-ultra-taking-apple-silicon-to-a-new-extreme/", source: Apple Newsroom, date: "2025-03-05"}
:::
