# eBuild 2.0

## Universal engineering build platform

> Published source record for EoS v10.2.1 (see [source-inventory.json](source-inventory.json)). It is input to, not an authority over, [architecture.md](../architecture.md). Wording is unchanged except: heading levels and link formatting were normalised for markdownlint, and two internal document links were withheld.

Embedded Operating Systems Research Foundation | Engineering specification | 14 December 2026

**Product promise:** Import an existing engineering project without rewriting it. Select a compatible target, reproduce the native build, simulate, test, and package it. For new Physical AI projects, open or remix a YAML design and generate schematics, firmware, project documentation and printable mechanical parts from the same intent.

**Positioning:** Build anything. Target anywhere. This is a product direction, not a claim of universal current compatibility.

| Architecture decision | Required outcome |
| --- | --- |
| A1. Standalone first | eBuild core works without EoS, account, cloud, Docker or Kubernetes. |
| A2. Adopt before invent | Preserve native compilers, build systems, SDKs, OSs and CAD tools. |
| A3. Zero migration | Read existing project files; create an optional eBuild overlay; never overwrite native source by default. |
| A4. One orchestrator | eBuild coordinates work; EoStudio owns editing; hardware repository owns engineering data and validation. |
| A5. Evidence first | Separate cataloged, build-verified, simulation-verified, hardware-verified and release-qualified targets. |
| A6. Local-first PhysicalAI | Free browser preview and local export; optional native execution and hosted workers. |
| A7. Independent releases | Pin schemas, adapters, tools, firmware and cross-repository evidence. |

### Delivery map

01 Baseline and blockers · 02 Product-market fit · 03 Architecture · 04 Module map · 05 Native adapters · 06 Project model · 07 Import and CLI · 08 Graph and scheduler · 09 Dependencies and caching · 10 Hardware automation · 11 Mechanical and 3D print · 12 Verification and device targets · 13 Security and release · 14 Web/IDE deployment · 15 Ecosystem ownership · 16 Competitor adoption · 17 Registry governance · 18 Pilot and metrics · 19 Roadmap and backlog · 20 Release policy and sources.

The 2.0 label denotes the architecture revision, not an instruction to downgrade the currently documented 3.x package version. It extends PhysicalAI-CAD Master Design V1.0 and EmbeddedOS 2.0 Product and Technology Strategy.

<!-- pagebreak -->
## 01 | Existing eBuild baseline and release blockers

The public README documents a Python host tool with YAML parsing, dependency resolution, generated Ninja and dispatch to native backends. Its RTOS and Linux workflows are not yet described as end-to-end verified. The internal November developer guide and architecture presentation provide a dated baseline at commit 92a7138 and identify discrepancies. Re-audit the current branch before closing issues. [S1-S4]

| Existing documented area | Preserve / required corrective action |
| --- | --- |
| Core CLI, build.yaml, backend dispatch | Keep existing commands and behavior. Run regression fixtures for CMake, Make, Meson, Cargo, Kbuild and Ninja. |
| Packages, recipes, cache, lockfiles | Retain; fix index serialization, resolution conflicts and integrity failures. Lockfiles alone do not prove reproducibility. |
| RTOS firmware and Linux system images | Replace stub-only verification with actual toolchain executions and boot evidence on selected fixtures. |
| Project/board/boot generation | Inventory each entry point; protect contract-derived output using HardwareGenerationGate. |
| Version and Python minimum | Dated guide notes 3.0.1 vs 0.1.0 and Python 3.8 vs 3.9; security policy also differed. Verify current files and select one supported release matrix. |
| Host portability | Resolve backend-neutral executable paths, Windows test/package/footprint issues and clear missing-tool diagnostics. |
| Hardware intake | Fix hardware-size parsing; validate units and bounds, never silently guess. |
| Installation / repo setup | Test clean installation and stale local repositories. Make explicit update behavior clear. |

### Definition of baseline complete

Pin an actual source commit, supported Python and host versions, native tool versions, test selection, logs and artifact hashes. Run clean host C build and incremental header change; exercise dependency failure, tool failure and gate denial. Confirm release metadata, compatibility docs, changelog, package and security policy agree. Store a machine-readable baseline report and open issues for failures. A README claim or mocked subprocess is not a passing target build.

**Owner:** ebuild maintainers. **Dependency:** hardware contract owner for gate conformance. **Exit:** all P0 baseline tests pass; no protected generator silently bypasses authorization.

<!-- pagebreak -->
## 02 | Product-market fit: win the workflow first

The initial buyer/user is an embedded developer or research team using two or more SDKs and build systems, who wants reproducible setup and release artifacts. Do not ask this team to migrate OSs. Compete with the cost of gluing tools together, not with every upstream project at once.

| Segment | Problem | First product offering |
| --- | --- | --- |
| Firmware engineers (P0) | Toolchain setup, board switching, native build errors | Detect/import, doctor, build, flash/debug where verified |
| Universities and makers (P0) | Slow onboarding, no board, fragmented lessons | Free examples, virtual board, browser remix and export |
| Semiconductor partners (P0) | SDK onboarding and inconsistent examples | Vendor-owned board profile + conformance fixture |
| Embedded Linux (P1) | Host requirements, layers, image reproducibility | Pinned Buildroot then Yocto workflows; Linux runners |
| Robotics / edge AI (P1) | Multiple CPUs, firmware and inference artifacts | Multi-component release + ROS 2 and AI adapters |
| Automotive / safety / silicon (P2+) | Complex evidence, licensed tooling and long lifecycle | Research profiles only until domain-specific qualification |

