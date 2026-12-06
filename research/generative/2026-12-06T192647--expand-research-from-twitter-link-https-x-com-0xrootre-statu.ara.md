---
eyebrow: REPORT · EMBEDDED SECURITY · eSIM
title: An ESP32-S3 can play an eSIM card. The hard part of an eSIM was never the chip's firmware.
deck: esp32-euicc implements the consumer-eSIM protocol in open Rust firmware on a low-cost microcontroller. What it can and cannot do is set by who signs the certificates, not by what the board can compute.
lede: |
  On 6 December 2026 the account @0xrootRE (a Belgian security researcher focused on baseband, RF and hardware) asked "What if you could turn an ESP32-S3 into a fully functional eSIM?" and pointed to the open-source project esp32-euicc.[^1] The repository implements a GSMA SGP.22 consumer eUICC in Rust on the ESP32-S3, wired to a phone's SIM contacts, and lets a standard Local Profile Assistant download, enable and delete profiles.[^2] This article reads the project against its own documentation, the GSMA certificate hierarchy, the security record of commercial eUICCs and the market it targets, and asks one question: what does a software eSIM change, and what does it leave exactly where it was?
stats:
  - {label: Project license, value: MIT, note: "129 stars, 9 forks at retrieval"}
  - {label: Spec implemented, value: SGP.22, note: "v2.2.2, plus v3.1 Device Change"}
  - {label: Not implemented, value: SGP.32, note: "IoT eIM / IPA side"}
  - {label: Commercial SM-DP+ accepts it, value: "No", note: "test keys are public"}
---

## 01. The short answer

:::callout(kind=info, label="Direct answer")
- **What it is.** Firmware that makes an ESP32-S3 behave as a consumer eUICC under GSMA SGP.22 v2.2.2: it is wired to the SIM contacts of a phone, modem or card reader, and an LPA such as lpac or a phone's own LPA can then manage profiles on it.[^2]
- **What it is not.** It is not a route to a free production eSIM. It ships the published GSMA SGP.26 test certificates, which production operator SM-DP+ servers refuse, and the README says "Never use test keys in a product."[^2,3]
- **What is genuinely new.** An open, readable, MIT-licensed implementation of the card side of Remote SIM Provisioning, a part of the stack that has mostly existed as closed vendor firmware plus a few test cards.[^2,6]
- **What it does not protect.** All state, including profiles and any provisioned eUICC private key, sits unencrypted in flash, with no flash encryption or secure boot.[^3]
- **The lesson.** A real consumer eUICC is two things, a protocol machine and a certified trust anchor, and only the first can be reproduced in open code.[^8,9]
:::

The claim is narrower than the tweet's enthusiasm and larger than a hobby project. It is narrower because a software eSIM cannot create trust that the GSMA hierarchy has not issued. It is larger because the protocol machine is real: the repository documents ES10a/b/c, SCP03t BSP profile download, CRL handling, SAIP 2.x and 3.x profile parsing, and a UICC that runs MILENAGE and TUAK authentication.[^3]

## 02. What the tweet said, and what could be checked

The seed post is dated 6 December 2026 (13:15 UTC) and lists the capabilities of esp32-euicc: Remote SIM Provisioning, downloading, enabling, disabling and deleting profiles, USIM and ISIM functionality, management over USB CCID and Bluetooth LE, SIM Toolkit support and multiple profiles.[^1] It also credits a second account, @yangyuc, while the linked repository sits under the account cyyself; this article did not independently confirm how the two relate, and treats the post as evidence only for what its author said.[^1,2]

The read here was done through a public tweet mirror, because the authenticated X client had no account configured in this run. Engagement figures from that mirror (about 15,500 views and 343 likes at retrieval) are context, not evidence of correctness.[^1]

Each capability in the post is corroborated by the repository's own feature list, which is the stronger source:[^2,3]

:::kv
- {term: Card interface, def: "ISO 7816-3 T=0 in software over three GPIOs; ATR, PPS up to F=512/D=32"}
- {term: UICC behaviour, def: "TS 102 221, eight logical channels, USIM / ISIM / CSIM, BER-TLV files, SIM Toolkit menu"}
- {term: RSP, def: "ISD-R with ES10a/b/c, SCP03t profile download, notifications, LoadCRL, Profile Policy Rules"}
- {term: Authentication, def: "MILENAGE, TUAK, TS 34.108 test algorithm, GBA_U, SUCI concealment"}
- {term: Over the air, def: "SMS-PP with SCP80, RFM and RAM (the latter with the Java Card runtime)"}
- {term: Management paths, def: "SIM contacts, USB CCID, Bluetooth LE (five vendor protocols)"}
- {term: Core, def: "Rust no_std + alloc crate, ported from an earlier C implementation"}
:::

