---
eyebrow: REPORT · OPEN-SOURCE ROBOTICS
domain: general
title: "Build a humanoid for under $5,000? What the Berkeley Humanoid Lite paper actually supports"
deck: A viral post says you can "now" build a Berkeley humanoid from a weekend of printing. The 2025 RSS paper behind it supports a cheaper, narrower, and slower claim, and the gap is the story.
lede: |
  On 26 November 2026 an X account posted a 26-second video announcing that anyone can now build "UC Berkeley's humanoid" from 3D-printed gearboxes and off-the-shelf parts.[^25] The robot is the Berkeley Humanoid Lite, a design that has been public since April 2025.[^1] This article reads the primary sources (paper, bill of materials, repository, Berkeley's own coverage) and checks each part of the pitch against them.
stats:
  - {label: "Itemized BOM (US prices)", value: "$4,312", note: "paper Table III"}
  - {label: "Itemized BOM (China prices)", value: "$3,236", note: "same table"}
  - {label: "Actuators in the BOM", value: "22", note: "10 x 6512, 12 x 5010"}
  - {label: "Durability test", value: "60 h", note: "one pendulum rig, one actuator type"}
---

:::kv
- {term: "The seed claim", def: "Anyone can now build a Berkeley humanoid; gearboxes are printed and modular, parts are off the shelf, CAD, firmware and training code are included, and a five-figure parts order becomes a weekend of printing.[^25]"}
- {term: "What holds", def: "Under-$5,000 cost, printed cycloidal gearboxes, e-commerce parts and an open release are all in the paper and repository.[^1][^2][^5]"}
- {term: "What does not", def: "It is not the original Berkeley Humanoid, the paper's own timeline is closer to two weeks than a weekend, and a five-figure comparison point is not in the paper.[^2][^10]"}
- {term: "What is unproven", def: "Long-run durability of printed plastic gearboxes under heat and load; the paper reports one 60-hour test and calls thermal behaviour insufficiently studied.[^2]"}
:::

## 01. The post, and the paper behind it

**The tweet announces an April 2025 paper as news.** The post is dated 2026-11-26 and promotes the Berkeley Humanoid Lite; a public mirror of the post showed roughly 102,000 views and about 1,500 likes when fetched.[^25] The paper was submitted to arXiv on 24 April 2025 and presented at Robotics: Science and Systems XXI in Los Angeles in June 2025, which is 19 months before the post.[^1][^3] The post is therefore a re-circulation, not a release, and nineteen months is long enough to test a claim like "anyone can build it", which the post does not attempt.

The tweet is primary evidence only for what its author said, and the author is an AI-commentary account, not a member of the Berkeley team.[^25] Everything below leans on the paper, the project page, the repository and Berkeley's own news items instead.

**The robot is real and the headline cost is sourced.** The abstract describes an open-source humanoid built around a modular 3D-printed gearbox, with parts available from common e-commerce platforms and a total hardware cost "under $5,000" at US market prices.[^1] The authors are Yufeng Chi, Qiayuan Liao, Junfeng Long, Xiaoyu Huang, Sophia Shao, Borivoje Nikolic, Zhongyu Li and Koushil Sreenath, and the RSS proceedings page lists the paper under DOI 10.15607/RSS.2025.XXI.062.[^3] The design answers a stated problem: most commercial humanoid hardware is expensive and closed, which the authors say limits community progress.[^1]

**Why it matters.** If a research-grade bipedal platform costs about as much as a gaming laptop, labs, students and hobbyists can run learning-based control experiments on their own hardware.

## 02. Which Berkeley humanoid, and how big

**"UC Berkeley's humanoid" blurs two different robots.** The Lite is a sibling of the Berkeley Humanoid, a mid-scale research platform described in a separate paper submitted on 31 July 2024 whose controller handled outdoor terrain after simple reinforcement learning.[^10] The project page links to that earlier robot as a related project.[^4] A Hacker News commenter noted that the original costs only about twice as much as the Lite but scores more than twice as high on the paper's performance metric (0.36 versus 0.14), and another commenter was confused by the chart labelling the two robots.[^9] Those numbers are a commenter's reading of a figure this article could not extract, so treat them as indicative.

**Height is stated inconsistently across sources.** The paper's Section III-A says the robot weighs 16 kg and stands 0.8 m tall.[^2] Berkeley's news item and the Berkeley Engineer magazine piece both say about 1 meter and about 16 kg, and secondary coverage repeats "about 1 meter".[^7][^8][^23] The paper never writes "1 m", so the 0.8 m figure is the one the authors committed to in the text.[^2] The mass is consistent across all of them.

:::kv
- {term: "Mass", def: "16 kg[^2]"}
- {term: "Height", def: "0.8 m in the paper; about 1 m in Berkeley news[^2][^7]"}
- {term: "Actuators", def: "22 total: 10 of size 6512 and 12 of size 5010, both with 3D-printed cycloidal gearboxes[^2]"}
- {term: "Arms", def: "5-DoF each, plus a gripper[^2]"}
- {term: "Compute and comms", def: "Intel N95 mini PC, four CAN 2.0 buses at 1 Mbps, 250 Hz actuator and IMU rate[^2]"}
- {term: "Power", def: "6S 4000 mAh LiPo, about 30 minutes of runtime[^2]"}
- {term: "Largest printed part", def: "fits a 200 x 200 x 200 mm build volume[^2]"}
:::

**A larger variant exists, but it is a modification, not the default.** The paper describes replacing leg links with carbon-fibre tubes to reach an adult-scale platform with 7-DoF legs.[^2] That is a design option shown in a figure, not a tested build with published numbers.

**Why it matters.** At 16 kg and well under adult height, the Lite is a small robot, so torque and payload claims scale with that size and comparisons to adult humanoids need care.

## 03. Where the money goes

**The bill of materials is the strongest, most checkable claim in the project.** Table III of the paper totals $4,312 using US prices and $3,236 using China prices, and the line items add up to both totals.[^2] The ten 6512 actuators cost $1,880 and the twelve 5010 actuators cost $1,632 in the US column, so actuators alone are $3,512, or about 81% of the US total.[^2]

:::donut(center-label="$4,312")
- {label: "Actuators (22)", value: 81.4}
- {label: "Printed + structure", value: 6.7}
- {label: "Compute and comms", value: 5.7}
- {label: "Misc. electronics", value: 2.9}
- {label: "Grippers", value: 1.7}
- {label: "Battery", value: 1.6}
:::

:::source
Share of the US-price BOM in Table III (as published 2025-04-24); ARA grouping and arithmetic.[^2]
:::

**Sourcing region moves the bill by about a quarter.** Buying in China cuts the ten 6512 actuators from $1,880 to $1,563 and the twelve 5010 actuators from $1,632 to $1,130, bringing the whole robot to $3,236.[^2] A single 6512 actuator costs $188 in the US and $157 in China, with the motor at $129 and $124 respectively.[^2] The motor, not the printed gearbox, dominates actuator cost; printed parts are $4 of a $188 actuator.[^2]

:::slope(left-label="US prices", right-label="China prices", unit=$)
| Item | US prices | China prices |
|------|-----------|--------------|
| 10 x 6512 actuators | 1880 | 1563 |
| 12 x 5010 actuators | 1632 | 1130 |
| Whole robot | 4312 | 3236 |
:::

**The honest comparison is BOM versus list price.** The $4,312 is a parts total for a self-assembled robot; it excludes the builder's printer, tools, shipping, tariffs and labour, and the paper states no allowance for failed prints or replacement parts.[^2] The paper's own cost headline is "under $5,000", which leaves room above the itemized total.[^1] This is a snapshot of 2025 listings and should not be read as a current quote.

**Re-pricing check.** A third-party parts listing for the same BOM, re-checked on 1 September 2026, put the cart total at $4,794.17, which is $443.58 above the paper's sheet and still under $5,000, with the 5010 motor flagged out of stock.[^24] The "under $5,000" headline survives, with about $200 of margin left.[^24]

**Counterpoint.** Two commenters argued that printing is not the way to cut cost at scale and that injection-moulded or mass-produced parts win beyond about a thousand units.[^9] That does not contradict the paper, which targets low-volume research use, but it does bound the "cheap humanoids for everyone" reading.

**Why it matters.** Since 81% of the cost is motors and drivers, further savings must come from the electronics, not from more printing.

## 04. The printed cycloidal actuator

**The core engineering bet is that large-toothed cycloidal geometry can offset the weakness of plastic.** The abstract names this explicitly: the cycloidal design is chosen to compensate for the lower strength and durability of 3D-printed gearboxes.[^1] Lead author Chi told Berkeley Engineering that the main benefit is that the gear teeth are very large, and the news item says this spreads load to reduce wear.[^7] The parts are printed in PLA on FDM printers and reinforced with brass hex stands and through-screws.[^2]

:::stats
- {label: "Mechanical efficiency", value: "~90%", note: "most conditions; drops at high torque and speed"}
- {label: "Transmission stiffness", value: "319.5", unit: "Nm/rad", note: "6512 actuator"}
- {label: "Max backlash", value: "0.0229", unit: "rad", note: "six fresh 6512 units"}
- {label: "Torque consistency", value: "±0.5", unit: "Nm", note: "six actuators, two printers"}
:::

**The measured numbers are good for plastic, but not close to metal gearing on stiffness.** Efficiency is about 90% across most operating conditions, falling at high torque and speed because of heat.[^2] Transmission stiffness of the 6512 is about 319.49 Nm/rad, against roughly 1,468 Nm/rad for a cited reference design, so about 22% of that comparator.[^2] Maximum backlash across six fresh units was 0.0229 rad with a standard deviation of 0.0042 rad, and a 5-DoF arm hit four targets repeated 100 times with a standard deviation of 3.433 mm.[^2] Six actuators printed on two printers stayed within ±0.5 Nm in torque error, which supports repeatability at a small sample size.[^2]

:::bars
- {label: "6512 stiffness (this paper)", value: "319.5 Nm/rad", pct: 22}
- {label: "Cited reference design", value: "~1,468 Nm/rad", pct: 100}
:::

:::source
Section IV-B of the paper; the reference design is the paper's own citation; bar lengths are ARA arithmetic.[^2]
:::

**The durability evidence is a single 60-hour rig test.** A 0.5 kg pendulum on a 0.5 m arm was swung from -45 to +90 degrees at 0.5 Hz for 60 hours, which is about 108,000 cycles by this article's arithmetic.[^2] Efficiency and backlash were measured hourly for the first 12 hours, then every 12 hours; efficiency dipped and returned close to its original level, backlash "increased slightly" and stayed within acceptable limits, and no numeric wear values are reported.[^2] Chi says the team has not broken an actuator on any of its test robots.[^7]

**Plastic's known weakness is heat and creep, and the paper concedes it.** The Limitations section says thermal effects on the printed structure during prolonged operation were insufficiently studied.[^2] PLA has a glass transition around 60 degrees C and softens from there, and a materials study found PLA parts deform under load at elevated temperature, with higher infill resisting better.[^21] A separate study of 3D-printed thermoplastics found non-negligible creep at temperatures well below the glass transition.[^22] An earlier open-source printed legged-robot actuator prints parts near the motor in high-temperature resin for exactly this reason.[^20] Because the Lite's walking gait used only 30% of the actuator torque limit, the design has not been shown at the loads where heat and creep bite hardest.[^2]

:::callout(kind=warn, label="Reading the durability claim")
60 hours at 0.5 Hz on a light pendulum tests fatigue at modest load. It does not test sustained stall torque, enclosed-housing heat, a fall, or months of static preload, and the paper does not claim to. The Berkeley news item itself says worn or broken parts can be reprinted.[^2][^7]
:::

**Why it matters.** The project's value proposition depends on actuator behaviour over years of hobbyist use, and the paper provides credible evidence for weeks.

## 05. Control, teleoperation and what the robot can do

**Locomotion is a standard sim-to-real pipeline, and it is modest.** The policy is trained with PPO in Isaac Gym, formulated as a POMDP, observing base angular velocity, projected gravity, joint positions and velocities, command and previous action, and outputs desired joint positions at 25 Hz from an onboard MLP.[^2] Transfer to hardware was zero-shot with no extra state estimation, and the walk used only 30% of the actuator torque limit.[^2] Chi described the walking to Berkeley Engineering as "a bit wonky and not quite elegant", and hopes the community will improve it.[^7] Training hours and GPU type are not reported in the paper.[^2]

**Teleoperation is where the robot looks most capable.** Tracking uses SteamVR base stations and controllers, with inverse kinematics via Pink and Pinocchio, in a headless third-person mode and a first-person VR mode.[^2] Demonstrated tasks include writing, packing and unpacking a box, solving a Rubik's Cube and pick-and-place of blocks.[^2] The arms are 5-DoF with a gripper, which limits dexterity relative to a five-fingered hand.[^2]

:::timeline
- {date: "2024-07-31", headline: "Berkeley Humanoid paper", body: "The research-platform sibling appears on arXiv.[^10]"}
- {date: "2025-04-24", headline: "Lite paper on arXiv", body: "Cost, gearbox, RL controller and open release described.[^1]"}
- {date: "2025-06", headline: "RSS XXI + Berkeley news", body: "Presented in Los Angeles; Berkeley Engineering news item on 25 June.[^3][^7]"}
- {date: "2025-11-03", headline: "Berkeley Engineer magazine", body: "Winter 2025 issue reports no outside adoption numbers.[^8]"}
- {date: "2026-11-26", headline: "Tweet re-announces it", body: "The seed post, 19 months after the paper.[^25]"}
:::

**Why it matters.** A robot that teleoperates well and walks adequately is a research and teaching platform, which fits the paper's note that the 6512 actuator is used in UC Berkeley's MECENG 102B.[^2]

## 06. "A weekend of printing": the timeline claim

**The paper's schedule is longer than a weekend.** The paper lists parts shipping within a week, printing taking about a week and assembly about three days.[^2] Chi estimates about a week for a beginner, depending on experience.[^7] Adding shipping lead time, the fair summary is roughly two to three weeks of calendar time and about a week of hands-on work, not a weekend.[^2][^7] The post's "weekend of printing" may refer to print time alone, which the paper's "about a week" does not support at face value.[^2]

**The "five-figure parts order" has no source in the paper.** The tweet says a five-figure order turns into a weekend of printing.[^25] The paper's totals are $4,312 and $3,236, and the abstract says under $5,000.[^1][^2] A five-figure comparison could refer to commercial robots, but the post does not name one, and the Berkeley news item says only that the cost is a fraction of what a similar-scale commercial robot costs.[^7] This article could not trace the five-figure number to any primary source.

**"CAD, firmware and training code are included" is mostly right.** The repository is a workspace covering policy training, sim-to-sim validation, deployment, motion capture and teleoperated manipulation, laid out on Isaac Lab conventions.[^5] Code is MIT-licensed, and other assets such as CAD files fall under Creative Commons Attribution-ShareAlike 4.0.[^5] CAD and print files are distributed through the GitBook documentation, not the repository's empty Releases section, so a builder must follow the docs.[^5][^6] The docs home page carries a warning that the project involves high-power electronics and asks readers to take extra care.[^6]

:::callout(kind=info, label="Adoption is unmeasured")
Berkeley's November 2025 magazine piece reports no outside build counts, though the June news item says builders are sharing photos in group chats.[^8][^7] As of 2026-11-29 the repository showed about 2.2k stars, 351 forks and 8 open issues.[^5] Stars and forks measure interest, not completed builds, and this article found no public count of finished robots.
:::

**Why it matters.** The gap between "possible in a week or two with printing experience" and "a weekend" is exactly where hobbyist disappointment lives.

## 07. Funding, openness and who benefits

**The openness is real but the project is university research.** The project page lists NSF grants 2303735 and 2238346 and support from the Robotics and AI Institute, and discloses that Koushil Sreenath has a financial interest in that institute.[^4] Hardware under CC BY-SA 4.0 means derivatives must be shared alike, which matters to anyone planning a commercial kit.[^5]

**The community channel is the support model.** The project uses GitHub Issues, a Discord server and a WeChat group for support.[^4][^6] That works for engineers, and it is a thinner safety net than a commercial warranty for a 16 kg machine running high-power electronics.[^6]

**Why it matters.** Public funding plus a share-alike licence makes this a commons asset, but nobody is contractually responsible for build quality.

## 08. The price landscape around it

**The Lite undercuts the comparison set, but the figures are not like-for-like.** The Lite's $4,312 is a self-assembled parts total.[^2] Unitree's R1 launched on 25 July 2025 at 39,900 yuan, about $5,900, as a roughly 121 cm, 25 kg robot, against $16,000 for the G1 in launch coverage.[^11][^12] Hugging Face announced HopeJR at about $3,000 with 66 actuated degrees of freedom, and that figure is an estimate, not a shipping price.[^16] K-Scale Labs sold the K-Bot Founder's Edition at $8,999 and shut down in late 2025 after failing to close a Series A, while Menlo Research's Asimov kit was reported in May 2026 at a $15,000 target for an unassembled 1.20 m, 35 kg robot with more than 25 degrees of freedom.[^17][^18][^26]

:::rank-list
- {label: "Unitree G1 (starting price)", value: "$16,000", pct: 100}
- {label: "Menlo Asimov kit (target)", value: "$15,000", pct: 94}
- {label: "K-Scale K-Bot Founder's Ed.", value: "$8,999", pct: 56}
- {label: "Unitree R1 (launch)", value: "$5,900", pct: 37}
- {label: "Berkeley Humanoid Lite (BOM)", value: "$4,312", pct: 27, highlight: true}
- {label: "Hugging Face HopeJR (estimate)", value: "~$3,000", pct: 19}
:::

:::note
Mixed basis: BOMs, list prices, targets and estimates, collected 2025-05 to 2026-05; not a purchasing guide.[^2][^11][^16][^17][^26]
:::

**Commercial price pressure is the real threat to the cheap-kit thesis.** Unitree's IPO filing, as analysed by The Robot Report, shows the average selling price of its humanoids fell from about $85,000 in 2023 to about $25,000 in the first nine months of 2025, with 3,551 humanoids sold in that period and 73.6% of humanoid revenue from research and education.[^13] Unitree states it shipped more than 5,500 humanoids in 2025, while an earlier Omdia estimate had put it near 4,200.[^15] Unitree's shares debuted on the Shanghai STAR Market on 19 August 2026 and have since fallen about 53% from their first-day high.[^14] The research-and-education buyer that a printed robot targets is already Unitree's main customer.[^13]

**Why it matters.** A $4,300 self-built robot competes with a $5,900 factory robot that arrives assembled; the open kit wins only when the buyer values modifiability or wants to learn the hardware.

## 09. What could break the thesis

**The central claim is sourced, the framing is not.** The two numbers a reader will remember, under $5,000 and "open source", are supported by primary documents.[^1][^2][^5] The framing "build the full Berkeley humanoid in a weekend" is not, and the figures it implies diverge from the paper's own schedule and cost totals.[^2][^25]

**Counter-arguments worth weighing:**

- **Durability is the open risk.** One 60-hour test of one actuator type, no numeric wear data, and a stated gap on thermal behaviour mean the evidence supports a research bench, not multi-year use.[^2]
- **Performance per dollar is contested.** The paper's performance factor normalizes peak torque by height and weight, and a Hacker News commenter who identified as a licensed mechanical engineer called the accompanying chart "the most silly thing" they had seen.[^2][^9]
- **Cheap open hardware has failed commercially before.** K-Scale Labs open-sourced its IP and shut down, and its former COO lists locomotion difficulty, unrealistic deadlines and supply-chain delegation among the causes.[^18][^19] The Lite is a university project with no sales to fail, which is a reason it survives and a reason it does not prove a market.[^4]
- **The cost number is a moving target.** The BOM reflects 2025 prices and a particular sourcing region, and a September 2026 re-pricing of the same parts came out $443.58 higher.[^2][^24]
- **Unitree is close in price and arrives assembled.** The R1 costs about 37% more than the Lite's US BOM (this article's arithmetic from $5,900 and $4,312).[^2][^11]