### The adoption funnel

1. Discover: searchable supported-target page with honest status, exact versions and copyable quick starts.
2. Activate: install the verified package, run a small local build or open an existing circuit without login.
3. Trust: preserve source, show native command and explain failure in plain language, allow users to reproduce it outside eBuild.
4. Expand: introduce simulation, design generation, another target, release manifest and IDE integration only as needed.
5. Retain: stable commands, predictable updates, documented rollback, fast repeat builds and maintained templates.

### Differentiation priorities

PlatformIO sets the usability bar; West and Yocto set the ecosystem-interoperability bar; Bazel and Nix inform reproducibility and caching. eBuild should differentiate by coordinating one product across electrical, mechanical, firmware, OS and AI artifacts. [S5-S10] Do not claim faster builds, universal OS support or enterprise readiness until measured. Publish limitations next to features, not in a hidden disclaimer.

<!-- pagebreak -->
## 03 | Reference architecture and dependency direction

```mermaid
flowchart TD
  U[CLI / EoStudio / CI / local SDK] --> P[Manifest + native project discovery]
  P --> R[Resolver + plan + policy]
  R --> D[Task DAG + scheduler + cache]
  D --> A[Native adapters / isolated execution]
  A --> SW[Firmware / OS / apps / AI / RTL]
  A --> CAD[Hardware-owned ECAD + MCAD tools]
  SW --> V[Native tests + EoSim + HIL]
  CAD --> V
  V --> G[Evidence + authorization + release]
  G --> O[Artifacts / SBOM / provenance / PR]
```

Figure 1. Target build control plane. Hardware authorization also runs before protected generation, not merely at release time.

| Layer | Contract and boundary |
| --- | --- |
| L0 User experience | CLI, Python SDK, EoStudio, IDE extensions and CI use same plan/result contracts. |
| L1 Intent and discovery | Versioned build.yaml; optional project.yaml for hardware/whole product; native project files remain authoritative for native build configuration. |
| L2 Planning | Schema, adapter registry, resolver, target compatibility, policy and immutable build plan. |
| L3 Execution | Task graph, local process runner, optional sandbox/remote runner, cache, logs and cancellation. |
| L4 Engineering backends | Native build and OS adapters, vendor SDKs, hardware repository CAD generators, eAI and RTL tool integrations. |
| L5 Verification | Native checks, EoSim simulation, electrical/mechanical checks, HIL and hardware receipts. |
| L6 Delivery | Artifact manifests, release policy, signing, compatibility evidence, GitHub and developer portal. |

No mandatory service mesh. Keep the initial implementation a modular Python application with typed interfaces, not a distributed system. A browser implementation is a scoped preview renderer, not a claim that native toolchains run in JavaScript.

<!-- pagebreak -->
## 04 | Internal modules and repository layout

Add modules incrementally around existing code. Existing directories are not to be renamed merely to match this target map. Owners maintain public interfaces and compatibility tests. Modules below are logical boundaries, not separate services.

| Module group | Logical modules and responsibilities |
| --- | --- |
| Experience | Project, Import, Workspace: detect, inspect, manage native projects and workspaces. |
| Planning | Build, Graph, Backend, Toolchain: normalize task plan and choose native adapter. |
| Supply | Package, Registry, Environment: resolve packages, discover OSs/boards, pin tools and environments. |
| Execution | Cache, Execution: content-addressed artifacts, local/isolated runners, cancellation. |
| Hardware | Hardware, Validation: resolve hardware contracts and invoke protected generators. |
| Engineering | OS, Silicon, AI: OS image, FPGA/ASIC, model build and packaging adapters. |
| Verification | Simulation, Test, Debug: backend capability discovery, logs, test evidence, flash and debug. |
| Delivery | Security, Release: policy, SBOM, attestations, artifact publishing. |
| Extensions | Intelligence, Plugin: optional AI suggestions, versioned third-party adapters. |

```text
ebuild/                       # existing Python package
  cli/  api/  workspace/  importer/
  build/  graph/  scheduler/  execution/  cache/
  toolchains/  packages/  registry/  environments/
  hardware/  validation/  firmware/  system/
  silicon/  eos_ai/  simulation/  testing/  debugging/
  security/  release/  plugins/
adapters/                     # proposed grouping; use installed entry points
  build/  os/  vendors/  robotics/  silicon/  ai/  cad/
hardware/  layers/  recipes/  schemas/  sdk/
examples/  templates/  reference-products/  benchmarks/
integrations/                 # eostudio, vscode, ci
tests/                        # unit, adapter, integration, HIL, security
docs/                         # ADRs, quickstarts, compatibility, roadmap
```

Use the existing `ebuild.plugins` entry-point mechanism where possible. Put optional adapter dependencies in extras or isolated environments. Keep third-party engine source upstream unless a reviewed patch/fork is necessary. [S1-S4]

<!-- pagebreak -->
## 05 | Native adapter contract and compatibility

Each adapter declares supported operations, input schemas, host prerequisites, tool version ranges, output contracts and security classification. A discovered adapter is not automatically supported on a given host or target.

```python
class BackendAdapter(Protocol):
    def probe(self, workspace, env) -> ProbeResult: ...
    def capabilities(self, target) -> Capabilities: ...
    def inspect(self, workspace) -> NativeProject: ...
    def plan(self, project, target, lock) -> list[Task]: ...
    def collect(self, outputs) -> ArtifactManifest: ...
    def diagnose(self, exit_code, logs) -> list[Diagnostic]: ...
```