Two details matter later. First, profile packages are installed as they arrive, so PSRAM is optional.[^2] Second, the optional Java Card runtime, rjcvm, is a submodule the README calls "not public yet", so the one component that would run third-party applets is not auditable today.[^2]

## 03. How a consumer eSIM earns trust

**Thesis: in SGP.22 the card proves *who made it* before the network will give it a profile, and the chip's computing power is irrelevant to that proof.**

A consumer eUICC carries an eUICC certificate that chains to an EUM (eUICC manufacturer) certificate, which chains to a Certificate Issuer (CI) root. The Osmocom manual, an NDA-free community reference, lists live GSMA CIs (the "RSP2 Root CI1" issued via DigiCert, and "OISITE GSMA CI G1"), three generations of GSMA test CIs defined by SGP.26, several Chinese operator CIs, vendor CIs and independent ones.[^7] The EUM page catalogues manufacturer identification numbers (EINs) by country and company, and several companies hold more than one.[^8]

The esp32-euicc provisioning document confirms the same structure from the card's side: each credential set holds a CI certificate, an EUM certificate, an eUICC certificate and the eUICC private key; the EID is taken from the eUICC certificate's subject serial number, so a new EID needs a fresh certificate signed by an EUM key you control; and the card verifies that the CI is self-signed, the EUM is signed by the CI and the eUICC by the EUM.[^4]