:::callout(kind=success, label="What would falsify the thesis")
The pitch fails if independent builders report that printed actuators need replacement within weeks, if the total cost for a real build exceeds $5,000 after tooling and spares, or if the docs cannot be followed by a novice in about a week. As of 2026-11-29 no such independent account is in the sources reviewed, and no positive one with numbers either.[^7][^8]
:::

**Bottom line.** The Berkeley Humanoid Lite is a well-documented, sub-$5,000, open research robot whose cost and openness claims hold up. The tweet's "now", "weekend" and "five-figure" framing does not, and the central unknown, how printed plastic gearboxes age in other people's hands, has not been answered by anything public.[^1][^2][^25]

:::references
- {id: 1, title: "Demonstrating Berkeley Humanoid Lite (arXiv:2504.17249)", url: "https://arxiv.org/abs/2504.17249", source: arXiv, date: "2025-04-24"}
- {id: 2, title: "Berkeley Humanoid Lite, full paper text (HTML v1)", url: "https://arxiv.org/html/2504.17249v1", source: arXiv, date: "2025-04-24"}
- {id: 3, title: "RSS XXI proceedings entry, paper 062", url: "https://roboticsproceedings.org/rss21/p062.html", source: "Robotics: Science and Systems", date: "2025-06"}
- {id: 4, title: "Berkeley Humanoid Lite project page", url: "https://lite.berkeley-humanoid.org", source: "UC Berkeley", date: "2025"}
- {id: 5, title: "HybridRobotics/Berkeley-Humanoid-Lite repository", url: "https://github.com/HybridRobotics/Berkeley-Humanoid-Lite", source: GitHub, date: "2026-11-29"}
- {id: 6, title: "Berkeley Humanoid Lite documentation", url: "https://berkeley-humanoid-lite.gitbook.io/docs", source: GitBook, date: "2026-11-29"}
- {id: 7, title: "Berkeley engineers develop customizable 3D-printed robot for tech newbies", url: "https://engineering.berkeley.edu/news/2025/06/berkeley-engineers-develop-customizable-3d-printed-robot-for-tech-newbies/", source: "Berkeley Engineering", date: "2025-06-25"}
- {id: 8, title: "Building bots on a budget", url: "https://engineering.berkeley.edu/news/2025/11/building-bots-on-a-budget/", source: "Berkeley Engineer", date: "2025-11-03"}
- {id: 9, title: "Hacker News thread: Berkeley Humanoid Lite", url: "https://news.ycombinator.com/item?id=43800002", source: "Hacker News", date: "2025-04"}
- {id: 10, title: "Berkeley Humanoid: A Research Platform for Learning-based Control (arXiv:2407.21781)", url: "https://arxiv.org/abs/2407.21781", source: arXiv, date: "2024-07-31"}
- {id: 11, title: "Unitree R1 humanoid under $6,000", url: "https://www.engadget.com/ai/this-humanoid-robot-can-do-cartwheels-handstands-and-roundhouse-kicks-at-less-than-6000-184500276", source: Engadget, date: "2025-07-25"}
- {id: 12, title: "China's Unitree offers a humanoid robot for under $6,000", url: "https://www.bloomberg.com/news/articles/2025-07-25/china-s-unitree-r1-is-a-humanoid-robot-costing-less-than-6-000", source: Bloomberg, date: "2025-07-25"}
- {id: 13, title: "Unitree IPO shows a real hardware business; the humanoid case is still early", url: "https://www.therobotreport.com/unitree-ipo-shows-a-real-hardware-business-the-humanoid-case-is-still-early/", source: "The Robot Report", date: "2026-03-25"}
- {id: 14, title: "Unitree shares down 53% from IPO debut", url: "https://www.therobotreport.com/unitree-shares-down-53-from-ipo-debut/", source: "The Robot Report", date: "2026-08"}
- {id: 15, title: "Unitree says 2025 humanoid robot shipments topped 5,500", url: "https://en.jiemian.com/article/13924474.html", source: Jiemian}
- {id: 16, title: "Hugging Face unveils two new humanoid robots", url: "https://techcrunch.com/2025/05/29/hugging-face-unveils-two-new-humanoid-robots/", source: TechCrunch, date: "2025-05-29"}
- {id: 17, title: "$15K humanoid robot kit aims to bring bipedal robotics to the masses", url: "https://www.eweek.com/news/menlo-research-asimov-diy-humanoid-robot-kit/", source: eWeek, date: "2026-05-20"}
- {id: 18, title: "6 lessons learned watching a robotics startup die from the inside", url: "https://www.therobotreport.com/6-lessons-learned-watching-a-robotics-startup-die-from-the-inside/", source: "The Robot Report", date: "2026-03-02"}
- {id: 19, title: "The open source robot (K-Scale)", url: "https://newsletter.failory.com/p/the-open-source-robot", source: Failory}
- {id: 20, title: "Design and Characterization of 3D Printed, Open-Source Actuators for Legged Locomotion", url: "https://arxiv.org/pdf/2202.12395", source: arXiv, date: "2022-02"}
- {id: 21, title: "Experimental analysis of temperature resistance of 3D printed PLA components", url: "https://mmscience.eu/journal/issues/march-2021/articles/experimental-analysis-of-temperature-resistance-of-3d-printed-pla-components/download", source: "MM Science Journal", date: "2021-03"}
- {id: 22, title: "Effect of physical aging on the flexural creep in 3D printed thermoplastic", url: "https://arxiv.org/abs/2302.11240", source: arXiv, date: "2023-02"}
- {id: 23, title: "This $5,000 Berkeley humanoid can be built with a desktop 3D printer", url: "https://www.eweek.com/news/berkeley-humanoid-lite-3d-printed-robot/", source: eWeek}
- {id: 24, title: "Berkeley Humanoid Lite BOM re-priced (orobot.io listing)", url: "https://orobot.io/o/program/BROKER-2/berkeley-humanoid-lite", source: orobot.io, date: "2026-09-01"}
- {id: 25, title: "@oliviscusAI seed post on the Berkeley Humanoid Lite", url: "https://x.com/oliviscusAI/status/2125961372559454527", source: "X", date: "2026-11-26"}
- {id: 26, title: "This open-source legged humanoid robot is available to order at $8,000", url: "https://www.automate.org/robotics/industry-insights/this-open-source-legged-humanoid-robot-is-available-to-order-at-8-000", source: "Automate.org"}
:::