The probe is read-only and must not run a project's build scripts. `plan` emits typed tasks, not an unrestricted shell command string. Native execution occurs only after explicit build intent, policy checks and environment selection. Each task has argv, cwd, input digests, declared outputs, environment allowlist, timeout, resources and cache policy. Adapters return actual native exit status, structured diagnostics, raw logs and artifact metadata.

| Adapter | Adopt native boundary | Initial conformance fixture |
| --- | --- | --- |
| CMake / Ninja | Presets, File API, native configure/build/test | C project, header dependency change |
| Make / Meson / Cargo | Native build and dependency tools | One minimal fixture each; paths with spaces |
| Zephyr | West workspace + Sysbuild if used | Pinned virtual board sample; actual boot |
| FreeRTOS / NuttX | Native port/build configuration | Selected board and toolchain fixture |
| Buildroot / Yocto | Native config, recipes/layers, image tasks | Pinned Linux image + boot/log evidence |
| PlatformIO / vendor SDK | Native board profiles, tool selection, upload | Existing project without modifying source |
| AOSP / ROS 2 / RTL | Soong/colcon/FuseSoC etc. | Later domain-specific fixtures |

**Adapter SDK:** semantic interface version, `probe`/`plan`/`collect` conformance suite, sample plugin, error-code registry, test harness and deprecation window. External tool versions must be pinned in qualification records. [S5-S9]

<!-- pagebreak -->
## 06 | Unified product YAML and compatibility contracts

Preserve existing build.yaml semantics. Introduce a separately versioned `project.yaml` envelope for a multi-component product. It references existing build.yaml files, circuit and mechanical YAML, OS profiles and native configurations; it does not redefine native settings. The following is a proposed schema example, not currently supported syntax.

```yaml
schema: ebuild.product/v1
id: envirosense
components:
  controller:
    kind: firmware
    backend: west
    source: firmware/
    profile: registry/targets/zephyr-demo
  gateway:
    kind: system-image
    backend: buildroot
    source: gateway/
    profile: registry/targets/linux-virtual
    optional: true
  hardware:
    kind: hardware-design
    source: hardware/circuit.yaml
    mechanical: mechanical/enclosure.yaml
  model:
    kind: ai-model
    source: models/model.yaml
    optional: true
verification:
  suites: [schema, native-build, simulation, mechanical]
release:
  policy: policies/reference-product-v1.yaml
  lock: project.lock.yaml
```

| Contract | Required fields |
| --- | --- |
| Target profile | OS/SDK/board IDs, architecture, host matrix, toolchain, capabilities, evidence pointers |
| Lockfile | Schema versions, full source commits/digests, package versions, native lock refs, adapter/tool versions, environment digest |
| Artifact | ID, type, relative path, SHA-256, producer task, input-plan digest, maturity label |
| Test receipt | Fixture, target, exact inputs, tool version, result, logs/artifact hashes, timestamp |
| Diagnostic | Code, severity, task, path/range if known, message, suggested fix, raw-log ref |

Unknown required fields fail validation. Migrations are explicit and reversible; a dry-run shows the diff. Canonical serialization for hashes must be versioned, with normalized units and stable identifiers. Do not substitute a scene definition for an actual board definition.

<!-- pagebreak -->
## 07 | Zero-migration import, CLI and developer workflow

```mermaid
flowchart TD
  S[Existing folder] --> D[Read-only detect]
  D --> C{Backend unambiguous?}
  C -->|No| X[User selects backend]
  C -->|Yes| I[Inspect native files]
  X --> I
  I --> P[Preview overlay and plan]
  P --> A[Explicit apply if requested]
  A --> B[Doctor + native build]
  B --> T[Test / logs / artifacts]
```

Figure 2. Import never silently edits existing native build files.

| Detected input | Preferred handling |
| --- | --- |
| build.yaml | Existing eBuild parser; migrate only on request |
| CMakeLists.txt / CMakePresets.json | Use native presets and File API |
| Makefile / meson.build / Cargo.toml | Native make, Meson, Cargo |
| west.yml / prj.conf / platformio.ini | West or PlatformIO; resolve ambiguity explicitly |
| BitBake layers / kas.yml / Buildroot config | Preserve native metadata; select correct Linux host |
| Android.bp / package.xml / .core | Later Soong, colcon, FuseSoC support |
| HDL files alone | Discover as source, not enough to infer a valid top-level build |

### CLI proposal (new or extended commands)

```bash
ebuild detect --json
ebuild doctor --target <profile>
ebuild import . --dry-run
ebuild import . --apply
ebuild plan --json
ebuild build
ebuild test
ebuild sim
ebuild artifacts list
ebuild release --dry-run
```

Retain existing `build`, `test`, `clean`, `configure`, `firmware`, `system`, `sim`, `flash`, `monitor`, package and scaffolding commands. New commands must not conflict with current CLI; verify against `--help`. Shell completion, human-friendly output and JSON events use the same diagnostic codes. Explicit offline mode must prohibit network retrieval, not silently download dependencies. Never flash a device without an explicit action and target selection.

<!-- pagebreak -->
## 08 | Dependency graph, scheduler and failure handling

The task DAG models dependency ordering across components, not every internal native compilation action. A native backend can maintain its own graph (Ninja, BitBake, Cargo). Model edges at the artifact or task boundary, with explicit input/output ownership.