That is the entire gate. An SM-DP+ (the operator's profile server) selects a CI it trusts, authenticates the eUICC by that chain, and only then encrypts a profile to a key the eUICC holds. The GSMA's compliance infrastructure sits on top: SGP.25 is the eUICC protection profile (v2.1, February 2025), SGP.23 the test specification, SGP.24 the compliance process and SGP.14 the PKI certificate policy.[^9] Accreditation of the manufacturer sites is a separate scheme, and the Osmocom compliance page itself leaves the SAS-SM section as "TODO", so the details are less public than the protocol.[^9]

:::callout(kind=warn, label="Source caveat")
Several Osmocom manual pages are index-like and do not explain the chain in prose; the CI-chain reading above is assembled from those pages plus the project's own provisioning document, not from the GSMA specifications themselves, which this run could not retrieve in full.[^7,8,9]
:::

**Why this matters.** The thing a microcontroller cannot reproduce is not AES, ECDSA or the APDU state machine. It is a certificate that an operator's server already trusts.

## 04. The test-key boundary: why operators refuse it

**Thesis: the project deliberately lives inside the public GSMA test PKI, and the documentation says so more bluntly than the tweet.**

The README ships the public SGP.26 test certificates (v1.5), EID `89049032123451234512345678901235`, in both NIST P-256 and brainpoolP256r1, and warns that production operator SM-DP+ servers refuse the card.[^2] The hardware document repeats it: "Commercial SM-DP+ servers reject the card because it carries SGP.26 test certificates."[^5] The provisioning document adds that the SGP.26 private keys are public, so that identity offers no secrecy.[^4]

This is the same boundary the established open tools draw. osmo-smdpp, a proof-of-concept SM-DP+ in the pySim project, uses the SGP.26 test certificates by default, requires an eUICC whose EUM certificate is signed by an SGP.26 test root, and states that regular production eUICCs will not work unless you are an accredited operator.[^10] Its documentation calls it "absolutely insecure": it does not check certificate expiry or CRLs, ignores confirmation codes and keeps sessions in an unencrypted shelve.[^10] Sysmocom sells the matching hardware: the sysmoEUICC1-C2T carries SGP.26 test certificates so that anyone can create and sign profiles for it, while the sibling C2G carries production GSMA certificates and takes only operator profiles.[^11,12]

Esp32-euicc adds one thing the sold test card does not: you can run your own PKI. `pki-init` creates a test CI, EUM and SM-DP+ certificates, the EUM carries an EIN constraint defaulting to `89999000` chosen so that it cannot collide with GSMA's range, and a card can hold one to four credential sets so that it serves the SGP.26 test servers and your private server at once.[^4]

:::timeline
- {date: "Test PKI", headline: "SGP.26 test identity", body: "Public keys, accepted only by test SM-DP+ servers such as osmo-smdpp. Safe for research, useless for a live operator."}
- {date: "Private PKI", headline: "Your own CI / EUM", body: "Built with pki-init for a private SM-DP+. Trusted by nobody else, which is the point for a lab network."}
- {date: "Production", headline: "GSMA CI chain", body: "Requires an EUM certificate chained to a live CI. Obtaining one means the accredited-manufacturer route, not a firmware flash."}
:::

**Counterpoint.** Nothing technical stops someone who controls a *private network* (a private 5G core or an eSIM-capable MVNO lab) from operating the whole stack, including the SM-DP+. The boundary bites only where the user wants a *public* operator's service.

## 05. Security posture: what the project says about itself

**Thesis: the maintainers' own security notes are unusually candid, and they describe a research device, not a vault.**

The features document lists the following under security notes:[^3]

- All state sits unencrypted in NVS (non-volatile storage), "with no flash encryption or secure boot", including profiles, keys and any provisioned eUICC private key, so anyone holding the board can read them.
- The document says nothing about side-channel resistance (timing, power, fault injection).
- Mitigations exist for rollback and replay: failed-PIN attempts and OTA counters are written to flash before answering, and AKA state is persisted before replying, which limits replay after a power loss.

The Bluetooth paths are the largest practical exposure, and the document is candid about them:[^3]

:::rank-list
- {label: "BLE-eSIM: AES-CCM replies, 6-digit default password, 3 attempts per connection", value: "most protected", pct: 100, highlight: true}
- {label: "9eSIM: no encryption, default password follows from the advertised name", value: "password only", pct: 50}
- {label: "ESTKme, ESTKme RED, BeeSIM: no authentication or encryption", value: "none", pct: 10}
:::

The ordering is this article's reading of the document, from most to least protection. Even the best-protected protocol is weak: BLE-eSIM replies reuse the request's nonce, so the keystream is shared between request and reply, which the document describes as the vendor's design kept for compatibility.[^3] The unauthenticated protocols are off by default, but while advertised "anyone in range can download, enable or delete profiles."[^3] These are the vendor protocols that other removable-eSIM products speak, which the project implements for compatibility, not its own design.[^3]

Other documented caveats are smaller but telling: profiles built from GSMA TS.48 templates keep their published SMS-PP key sets unless replaced, and the public `community` ARA-M signing keys grant Android access to any app signed with them unless the `community` entry is omitted.[^3] Physical access to the UART is also full authority over identity: the provisioning document says "physical access is the authorization".[^4]

**Why this matters.** A card that stores profile secrets (the OPc, OTA keys and Java applets inside a profile) in readable flash is fine for a developer bench and wrong for a SIM carrying a real subscriber's identity, which is exactly the scenario the test-key boundary already prevents.[^3,10]

## 06. Hardware reality: voltage, clocks and wiring

**Thesis: "turn an ESP32 into an eSIM" involves a soldering iron and a level shifter, not just a flash.**

The hardware document is specific:[^5]

:::stats
- {label: GPIO tolerance, value: "3.3", unit: "V only", note: "not 5 V tolerant"}
- {label: CLK input range, value: "1–20", unit: "MHz", note: "phones typically 3.25–5 MHz"}
- {label: Highest PPS rate, value: "f/16", note: "F=512, D=32"}
- {label: Confirmed phone, value: "iPhone 13 Pro", note: "wired directly"}
:::

Three physical facts decide whether a given terminal works. The card is wired through a SIM extender flex board to GPIO6 (RST), GPIO5 (CLK) and GPIO4 (I/O, open-drain), with C1 (VCC) deliberately not connected, because a SIM socket supplies only a few tens of milliamps and the board must be powered from its own USB port.[^5] Voltage class matters: a class A (5 V) terminal will damage the ESP32 on a direct connection, class B (3 V) works directly, and class C (1.8 V) is "unreliable" because it falls below the ESP32's input-high threshold; phones usually start at 1.8 V and re-power at 3 V, so the default ATR advertises class B only, and robust use needs a level translator and a `0x06` class indicator.[^5] And the card side is software: the firmware measures CLK at each RST edge and sets the baud rate to f/372, with ISO 7816-3 parity-error signalling not implemented.[^5]

With no profile enabled, a dummy profile gives "No Service" but still offers the SIM Toolkit menu; without it the phone reports "No SIM".[^5] On Android, ARA-M access rules govern who may talk to the card: the default `*` covers OMAPI, but carrier privileges need an app's exact certificate hash.[^5]

**Counterpoint.** One confirmed handset is a data point, not a compatibility matrix. A phone that fails at 1.8 V is a documented failure mode, and any reader should expect to need the level translator.[^5]

## 07. The commercial benchmark: certified silicon is not unbreakable either

**Thesis: the comparison class the project is measured against, a certified Java Card eUICC, has its own open security question.**

A fair reading of "software eUICC vs certified chip" cannot treat the chip as a gold standard. In 2025 the research lab Security Explorations reported that it had broken a Kigen eUICC carrying GSMA consumer certificates, built on an Infineon SLC37 chip with an ARM SC300 core, using a type confusion between objects and arrays in the Java Card VM, the same class of bug it had reported to Oracle in 2019.[^13] Kigen disputes the breadth: it says only a development-oriented variant (ECu10.13) was affected, and only with physical access and publicly known test-profile keys.[^14] The lab extracted the private ECC key of the card's identity certificate and, using the stolen identity, downloaded decrypted profiles from several operators in plaintext.[^13]

The preconditions are material: physical access to a sample card and knowledge of the keys used to install a malicious applet; the lab notes that publicly known GSMA TS.48 test-profile keys served as a deployment vector.[^13,14] Kigen's bulletin, KGNSB-07-2025 of 9 July 2025, attributes the issue to TS.48 Generic Test Profile versions 6.0 and earlier on a development-oriented variant (eSIM OS ECu10.13), paid a $30,000 bounty and patched; GSMA published TS.48 v7.0 on 18 June to block Java Card applet installation in test profiles.[^13,14,15]

:::timeline
- {date: "2025-03-17", headline: "Proof of key extraction", body: "Cryptographic proof delivered to Kigen, which confirmed it within days."}
- {date: "2025-03-31", headline: "Bounty offered", body: "$30,000 paid in full."}
- {date: "2025-06-18", headline: "GSMA TS.48 v7.0", body: "Restricts test-profile use and blocks Java Card applet installation in test profiles."}
- {date: "2025-07-09", headline: "Kigen bulletin KGNSB-07-2025", body: "Vendor patches affected variants; rates the issue CVSS 6.7."}
:::

The disagreement over severity is part of the record. Kigen rated it CVSS 6.7 (Medium); the researchers argue a network vector would justify 9.1 (Critical); GSMA treated the case as out of scope for its vulnerability-disclosure programme while acknowledging the researchers.[^13] The lab also claims no eSIM performs bytecode verification, so "all eSIMs are likely vulnerable", a claim that is its own assessment and that the lab itself says it did not test all vendors' chips (for example, it did not try NXP's).[^13,15] GSMA guidance reported in the press now recommends verifying Java Card bytecode before installing third-party applications.[^14,15]

