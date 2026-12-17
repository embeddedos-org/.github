<!-- markdownlint-disable MD033 MD041 MD001 -->

<div align="center">

<img src="https://raw.githubusercontent.com/embeddedos-org/eos/master/docs/book/cover.png" width="180" alt="EmbeddedOS">

# EmbeddedOS

### An open-source, modular embedded operating system and the tools around it

A C11 RTOS kernel and hardware abstraction layer, a bootloader, secure IPC,
on-device AI, a simulator, build tooling, hardware designs, and a set of
applications, each in its own independently versioned repository.

<br>

[![Website](https://img.shields.io/badge/🌐_Website-embeddedos--org.github.io-58a6ff?style=for-the-badge)](https://embeddedos-org.github.io)
[![Books](https://img.shields.io/badge/📚_Books-14_titles-3fb950?style=for-the-badge)](https://embeddedos-org.github.io/books.html)
[![Stacks](https://img.shields.io/badge/🏭_Stacks-Browse-e3b341?style=for-the-badge)](https://embeddedos-org.github.io/stacks/)
[![App Store](https://img.shields.io/badge/🏪_App_Store-Browse-f0883e?style=for-the-badge)](https://embeddedos-org.github.io/eApps/)

[![Docs](https://img.shields.io/badge/📖_Docs-13_modules-79c0ff?style=flat-square)](https://embeddedos-org.github.io/docs/)
[![Get Started](https://img.shields.io/badge/🛠_Get_Started-Quickstart-f778ba?style=flat-square)](https://embeddedos-org.github.io/getting-started.html)
[![Hardware Lab](https://img.shields.io/badge/🔬_Hardware_Lab-Boards-bc8cff?style=flat-square)](https://embeddedos-org.github.io/hardware-lab.html)
[![License](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://opensource.org/licenses/MIT)
[![501(c)(3) Nonprofit](https://img.shields.io/badge/501(c)(3)-EIN%2041--4821627-blue?style=flat-square)](https://apps.irs.gov/app/eos/)
[![Website Status](https://img.shields.io/website?url=https%3A%2F%2Fembeddedos.org&style=flat-square&label=embeddedos.org)](https://embeddedos.org)
[![Community Forum](https://img.shields.io/badge/Discourse-Community%20Forum-blueviolet?style=flat-square)](https://embeddedos.discourse.group)
[![Docs](https://img.shields.io/badge/Docs-Mintlify-00b894?style=flat-square)](https://embedded-operating-systems-research-foundation.mintlify.site)

</div>

---

## Status

EmbeddedOS is an **experimental, research-stage** project. The `eos` kernel
builds and passes its unit tests on Linux hosts, cross-compiles for Arm
Cortex-M and Cortex-R, and runs under QEMU in CI on Cortex-M3, Cortex-M33 and
ESP32 (Xtensa LX6). The only board with a recorded on-hardware run is an ESP32
DevKit; no other board has been observed to boot. Board and product profiles
are configuration descriptors, not validated ports. Every repository states its
own maturity in its README; check it before you depend on a component.

## What we ship

EmbeddedOS is **13 canonical product repositories** that are meant to work
together. Each one is versioned and released on its own.

### Core platform

| Repo | What it is |
| --- | --- |
| [**eos**](https://github.com/embeddedos-org/eos) | RTOS kernel, hardware abstraction layer, driver framework, networking, power and runtime services, in C11. |
| [**eBoot**](https://github.com/embeddedos-org/eBoot) | Two-stage verified bootloader in C11 with Ed25519 image signatures, A/B slots, anti-rollback and recovery. |
| [**eIPC**](https://github.com/embeddedos-org/eIPC) | Inter-process communication library in Go with a C SDK: HMAC-SHA256 frame signing, replay protection and capability checks over TCP/TLS and Unix-socket transports. |
| [**ebuild**](https://github.com/embeddedos-org/ebuild) | Build orchestration, SDK generation and image workflows. |

### AI and neural interfaces

| Repo | What it is |
| --- | --- |
| [**eAI**](https://github.com/embeddedos-org/eAI) | On-device AI layer in C11: a model runtime, a CPU tensor backend with optional accelerator hooks, and agent runtimes. |
| [**eNI**](https://github.com/embeddedos-org/eNI) | Neural-interface adapter for biosignal acquisition, signal processing and intent decoding. |

### Applications and services

| Repo | What it is |
| --- | --- |
| [**eApps**](https://github.com/embeddedos-org/eApps) | Application catalog: desktop, mobile, web, browser-extension, CLI and enterprise apps. |
| [**eDB**](https://github.com/embeddedos-org/eDB) | Multi-model data service (SQL, document, key-value) in Python on SQLite. |
| [**eBrowser**](https://github.com/embeddedos-org/eBrowser) | Lightweight web browser engine for constrained devices. |
| [**eOffice**](https://github.com/embeddedos-org/eOffice) | Office suite: documents, spreadsheets, slides, mail, notes and related apps. |

### Tools and hardware

| Repo | What it is |
| --- | --- |
| [**EoSim**](https://github.com/embeddedos-org/EoSim) | Simulation and emulation for embedded targets, with a native engine plus QEMU and Renode targets. |
| [**EoStudio**](https://github.com/embeddedos-org/EoStudio) | Design IDE with visual editors and code generation. |
| [**ePhysicalAI-PCB-Hardware-Designs**](https://github.com/embeddedos-org/ePhysicalAI-PCB-Hardware-Designs) | Hardware design data: board designs, datasheets, bills of materials and validation tooling. Maturity varies by design; check each design's own README. |

### Org repositories *(not part of the canonical 13)*

| Repo | Role |
| --- | --- |
| [**embeddedos-org.github.io**](https://github.com/embeddedos-org/embeddedos-org.github.io) | Source for [embeddedos-org.github.io](https://embeddedos-org.github.io): docs, books, stacks, downloads. |
| [**.github**](https://github.com/embeddedos-org/.github) | Org-wide configuration: this profile, the default `CONTRIBUTING.md`, `SECURITY.md` and `CODE_OF_CONDUCT.md`, issue and PR templates, reusable CI workflows and governance tooling. |

The full list of the organization's repositories is in
[`governance/repositories.json`](https://github.com/embeddedos-org/.github/blob/master/governance/repositories.json).

---

## Quick start

```bash
# 1) Simulator (no hardware needed): install EoSim v3.0.2 and list its platforms
pip install "git+https://github.com/embeddedos-org/eosim.git@v3.0.2"
eosim list
#    then run a firmware image on one of them:
#    eosim run stm32f4 --firmware <image> --timeout 30

# 2) Build the eos kernel on a Linux host for one product profile
git clone https://github.com/embeddedos-org/eos.git && cd eos
cmake -B build -DEOS_PRODUCT=robot && cmake --build build
```

Full guide: [embeddedos-org.github.io/getting-started.html](https://embeddedos-org.github.io/getting-started.html)

---

## Contribute

Code contributions belong in the product repository that owns the change; each
one ships its own `CONTRIBUTING.md`. Org-wide policy (the default
`CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, and the issue and PR
templates) lives in
[`embeddedos-org/.github`](https://github.com/embeddedos-org/.github).
Report vulnerabilities privately, as described in the
[security policy](https://github.com/embeddedos-org/.github/blob/master/SECURITY.md).

Conventions we follow: **Conventional Commits** · **Semantic Versioning** ·
**Contributor Covenant 2.1**. Reusable SBOM generation (SPDX and CycloneDX) is
available to every repository. Other standards are listed in
[`STANDARDS.md`](https://github.com/embeddedos-org/.github/blob/master/STANDARDS.md)
as targets; a repository claims one only when it links the evidence.

---

<div align="center">

[Website](https://embeddedos-org.github.io) · [Books](https://embeddedos-org.github.io/books.html) · [Stacks](https://embeddedos-org.github.io/stacks/) · [Apps](https://embeddedos-org.github.io/eApps/) · [eos on GitHub](https://github.com/embeddedos-org/eos)

Most repositories are **MIT-licensed**; each repository's `LICENSE` file is authoritative.
Made by [Srikanth Patchava](https://github.com/embeddedos-org) &amp; Contributors

</div>