```python
def execute(request):
    intent = parse_validate(request.manifest)
    lock = resolve_or_verify(intent, request.lock, request.policy)
    plan = compile_plan(intent, lock, adapter_registry)
    assert_acyclic_and_unique_outputs(plan.tasks)
    for task in ready_tasks(plan):  # actual scheduler uses a bounded queue
        if not dependencies_passed(task): block(task); continue
        if task.protected:
            authorize_before_cache_or_output(task, lock)
        key = digest(canonical_task_inputs(task, lock))
        if task.cacheable and verified_cache_hit(key):
            materialize_verified(key, task.staging_dir)
        else:
            run_isolated(task.argv, task.env, task.limits)
            check_exit_and_declared_outputs(task)
        verify_artifacts_and_promote_atomically(task)
        record_task_evidence(task, key)
    return aggregate_status(plan)
```

The scheduler computes indegrees and a stable topological ordering in O(V+E) apart from priority queue operations. Schedule ready nodes within CPU, RAM, disk, tool-license and device budgets. Use bounded concurrency to avoid competing with nested backend parallelism. Detect cycles with the blocked subgraph and report the concrete dependency chain.

| State | Behavior |
| --- | --- |
| Pending / ready / running | Record events and resource allocation; cancel cooperatively then terminate if required. |
| Passed / cached | Cache hits are verified artifacts, not fresh test runs; record origin. |
| Failed / blocked | No dependent promotion; retain sanitized logs; fail final build. |
| Cancelled / timed out | Terminate descendants and clean staging; never publish partial success. |
| Skipped / unsupported | Explicit capability reason; required check cannot count as PASS. |

Protected tasks reauthorize on cache hits and before promotion. A failed task cannot leave a stale output appearing current. Use atomic output promotion and a plan-specific artifact manifest.

<!-- pagebreak -->
## 09 | Packages, toolchains, cache and reproducibility

Reuse native dependency solvers (Cargo, Conan, vcpkg, BitBake, West manifests) as the authority within their domains. eBuild resolves only cross-component constraints and its own packages; it imports native lock references and never invents a universal solver for incompatible package models.

| Mechanism | Implementation requirements |
| --- | --- |
| Resolve | Deterministic version selection for eBuild-managed dependencies; report conflicts and transitive chain; lock by content. |
| Fetch | Trusted source allowlist/policy, TLS, pinned hashes, quarantine before extract, limits on archive size and paths. |
| Toolchains | Detect installed tool first; guided installation with user approval, host requirements and license checks. |
| Environment | Pin tool/SDK/container digest, environment allowlist, locale/timezone, path normalization and declared inputs. |
| Cache | Content-addressed store, atomic writes, digest verification, namespace by tenant/trust domain. |
| Remote cache | Optional authenticated transport; restrict write permission, verify returned digests and evidence. |
| Native caching | Reuse ccache/sccache or backend cache; never claim hermeticity where native tools use hidden state. |

```text
action_key = SHA256(canonical_v1({
  adapter_version, executable_digest, argv, target_profile,
  source_tree_digest, dependency_lock_digest, environment_digest,
  relevant_env, declared_inputs, upstream_artifact_digests
}))
```

Non-hermetic tasks, device flashing, signing, network-dependent tasks, and external side effects default to non-cacheable. Secrets are passed through a separate restricted channel and never enter logs or shared cache keys. Inputs changed outside declared dependencies invalidate or disqualify caching; use sandbox and native depfiles where applicable.

**Reproducibility test:** build the same pinned fixture twice from clean distinct work directories on a declared environment; compare artifact digests and explain differences. Establish cold/warm baselines, native backend control, no-op overhead and cache hit rate. Distinguish bit-identical reproducibility from functional equivalence. [S9, S10]

<!-- pagebreak -->
## 10 | PhysicalAI-CAD and AutoSchematic

PhysicalAI-CAD is an EoStudio workspace, not a second CAD engine. The renamed ePhysicalAI-PCB-Hardware-Designs repository owns component facts, design rules and generators. eBuild owns planning and invocation. Existing board tooling, KiCad and validation contract must be reused. [S11, S12]

```mermaid
flowchart TD
  Y[Circuit YAML or visual edit] --> I[Validated circuit graph]
  I --> R[Resolve symbols / pins / modules]
  R --> L[Stable placement / orthogonal wiring]
  L --> S[Draft SVG + KiCad candidate]
  R --> B[BOM + project datasheet]
  S --> E[Connectivity parity + ERC]
  E --> P[PCB candidate + DRC]
  P --> M[Mechanical geometry / firmware mapping]
  B --> V[Evidence bundle]
  M --> V
```

Figure 3. A draft view is not an approved hardware contract.

**AutoSchematic algorithm.** Parse typed YAML; resolve physical pins from verified registry; reject duplicate IDs, contradictory nets and unresolved electrical facts. Partition graph into power, controller, sensors and interfaces. Place symbols deterministically (preserve user anchors); route orthogonal segments around symbol keep-outs with stable tie-breaking; emit labels when crossing/complexity bounds are exceeded. Persist layout overrides independently of net intent. Export KiCad and SVG; re-import netlist and compare normalized pin-net sets. ERC warnings on required checks prevent release eligibility. Candidate adapters: schematizer/SKiDL and tscircuit, after fixture and license checks. Do not silently change connectivity to make a diagram look cleaner.

**AutoPCB:** use verified footprints, board outlines and stackup/rules; placement constraints first; route with existing KiCad/Freerouting pipeline where supported; run DRC and schematic parity; mark incomplete routing as failed. Never issue fabrication approval from a draft alone.