**What this does and does not mean for esp32-euicc.** It does not make the ESP32 safer: the board has no tamper resistance at all and its keys are in plain flash.[^3] It does show that the security claim of a *certified* eUICC is a layered one (silicon, VM, applet policy, test-profile hygiene), and that the layer which failed in 2025 was the Java Card runtime, the very component esp32-euicc keeps out of its public repository.[^2,13]

## 08. The open ecosystem the project plugs into

**Thesis: esp32-euicc is a card-side peer to a decent set of open LPA tools, which is what makes it useful.**

lpac, maintained by eSTKme Group, is a C-based LPA that follows SGP.22 v2.2.2 and manages profiles (list, enable, disable, delete, nickname), notifications and chip information; its repository showed 765 stars at retrieval.[^16] OpenEUICC is a free LPA for Android; in its privileged variant it supports any SGP.22 eUICC, internal or external, with no guarantee that removable eSIMs follow the standard, and its unprivileged EasyEUICC variant requires the chip to carry its certificate in the ARA-M field.[^17] esp32-euicc is managed with lpac, its flashing script keeps the test identity only when given `--sgp26`, and on a Linux host the board appears as a USB CCID reader.[^2]

Debian's wiki lists lpac as the common Linux LPA, which is the practical reason a CCID-speaking software card is convenient: no phone is needed to exercise the RSP stack.[^2,18] The same protocol-stack testing can be done with the sysmocom test card, but a card whose firmware is open can be single-stepped, fuzzed and extended.[^11,12]

Where it does not reach: the README lists SGP.22 v3 features beyond Device Change as not implemented (RPM, MEP, CRL stapling, signed SM-DS), and the features document lists SGP.32, the IoT standard with its eIM and IPA components, as not implemented.[^3] GSMA's SGP.32 v1.3 was published on 22 May 2026, with companion SGP.31 and test specifications SGP.33, and industry testbeds were being assembled in March 2026.[^19] The consumer SGP.22 line the project targets is itself still moving: GSMA lists v2.7 (24 April 2026) beside v2.6.1 and v3.1.[^20]