**AutoDatasheet:** generate project specs, pinouts, BOM, calculations and assembly instructions; preserve source URLs, revision and units. Unknown manufacturer facts remain unknown. Separate calculated estimates from measured results and vendor documents.

<!-- pagebreak -->
## 11 | Mechanical CAD, printable files and manufacturing

Generate the complete physical product alongside YAML, not just PCB geometry. A schematic does not provide a board outline or connector coordinates. The mechanical generator consumes a validated board geometry export and explicit component envelopes, mounting holes, tolerances and material/process constraints.

```yaml
mechanical:
  units: mm
  source: hardware/board.step
  enclosure:
    template: two-piece
    wall_mm: 2.4
    clearance_mm: 1.5
    mounts: from_pcb_holes
    openings: from_connector_geometry
  export: [step, stl, 3mf, glb]
manufacturing:
  process: fdm
  material: PETG
  printer_profile: null
  gcode: false
```

The numbers are illustrative parameters; actual material, tolerances, loads and dimensions require engineering checks. The generator should derive only from known geometry, not infer missing connector positions from a schematic.

| Stage | Algorithm / output |
| --- | --- |
| Geometry | Normalize board and component coordinate frames; construct clearance envelopes. |
| Parametric model | Build base/lid solids, bosses, mounting holes, connector cutouts and vents using CadQuery/OpenCASCADE or approved OpenSCAD template. |
| Assembly checks | Interference, fastener alignment, component clearance, connector access, wall thickness; bounded repair only within declared constraints. |
| Print export | Tessellate with stated units and tolerance; check watertight manifold, positive volume, orientation and minimum feature size. |
| Formats | STEP for CAD; STL and 3MF for printing; GLB for EoStudio; optional URDF/SDF for robots. |
| Manufacturing | Generate assembly and printing guides; G-code only with explicit printer/material/slicer profile and review. |

PCB or mechanical parameter changes invalidate dependent enclosure and release receipts. Printability checks do not certify strength, thermal performance or fit. Test-print and measure the actual reference enclosure. Candidate tools: CadQuery, OpenSCAD, KiCad STEP export, Trimesh, PrusaSlicer (later). Prefer hardware-owned adapters and pin exact tool versions.

<!-- pagebreak -->
## 12 | Multi-OS, device, simulation and AI workflows

Treat EoS as a first-class target, not a required runtime. Support one MCU and one Linux environment at a time; each adapter publishes evidence for exact OS, board, host, SDK and operation. CPU architectures (Arm, RISC-V, x86, Xtensa) and accelerators (GPU, NPU, TPU, DPU, FPGA) are capability dimensions, not a promise of support. QPU is experimental external SDK research only.

| Target | Native boundary and verification |
| --- | --- |
| Host / virtual | Small C reference build; QEMU or supported EoSim target boot, logs and timeout tests. |
| Zephyr | West + pinned workspace; selected virtual board and actual supported physical board. |
| FreeRTOS / NuttX | Selected vendor port and native toolchain; firmware boot and peripheral fixture. |
| EoS | Build and run only on qualified target; HAL, driver and board descriptor parity. |
| Infineon PSoC | ModusToolbox adapter; KIT_PSE84_AI and KIT_PSE84_EVAL are proposed first physical evaluation targets based on available kits; qualify board/SDK before claiming support. |
| Linux | Buildroot image first; Yocto layers/BitBake later; QEMU boot, rootfs manifest and target smoke test. |
| AI | eAI/ONNX Runtime/LiteRT or supported vendor SDK; actual inference output, accuracy baseline, RAM/latency and model license. |
| Robotics and silicon | ROS 2, PX4, Verilator, Yosys, FPGA and ASIC adapters only after native fixtures are qualified. |

EoSim owns supported emulation/virtual-platform integration. Use Renode/QEMU for supported firmware paths, ngspice for analog, RTL simulators for digital logic, and MCAD tools for mechanical interference. Hardware-in-loop uses a leased bench device, device identity, test fixture version, expected results, reset/cleanup and operator review. Do not convert a simulated pass into physical hardware evidence.

**Firmware derivation:** map physical pins to board-specific logical identifiers, peripheral instance and supported driver bindings; validate clock/power, bus configuration and pin conflicts. Generate scaffolding only when facts and gates permit. eFirmware/eBoot handle packaging/boot where supported; eIPC/eNet/eAI remain optional.

<!-- pagebreak -->
## 13 | Security, hardware authorization and release evidence

The existing hardware contract requires immutable references and exact V0-V4 evidence. Preserve it verbatim at the authority boundary; do not redefine V0-V4 or use an eBuild status label as a substitute. The public eBuild README explicitly says existing generators cannot be called gated until individually wired and tested. [S1, S11]

| Trust boundary | Mandatory control |
| --- | --- |
| Public draft preview | Separate workspace and label; no privileged callbacks, no contract approval or production claim. |
| Candidate engineering evidence | Hardware owner creates validation receipts via documented evidence pipeline; missing/blocked/inconclusive checks remain non-pass. |
| Protected generation | Verify canonical repo, immutable commit, schema/bundle/receipt digests and product ID; exact applicable V0-V4 passes. Deny before callback, output or cache materialization. |
| Release | Verify authorization scope, artifact digests, selected target checks, signer policy and reviewed exceptions. No unsigned artifact under required policy. |
| PR builds | Treat user contributions as untrusted; no release tokens or private keys; isolate runner, egress, filesystem and resources. |
| Plugins / vendor SDKs | Allowlisted versions and licenses; no arbitrary auto-install or execution on project detection. |

### Release evidence envelope

`release.json` references project and lock digests, target profiles, artifact inventory, test receipts, applicable hardware authorization, SBOM(s), license notices, provenance and signature verification. Bind receipts to actual artifact bytes, source/tool identities and policy revision. Retain raw logs with secret redaction. Use CycloneDX/SPDX for software inventory; maintain hardware BOM separately. Adopt in-toto/SLSA provenance and Sigstore/Cosign or customer-controlled keys; validate against the chosen specification, do not claim a SLSA level without assessment. [S10]

### Threat model and negative tests

Malicious YAML/archive traversal, symlink escape, command injection, dependency substitution, cache poisoning, stale receipts, tool timeout, compromised PR and cross-tenant leakage must have fixtures. A gate-denial test asserts generator callback not invoked, protected output directory unchanged and no release artifacts promoted. Native build files may execute code; a container alone is not a security boundary for hostile workloads. Use hardened sandbox/microVM for untrusted hosted jobs.

<!-- pagebreak -->
## 14 | EoStudio, website hosting and enterprise distribution

```mermaid
flowchart TD
  W[www.embeddedos.org/cad/ launcher] --> B[EoStudio static Web Lab]
  B --> L[Local YAML / SVG / 3D / ZIP]
  B --> N[Optional local eBuild bridge]
  B --> API[Optional authenticated job gateway]
  API --> J[Isolated native workers]
  J --> S[Artifact storage / evidence]
  N --> S
  S --> R[Review / GitHub PR / download]
```

Figure 4. Static-first, local-first; native workers and cloud are optional.

| Deployment | Required behavior |
| --- | --- |
| Existing website | Serve static React/Vite bundle at proposed /cad/ route; verify Apache routing, asset base path, CSP, WASM/worker MIME and cache headers with hosting owner. |
| Browser | Open/remix YAML and live schematic/BOM/3D preview, local IndexedDB, safe ZIP export. No mandatory login or remote compute. |
| Local bridge / IDE | Explicit user-installed eBuild; loopback authentication, origin allowlist, consent, narrow project scopes; no exposed arbitrary command endpoint. |
| Optional hosted worker | Authenticate requests; per-tenant isolation, job queue, quotas, cancellation, artifact expiry and secure download. No private project uploads by default. |
| Self-hosted enterprise | Local runners or customer-operated VMs/containers, private registry/cache, identity and policy integration. Kubernetes only if scaling requires it. |
| Distribution | Verify `embeddedos-ebuild` package and signed releases; later Homebrew, WinGet, APT/RPM, GHCR, VS Code/Open VSX and CI templates. |

Proposed gateway contract: `POST /v1/jobs` accepts approved manifest digest, operation and target; returns job ID. `GET /v1/jobs/{id}` returns state and scoped artifact/log links; `POST /v1/jobs/{id}/cancel` cancels. Authorize every access. Job keys are tenant-scoped and idempotent. Browser cannot hold signing keys. GitHub contributions use explicit fork/branch authorization and user-reviewed diff. Public preview works independently of contribution login.

<!-- pagebreak -->
## 15 | EmbeddedOS repository ownership and compatibility

Integrate through independent versioned contracts. eBuild should be usable with only its own core and chosen native tools; the graph of optional integrations is not an install-everything requirement. [S1, S11-S14]

| Repository | Owns / consumes |
| --- | --- |
| ebuild | Core CLI, orchestration, resolver, adapters, build-plan and artifact contracts. |
| EoStudio | GUI/IDE, PhysicalAI-CAD editor and web workspace; calls eBuild. |
| ePhysicalAI-PCB-Hardware-Designs | Component facts, ECAD/MCAD generation, design registry and authoritative hardware V0-V4 receipts. |
| EoSim | Virtual platforms, emulation, HIL integration and test evidence. |
| eos / eBoot / eFirmware | OS/HAL/BSP, secure boot and firmware packaging on supported targets. |
| eAI / eLLM / eNI | Optional model build/runtime and research, verified backend-specific outputs. |
| eIPC / eNet / eSec | Optional runtime communication, networking and security interfaces; respect actual maturity. |
| epu / eFPGA | Research processor and fabric designs; RTL/FPGA tool adapter fixtures. |
| eDB / eApps / eBrowser / eOffice | Optional application and data integrations; no dependency for first build. |
| .github / developer portal | Governance, CI templates, compatibility index, docs, project catalog. |
| `www.embeddedos.org` | Public launcher; verify production hosting configuration. |
| Stack composition owner | Pin independent releases in a tested manifest. Earlier docs refer to eFab; active owner (including embeddedos-stack) requires internal confirmation. |

### Compatibility contract lifecycle

The producing repository publishes schema and capabilities, fixture bundle and version range. The consumer declares exact supported ranges, runs positive and negative fixtures, publishes dated compatibility records and fails closed for unsupported versions. CI tests pinned combinations, not arbitrary latest branches. On breaking changes use parallel supported schema versions, migration tool and announced end-of-support. A cross-repo change requires linked issues/PRs, owners, rollback and compatibility matrix updates.

Avoid creating new OS registry or CAD repositories for MVP. Start the OS/build discovery data in `ebuild/registry/` and publish a generated catalog; split only if maintainership and independent release needs justify it.

<!-- pagebreak -->
## 16 | Competitive and upstream adoption strategy

The goal is to win the developer workflow and integrate established systems rather than recreate every operating system. Use the accompanying registry as a research backlog, never as a list of supported platforms.