## 09. Why the market keeps this relevant

**Thesis: eSIM is becoming the default consumer SIM, so the cost of not being able to inspect the card side rises each year.**

GSMA Intelligence's public 2026 deck, as summarised in a search excerpt, projects eSIM at about 1% of smartphone connections in 2022, about 10% by the end of 2026 and 55% in 2030, with Apple's eSIM-only phones and Chinese operators' eSIM launches as the two late-2025 catalysts.[^21] An earlier GSMA baseline had expected 76% in 2030, so vintage matters, and the figures below are indicative.[^21,22]

:::bar-chart(title="eSIM share of global smartphone connections (GSMA Intelligence, indicative)", subtitle="2022 actual; 2026 and 2030 forecast; as of the April 2026 deck", orientation=vertical, value-suffix=%)
categories: 2022, 2026, 2030
Share: 1, 10, 55
:::

The consequence for an open card is not the percentage but the dependency: when a phone has no physical slot, a researcher's access to the card side disappears with the tray. The project's own answer is the older one, to use a phone that still has a SIM tray and an extender flex.[^5] Whether a software card can ever matter on a slotless handset is a separate question that the repository does not address.

## 10. What could break the thesis

- **"It is only a toy."** True for subscriber identity, since the keys are public or unprotected, but a protocol-fidelity test fixture is exactly what a test lab needs: the project checks its UICC responses against a commercial SGP.26 test eUICC and verifies TUAK against the TS 35.233 test sets.[^3]
- **"Open means insecure."** The Kigen result shows a closed, certified, accredited design failing at the VM layer, so openness alone is neither the cause nor a cure; what is missing here is hardware protection, not source visibility.[^3,13]
- **"Operators will eventually accept it."** Possible only through the GSMA-accredited chain or an operator's own private roots; nothing in the repository suggests a public route, and the project says so explicitly.[^2,4,10]
- **Unverifiable here.** The Java Card submodule is private; the size of the maintained user base is unknown (129 stars and one commit on the default branch at retrieval, a small and young repository); and this run could not retrieve the GSMA specification texts themselves, so the SGP.22 mechanics are reported through the project's documentation and the Osmocom manual.[^2,6,7]
- **Forecast risk.** GSMA's own 2030 share fell from 76% in an earlier baseline to 55% in the 2026 deck, so any single forecast should be read with its vintage.[^21,22]
- **Red-team result.** An adversarial pass against the three load-bearing claims found no contradiction of the unencrypted-storage claim, one medium-severity qualification of the "cannot be an operator's SIM" claim (other roots of trust are allowed by the specifications) and one medium-severity dispute over how widely the Kigen result applies; both qualifications are reflected above.[^4,14]

## 11. Bottom line

A software eUICC on a low-cost microcontroller is feasible, documented and open, and it implements most of the SGP.22 card side faithfully enough for an LPA to drive it.[^2,3] It cannot be a SIM on a public operator's GSMA-rooted service, because that trust is issued by certificate authorities and manufacturers, not derived from firmware.[^4,8,10] A red-team pass found one caveat: the eUICC specifications allow other roots of trust, so a network operator that runs its own CI and SM-DP+ could in principle accept a card chained to that root, which is the private-PKI path the project already supports.[^4] Its security notes describe a lab instrument, not a vault.[^3] And the best argument for the project is not that it competes with a certified chip but that, as the 2025 Kigen case showed, the layers inside the certified chip are not as inspectable as one would like.[^13,15]