| Benchmark / ecosystem | Adopt or integrate | Wave |
| --- | --- | --- |
| PlatformIO | Board discovery, CLI ergonomics, guided toolchain setup; native adapter | P0 |
| CMake / Ninja / Make / Cargo | Preserve native configuration, dependency behavior and diagnostics | P0 |
| Zephyr West / Sysbuild | Native workspace, multi-image build, flash/debug | P0 |
| FreeRTOS / NuttX / RT-Thread | Selected port/SDK compatibility; EoS kernel benchmarking is separate | P1 |
| Buildroot / Yocto / OpenEmbedded | Native Linux recipes/configs; no duplicate BitBake engine | P1 |
| Nix / Guix / Conan / vcpkg | Reproducible environments and native package locks | P1 |
| Bazel / sccache / Buildbarn | Remote cache and execution interfaces when value measured | P2 |
| KiCad / tscircuit / schematizer | Native ECAD export and browser preview; connectivity parity | P0/P1 |
| CadQuery / OpenSCAD / Trimesh | Parametric models and print validation | P1 |
| Renode / QEMU / ngspice | Supported simulation backends and regression fixtures | P1 |
| ROS 2 / PX4 / Eclipse SDV / AAOS / AGL | Native application or image adapters; classify middleware separately | P2 |
| FuseSoC / Edalize / Yosys / Verilator | RTL/FPGA workflow reuse; licensed vendor tools user-installed | P2 |
| MLIR / TVM / IREE / ONNX Runtime | Hardware-aware AI compilation and packaging | P2 |
| Sigstore / in-toto / SPDX / CycloneDX | Release evidence and supply-chain interoperability | P0/P1 |

**Adoption decision algorithm:** score customer demand (30%), friction removed (25%), ecosystem leverage (20%), testability (15%), maintenance cost inverse (10%) on 0-5 scales. Hard veto for unclear license/distribution, security or unmaintainable interface. A high score opens a scoped proof-of-concept, not automatic adoption. Require upstream version, owner, adapter contract, fixture and measured success; review quarterly. Prefer upstream contributions over long-lived forks.

<!-- pagebreak -->
## 17 | Global OS intelligence registry and claims policy

The companion seed registry contains 185 distinct research records (including 25 commercial/mixed candidates), and a separate catalog of 126 engineering-tool candidates. It provides a broad, deduplicated catalog of operating systems, kernels, build platforms, middleware, hypervisors, industrial and commercial platforms. These entries are research candidates from the supplied landscape and selected additions; license, current activity and exact compatibility must be checked individually. No record is marked tested merely because it has a URL.

| Field group | Required research metadata |
| --- | --- |
| Identity | Stable ID, project name, aliases, category, authority URL, upstream source |
| Classification | OS/kernel/build platform/middleware/framework/hypervisor/tool/commercial platform |
| Licensing | SPDX expression or mixed/proprietary/unknown; redistribution and trademark policy |
| Engineering | CPU architectures, boards, kernel type, build/SDK, AI/robotics/automotive compatibility |
| Health | Last upstream release, maintenance status, lifecycle/support policy, checked date/source |
| Integration | Priority, adapter owner, strategy, dependencies, known gaps, exact evidence refs |

| Maturity | Promotion criteria |
| --- | --- |
| Cataloged | Candidate identity/link present; no support claim |
| Experimental | Adapter code and minimal conformance checks |
| Build verified | Native compile completed for pinned profile |
| Simulation verified | Named simulation test and evidence; if unavailable, explicitly N/A |
| Hardware verified | Identified physical board and bench tests; independent of simulation |
| Release qualified | All applicable policy checks and evidence, with reviewer approval |
| LTS supported | Published scope, support dates, security and maintenance capacity |

Maturity is per profile and operation, not a global rating of an OS. Record build/simulation/hardware dimensions separately; a valid hardware-only test need not imply simulation support. Separate open-source projects from mixed and commercial candidates. Track project families once with aliases; do not double count repeated ROS 2 middleware entries. Maintain discontinued projects as historical records, not recommended targets. A quarterly review should check upstream status and licenses, and regenerate the portal from evidence, not manually curated marketing counts.

<!-- pagebreak -->
## 18 | Flagship reference product and pilot measurements

**EnviroSense:** a low-voltage environmental monitor with a sensor, controller, telemetry and printable enclosure. Start with a supported virtual target and selected physical board. Add local anomaly inference only when real backend and model evidence exists. This is a reference product, not a certified device.

| Fixture | Required demo and acceptance |
| --- | --- |
| F01 host C | Clean native build, header-change rebuild, no-op repeat and missing tool error. |
| F02 external MCU | Imported Zephyr project; unchanged native files; real compile and virtual boot. |
| F03 hardware design | Open/remix YAML; generate connected schematic, BOM and datasheet; validate parity and required ERC. |
| F04 mechanical | Change board dimensions; regenerate enclosure, STL/3MF/STEP, check mesh and collision; fit test physical print. |
| F05 native EoS | Target only after board support verified; build, flash with explicit approval, sensor read and logs. |
| F06 Linux/AI | Pinned image boot and real model inference in later stage; document unsupported paths. |
| F07 release | Required checks, denial-before-mutation, signed artifacts, reproducibility evidence and reviewed PR. |

| Outcome metric | Proposed pilot target (not measured) |
| --- | --- |
| First small build | Median under 5 min after declared prerequisites; separately report cold install. |
| Import / virtual demo | Import under 2 min; virtual demo under 10 min under defined conditions. |
| No-op / warm overhead | Under 500 ms wrapper no-op and within 5% of native warm build on selected fixtures. |
| Reliability / source preservation | 100% required fixture passes and no native-source modifications by default. |
| Pilot activation | At least 90% complete supported task without maintainer intervention; report sample size. |
| Retention | At least 50% of activated teams use weekly at day 30; opt-in or interview evidence. |

Run 10-20 external pilot teams, including non-EoS users. Compare to the team's native workflow with identical tools, hardware, cache state and task. Capture task completion, time, errors, abandoned steps, support requests and qualitative reasons. Publish methodology and failure cases; measure retention without mandatory telemetry.

<!-- pagebreak -->
## 19 | 90-day and 12-month execution plan

Schedule is gated and capacity-dependent. Do not start all adapters simultaneously. Each milestone requires an owner, a reproducible fixture and a reviewable PR. Backlog IDs in the companion YAML file correspond to the following epics.

| Time / priority | Epic | Exit evidence |
| --- | --- | --- |
| Days 1-15 / P0 | B01 baseline, B02 gates, B03 schema | Version/host agreement, real host build, protected entry-point denial tests |
| Days 16-30 / P0 | B04 import, B05 adapter, B06 registry | CMake import, one real native MCU fixture, doctor and published status |
| Days 31-45 / P0 | B07 graph/cache, B08 schematic | Incremental and negative tests; schematic/BOM/datasheet parity |
| Days 46-60 / P1 | B09 mechanical, B10 web | Printable enclosure candidate and static open/remix/export |
| Days 61-75 / P1 | B11 EoSim/HIL, B12 firmware | Actual selected target run, logs and bench checks as available |
| Days 76-90 / P1 | B13 release, B14 pilots | Signed reference package, pilot results and real device only if verified |
| Months 4-6 | B15 Linux / native SDK expansion | Buildroot first, then Yocto; selected vendor SDK tests |
| Months 7-9 | B16 enterprise / robotics | Self-hosted runner, optional cache, SBOM policy, ROS 2 fixture |
| Months 10-12 | B17 silicon/AI, B18 governance | Qualified advanced adapters; support policy and compatibility releases |

### Development order and staffing roles

Assign one eBuild core maintainer and one reviewer for graph/import and CLI work, hardware owner for schema/gate/ECAD/MCAD, EoStudio owner for web and IDE, EoSim owner for simulation/HIL, release/security owner for evidence and signing, and developer-experience owner for docs and pilot feedback. These are roles; headcount and dates require approval.

### Stop conditions

Stop expansion if the baseline cannot reproduce, gate negative tests fail, native source changes unexpectedly, a dependency license is unresolved, or the pilot cannot complete its initial workflow. Fix reliability and adoption friction before adding another OS or new product. Allocate maintenance budget to the qualified profiles, not the entire catalog.

<!-- pagebreak -->
## 20 | Governance, release readiness and source register

Maintain MIT licensing of eBuild core; check each dependency, SDK, hardware model, asset and generated document independently. No mandatory subscription or telemetry. A sustainable LTS policy must specify versions, dates, supported hosts/targets, security-fix scope and available maintainers before promising three-to-five-year support. Keep public RFCs, DCO/SPDX conventions, security disclosures and migration notes. [S1-S4]

**Release checklist:** baseline suite passes; exact backend/host profiles qualified; generated artifact and gate evidence verified; security/negative tests pass; documentation and compatibility index updated; signed release and rollback verified; no unqualified safety or universal-support claim. ISO 26262, IEC 61508 and DO-178C require separate qualification/certification processes; evidence generation alone is not certification.

### Source register

[S1] Public eBuild README, status and gate: <https://github.com/embeddedos-org/ebuild> (reviewed 2026-12-14).

[S2] Internal ebuild: Developer Guide (2026-11-15; snapshot 92a7138): internal document; link withheld from the public copy.

[S3] Internal ebuild: Architecture, Internals and Future Plans (2026-11-20): internal document; link withheld from the public copy.

[S4] eBuild architecture and task ledger: <https://github.com/embeddedos-org/ebuild/blob/master/docs/architecture.md> ; <https://github.com/embeddedos-org/ebuild/blob/master/TASKS.md>

[S5] PlatformIO Core: <https://docs.platformio.org/en/latest/core/index.html>

[S6] CMake File API: <https://cmake.org/cmake/help/latest/manual/cmake-file-api.7.html>

[S7] Zephyr West: <https://docs.zephyrproject.org/latest/develop/west/index.html>

[S8] Yocto concepts: <https://docs.yoctoproject.org/dev/overview-manual/concepts.html>

[S9] Bazel caching: <https://bazel.build/remote/caching>

[S10] SLSA provenance: <https://slsa.dev/spec/v1.2/build-provenance>

[S11] Hardware repository and validation: <https://github.com/embeddedos-org/ePhysicalAI-PCB-Hardware-Designs>

[S12] EoStudio: <https://github.com/embeddedos-org/EoStudio>

[S13] EoSim: <https://github.com/embeddedos-org/EoSim>

[S14] Organization inventory: <https://github.com/embeddedos-org> ; EmbeddedOS 2.0 Product and Technology Strategy and PhysicalAI-CAD Master Design V1.0 (14 December 2026).

**Decision for implementation:** approve P0 scope, assign owners, freeze the actual baseline, and create the first cross-repository conformance fixture before expanding the catalog into supported integrations.