:::references
- {id: 1, title: "@0xrootRE post on esp32-euicc (read via public tweet mirror)", url: "https://x.com/0xrootRE/status/2129565442901700674", source: "X / Twitter", date: "2026-12-06"}
- {id: 2, title: "esp32-euicc README (cyyself)", url: "https://github.com/cyyself/esp32-euicc", source: GitHub, date: "2026-12"}
- {id: 3, title: "esp32-euicc docs/features.md", url: "https://github.com/cyyself/esp32-euicc/blob/master/docs/features.md", source: GitHub, date: "2026-12"}
- {id: 4, title: "esp32-euicc docs/provisioning.md", url: "https://github.com/cyyself/esp32-euicc/blob/master/docs/provisioning.md", source: GitHub, date: "2026-12"}
- {id: 5, title: "esp32-euicc docs/hardware.md", url: "https://github.com/cyyself/esp32-euicc/blob/master/docs/hardware.md", source: GitHub, date: "2026-12"}
- {id: 6, title: "eUICC and eSIM Developer Manual (Osmocom)", url: "https://euicc-manual.osmocom.org/", source: Osmocom}
- {id: 7, title: "Certificate Issuers (CIs), Osmocom eUICC manual", url: "https://euicc-manual.osmocom.org/docs/pki/ci/", source: Osmocom}
- {id: 8, title: "EUMs, Osmocom eUICC manual", url: "https://euicc-manual.osmocom.org/docs/pki/eum/", source: Osmocom}
- {id: 9, title: "Compliance, Osmocom eUICC manual (SGP.23/24/25, SGP.14 index)", url: "https://euicc-manual.osmocom.org/docs/pki/compliance/", source: Osmocom}
- {id: 10, title: "osmo-smdpp (pySim documentation)", url: "https://ftp.osmocom.org/docs/pysim/master/html/osmo-smdpp.html", source: Osmocom pySim}
- {id: 11, title: "sysmocom eUICC for eSIM (sysmoEUICC1)", url: "https://sysmocom.de/products/sim/sysmocom-euicc", source: sysmocom}
- {id: 12, title: "Consumer eUICC with test and GSMA certificates, sampling at sysmocom", url: "https://discourse.osmocom.org/t/consumer-euicc-with-test-and-gsma-certificates-sampling-at-sysmocom-now/285", source: "Osmocom Discourse"}
- {id: 13, title: "Security Explorations: eSIM security (Kigen eUICC)", url: "https://security-explorations.com/esim-security.html", source: "Security Explorations", date: "2025-07"}
- {id: 14, title: "eSIM Vulnerability in Kigen's eUICC", url: "https://thehackernews.com/2025/07/esim-vulnerability-in-kigens-euicc.html", source: "The Hacker News", date: "2025-07"}
- {id: 15, title: "IoT Devices at Risk Due to eSIM Flaw in Kigen eUICC Cards", url: "https://www.infosecurity-magazine.com/news/iot-risk-esim-flaw-kigens-euicc/", source: "Infosecurity Magazine", date: "2025-07"}
- {id: 16, title: "lpac: C-based eUICC LPA", url: "https://github.com/estkme-group/lpac", source: GitHub}
- {id: 17, title: "OpenEUICC (Android LPA), mirror README", url: "https://notabug.org/becauro/OpenEUICC?lang=en-GB", source: notabug.org}
- {id: 18, title: "Debian Wiki: eSIM", url: "https://wiki.debian.org/eSIM", source: Debian}
- {id: 19, title: "SGP.32 v1.3, GSMA eSIM resources", url: "https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-32-v1-3", source: GSMA, date: "2026-05-22"}
- {id: 20, title: "eSIM Consumer and IoT Specifications", url: "https://www.gsma.com/esim/esim-specification/", source: GSMA}
- {id: 21, title: "GSMA Intelligence: eSIM, the time is right to push adoption", url: "https://www.gsma.com/solutions-and-impact/technologies/esim/wp-content/uploads/2026/04/GSMA-Intelligence-eSIM-the-time-is-right-to-push-adoption.pdf", source: "GSMA Intelligence", date: "2026-04"}
- {id: 22, title: "eSIM mass market deployment moves from forecast to fact", url: "https://www.gsma.com/esim/esim-mass-market-deployment-moves-from-forecast-to-fact/", source: GSMA}
- {id: 23, title: "SGP.26 3.0.2, RSP Test Certificates Definition", url: "https://www.gsma.com/solutions-and-impact/technologies/esim/wp-content/uploads/2025/01/SGP.26-3.0.2.pdf", source: GSMA, date: "2025-01-27"}
- {id: 24, title: "SGP.22 v3.1, RSP Technical Specification", url: "https://www.gsma.com/esim/wp-content/uploads/2023/12/SGP.22-v3.1.pdf", source: GSMA, date: "2023-12"}
- {id: 25, title: "Experts uncover critical flaws in Kigen eSIM technology", url: "https://securityaffairs.com/179894/security/experts-uncover-critical-flaws-in-kigen-esim-technology-affecting-billions.html", source: "Security Affairs", date: "2025-07"}
- {id: 26, title: "eSIM hack allows for cloning, spying", url: "https://securityweek.com/esim-hack-allows-for-cloning-spying", source: SecurityWeek, date: "2025-07"}
:::
