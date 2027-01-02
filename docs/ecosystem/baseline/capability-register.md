# v10 Capability register

> **Status:** Annex to EoS v10.2.1. This edition ([architecture.md](../architecture.md)) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is [Accepted](../../../decisions/README.md); once Accepted, the ADR governs. Repository names updated to current names on 2026-12-15 (see [crosswalk.md](../crosswalk.md)).
>
> Names kept because no current repository carries them: eFleet is deferred, and eos-specs does not exist (the contract/schema home is open decision 4 in [open-decisions.md](../open-decisions.md)). Register entry counts, IDs and evidence text are unchanged; every edit is listed in [ANNEX-CHANGES.md](ANNEX-CHANGES.md).

All 292 entries below are source or refinement records, not unique features, repositories, implementations or successful tests. Source names retained. Read v10 master for precedence and conditional scope. Old gate IDs are in JSON; v10 gates below are the proposed priority for applicable scope. Every entry is planned/unverified.

## Device connectivity and networking

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| A01 eTCPIP | Full TCP/IP stack for MCU: IPv4, IPv6, TCP, UDP, ICMP | eos/net; eNet / D/G | G3 | Connect over a real target interface; reject missing stack and recover link loss within a declared budget. One qualified MCU link and IP stack as required; IPv6 and other protocol variants independently qualified. |
| A02 eNIC | Network interface manager: Ethernet, Wi-Fi, cellular interface management | eos/net; platform drivers / D/G | G3 | Enumerate one actual interface; handle link up/down and bounded reconnection without corrupting state. Qualify only selected workload/profile; retain remaining capability as backlog. |
| A03 eDNS | DNS resolver: DNS client, caching, mDNS | eos/net; selected stack / D/G | G3 | Resolve permitted names, enforce timeouts, and handle failed or stale resolution. Qualify only selected workload/profile; retain remaining capability as backlog. |
| A04 eDHCP | DHCP service: Address allocation and configuration | eos/net; selected stack / D/G | G3 | Acquire, renew and lose a lease safely; verify static fallback policy where required. Qualify only selected workload/profile; retain remaining capability as backlog. |
| A05 eTLS | TLS service: TLS 1.3, certificate validation | eSec policy; platform TLS adapter / D/G | G3 | Reject wrong trust root, hostname, expired credential and invalid chain; test credential renewal. Qualify only selected workload/profile; retain remaining capability as backlog. |
| A06 eVPN | VPN service: Secure remote device connectivity | eNet; host network adapter / G/S | G9 | Prove scoped routes, key revocation and reconnect; no dependency of local control on tunnel. Qualify only selected workload/profile; retain remaining capability as backlog. |
| A07 eMQTT | MQTT broker: MQTT 3.1.1/5.0 | eNet client; gateway profile/Mosquitto / D/G | G3 | Publish and consume versioned events with ACLs; reconnect and deduplicate events; measure queue limits. Mosquitto on gateway; MCU client only. QoS/ACK is not action completion. |
| A08 eCoAP | CoAP service: Constrained device communication | eNet; CoAP adapter / D/G | G9 | Qualify an actual constrained request path with bounded retries and authorization. Qualify only selected workload/profile; retain remaining capability as backlog. |
| A09 eBluetooth | Bluetooth stack: BLE, GATT, pairing and security | eos/drivers; eNet / D/G | G9 | Qualify a selected radio, pairing, GATT permissions, disconnect and credential reset. Qualify only selected workload/profile; retain remaining capability as backlog. |
| A10 eNetDiag | Network diagnostics: Connectivity tests, packet diagnostics | eos/net; operational health adapter / D/G | G3 | Distinguish link, DNS, TLS and broker faults without leaking credentials. Qualify only selected workload/profile; retain remaining capability as backlog. |
| A11 eTime | Time synchronization: NTP, SNTP and PTP | eos time/clock service; host time adapter / D/G/S | G3 | Demonstrate monotonic deadlines across wall-clock changes; mark unsynchronized observations; PTP only on qualified profiles. Monotonic clock at baseline; network time quality at G3; PTP only if selected. |
| A12 eDiscovery | Network discovery: mDNS, DNS-SD and service discovery | eNet; eIPC service registry / G/S | G3 | Discover an approved service without treating discovery as authentication; reject unauthorized endpoint. Qualify only selected workload/profile; retain remaining capability as backlog. |

## Device lifecycle management

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| B01 eRegistry | Device registry: Unique device identities and inventory | eFleet device registry (local prototype in stack) / G/S | G3 | Register unique hardware identity, detect duplicates, reconcile an offline device record. Local inventory first; site/fleet registry G9. |
| B02 eProvision | Provisioning service: First-time enrollment and onboarding | eSec enrollment; eFleet coordinator / D/G/S | G3 | Enroll one device with scoped credentials and audit; reject repeated or unauthorized enrollment. Qualify only selected workload/profile; retain remaining capability as backlog. |
| B03 eDM | Device management: Remote configuration and management | eFleet device management (local prototype) / G/S | G4 | Apply versioned configuration, observe resulting state, handle rejection and offline retry. Local device manager first; remote fleet G9. |
| B04 eOTA | OTA orchestration: Firmware rollout, staged deployment and rollback | eFirmware + eBoot + local updater; eFleet rollout later / D/G/S | G4 | Verify signer and compatibility, interrupt staging/activation, recover a known authorized configuration. Local coherent update G4; fleet campaign G9. |
| B05 eFleet | Fleet manager: Grouping, tagging, fleet policies | eFleet / S | G9 | Roll out to a bounded cohort; pause and reconcile failures before expanding. Qualify only selected workload/profile; retain remaining capability as backlog. |
| B06 eTwin | Device twin: Desired versus reported device state | eDB state/outbox; eFleet reconciliation / G/S | G4 | Keep desired, reported and observed state distinct; reject stale writes and reconcile after reconnect. Local desired/reported config G4; digital twin platform G9. |
| B07 eRemote | Remote diagnostics: Device logs, health and diagnostic access | eos diagnostics; eFleet; eSec / G/S | G4 | Export a redacted support bundle under scoped authorization; record access and timeout. Qualify only selected workload/profile; retain remaining capability as backlog. |
| B08 eConfig | Configuration manager: Versioned device configuration | eos-specs config; device/gateway service; eFleet / D/G/S | G3 | Validate a versioned config; reject unsupported changes and recover last valid configuration. Qualify only selected workload/profile; retain remaining capability as backlog. |
| B09 eFirmwareHub | Firmware repository: Signed firmware image distribution | ebuild/stack release; signed artifact store / G/S/E | G4 | Retrieve an exact authenticated firmware artifact; reject digest/signature mismatch. Qualify only selected workload/profile; retain remaining capability as backlog. |
| B10 eDecommission | Device retirement: Credential revocation and secure retirement | eSec; eFleet / D/G/S | G4 | Revoke credentials and remove enrollment; verify old identity cannot reconnect and required records remain auditable. Local authorized revocation/retirement G4, fleet automation G9. |

## Identity, cryptography and security infrastructure

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| C01 ePKI | Public key infrastructure: Root CA, intermediate CA and device certificates | eSec; selected PKI provider / G/S | G3 | Issue scoped device certificate using offline root/intermediate policy; validate chains and recovery path. Qualify only selected workload/profile; retain remaining capability as backlog. |
| C02 eIAM | Identity management: Users, device identities and service identities | eSec; selected IAM provider / G/S | G3 | Separate users, devices and workloads; deny cross-role access and revoke credentials. Qualify only selected workload/profile; retain remaining capability as backlog. |
| C03 eCert | Certificate lifecycle: Enrollment, renewal and revocation | eSec certificate lifecycle / D/G/S | G4 | Renew and revoke; test expiry and long-disconnected device re-enrollment without bypassing trust. Qualify only selected workload/profile; retain remaining capability as backlog. |
| C04 eVault | Secrets manager: API keys, credentials and secrets | eSec secret references; platform key store / D/G/S | G3 | Retrieve only authorized secret handles, rotate credentials, prevent leakage in logs and model context. Qualify only selected workload/profile; retain remaining capability as backlog. |
| C05 eHSM | Hardware security: Secure element and TPM integration | eSec hardware trust adapter; eos/HAL / D/G/S | G4 | Qualify key operations on selected secure element/TPM; document unsupported capabilities and recovery. Select actual secure element at G0; use only supported key/attestation features. |
| C06 eAttest | Attestation: Device integrity verification | eSec attestation adapter / G/S | G9 | Verify nonce, reference measurements and freshness where hardware supports it; reject invalid evidence. Qualify only selected workload/profile; retain remaining capability as backlog. |
| C07 ePolicy | Authorization: Centralized policy evaluation | eSec policy; receiver-side enforcement / D/G/S | G3 | Deny undeclared operations; bind authorization to action, target and expiry; controller rechecks local limits. Controller local authority constraints at G2, peer/service authorization at G3. |
| C08 eSecOps | Security monitoring: Security event collection and response | eSec + observability; operations / G/S/E | G9 | Exercise security alert triage, containment, remediation and authorized retest. Qualify only selected workload/profile; retain remaining capability as backlog. |
| C09 eVuln | Vulnerability management: CVE tracking and remediation | .github/ebuild; security maintainers / E | G0 | Maintain dependency inventory and issue intake; trace a vulnerability to affected release and remediation decision. Qualify only selected workload/profile; retain remaining capability as backlog. |
| C10 eCrypto | Cryptographic provider: Unified cryptographic API and hardware acceleration | eSec; eos/services/crypto; upstream provider / D/G | G3 | Use vetted provider, reject unsupported/stub crypto in deployable builds; test approved vectors and invalid inputs. Select reviewed provider before any boot/security claim G1; full secure link test G3. |
| C11 eKeyProvision | Secure provisioning: Initial trust establishment and key injection | eSec; ePhysicalAI-PCB-Hardware-Designs manufacturing process / D/G/E | G3 | Bind unique device keys to enrollment without shared production secrets or unlogged key handling. Qualify only selected workload/profile; retain remaining capability as backlog. |
| C12 eAudit | Audit service: Centralized security audit trails | eSec + eDB audit sink / D/G/S | G3 | Correlate authorization and actual outcome; restrict read access and test loss/tamper handling without exposing secrets. Qualify only selected workload/profile; retain remaining capability as backlog. |

## Storage and data infrastructure

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| D01 eFS | Filesystem framework: Unified filesystem interface | eos/services/filesystem; upstream filesystem / D/G | G2 | Verify mount, bounded writes, corrupt state and recovery on actual storage geometry. Qualify only selected workload/profile; retain remaining capability as backlog. |
| D02 eFTL | Flash translation layer: Flash mapping and wear leveling | eos storage/HAL; appropriate flash layer / D | G2 | Qualify erase/write geometry and power cuts; require explicit FTL only when media needs it. Required only for selected media; managed NAND internal FTL is not reimplemented. |
| D03 eSecureStore | Secure storage: Encrypted persistent storage | eSec + eos storage / D/G | G2 | Bind encryption to authorized key lifecycle; reject unauthorized read and recover according to policy. Protected identity/config storage, encryption when applicable; select keys/provider G3. |
| D04 eObject | Object storage: Binary and media object storage | eDB adapter; signed artifact/object store / G/S | G9 | Store and retrieve content-addressed objects; enforce quotas, access, retention and integrity. Qualify only selected workload/profile; retain remaining capability as backlog. |
| D05 eBackup | Backup and restore: Data snapshots and recovery | eDB; eos storage; operator support / D/G/S | G4 | Restore one known-good backup to spare target and verify schema and required records. Qualify only selected workload/profile; retain remaining capability as backlog. |
| D06 eSync | Data synchronization: Device-to-cloud synchronization | eDB outbox; eFleet sync / G/S | G4 | Replay allowed events after disconnection without duplicate effects; reconcile conflicts by defined ownership. Local synchronization/reconciliation; multi-site G9. |
| D07 eStream | Data streaming: Continuous sensor data streams | eos acquisition; eNet/eIPC streaming / D/G | G3 | Bound buffers and handle overload according to data class; record loss and freshness. Qualify only selected workload/profile; retain remaining capability as backlog. |
| D08 eIngest | Data ingestion: High-volume device data collection | eDB event ingestion; gateway adapter / G/S | G3 | Validate schema, event ID and tenant; reject malformed input and handle disk pressure. Qualify only selected workload/profile; retain remaining capability as backlog. |
| D09 eTSDB | Time-series database: Sensor and telemetry histories | eDB time-series adapter; optional upstream DB / G/S | G9 | Measure retention, indexed query latency, storage limits and export; do not introduce a second DB without need. Qualify only selected workload/profile; retain remaining capability as backlog. |
| D10 eLifecycle | Data lifecycle: Retention, archival and deletion | eDB + eSec data policy / G/S | G4 | Prove retention, deletion, archive/export and access enforcement; preserve only authorized evidence. Qualify only selected workload/profile; retain remaining capability as backlog. |

## Observability and operational management

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| E01 eLog | Logging service: Structured system and application logs | eos core logging; gateway logging adapter / D/G | G2 | Emit bounded structured events with clock/boot ID; redact secrets and avoid blocking control. Qualify only selected workload/profile; retain remaining capability as backlog. |
| E02 eMetrics | Metrics service: CPU, RAM, storage and device metrics | eos operational health; host metrics exporter / D/G/S | G3 | Report memory, storage, link and resource health; distinguish unavailable metrics from zero. Qualify only selected workload/profile; retain remaining capability as backlog. |
| E03 eTrace | Distributed tracing: Cross-service execution tracing | eIPC/eFlow/eDB trace contract; host tracing adapter / G/S | G3 | Carry correlation ID across event, task, policy and action outcome without requiring distributed trace service on MCU. Correlation IDs locally first; distributed tracing only where needed. |
| E04 eHealth | Health monitoring: Watchdog and subsystem health | eos watchdog and health service; host supervisor / D/G | G2 | Detect missed progress and recover or enter declared degraded mode; heartbeat alone is not proof of correct control. Qualify only selected workload/profile; retain remaining capability as backlog. |
| E05 eAlert | Alert manager: Thresholds and event notifications | gateway alert adapter; eFlow / G/S | G4 | Test alert suppression, acknowledgment, escalation and delivery failures without control dependency. Local alert escalation G4, fleet G9. |
| E06 eCrash | Crash reporting: Crash dumps and diagnostics | eos diagnostics; eSec redaction / D/G | G4 | Recover a bounded crash record after reboot; verify no raw secrets or prohibited data are exported. Qualify only selected workload/profile; retain remaining capability as backlog. |
| E07 ePerf | Performance monitoring: Latency, scheduling and profiling | eos kernel/runtime instrumentation; EoSim/lab / D/G/E | G2 | Measure task timing, blocking, bus and accelerator interference against declared target budgets. Qualify only selected workload/profile; retain remaining capability as backlog. |
| E08 eTelemetry | Telemetry gateway: Device-to-cloud metrics transport | eNet bridge; eDB outbox; eFleet / G/S | G3 | Forward allowlisted summaries; bounded spool under partition; no raw patient data by default. Qualify only selected workload/profile; retain remaining capability as backlog. |
| E09 eDashboard | Fleet dashboard: Device and fleet visualization | operator UI; eFleet / G/S | G9 | Show actual state, evidence freshness, version and degraded mode; distinguish unknown from healthy. Qualify only selected workload/profile; retain remaining capability as backlog. |
| E10 eIncident | Incident management: Fault tracking and recovery workflows | eSec + eFleet/support; eFlow / G/S/E | G4 | Exercise incident runbook, owner assignment, containment, recovery and verification record. Qualify only selected workload/profile; retain remaining capability as backlog. |

## Developer, build and software distribution infrastructure

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| F01 eCI | CI orchestration: Automated builds and test execution | .github + ebuild / E | G0 | Pin toolchains and actions; fail on missing tests or wrong target architecture. Qualify only selected workload/profile; retain remaining capability as backlog. |
| F02 eCD | CD orchestration: Release and deployment pipelines | ebuild + stack release + eFleet / E/S | G4 | Promote reviewed immutable artifact through evaluation and authorized release; reject unauthorized deploy. Qualify only selected workload/profile; retain remaining capability as backlog. |
| F03 eRegistry | Package registry: Versioned software packages | ebuild/eApps; artifact registry / E/G/S | G4 | Resolve pinned signed package and dependency graph; reject untrusted or incompatible package. Qualify only selected workload/profile; retain remaining capability as backlog. |
| F04 eArtifact | Artifact storage: Firmware, binaries and build artifacts | ebuild/stack; external artifact store / E/S | G4 | Store exact binary, provenance and digest; independently retrieve and verify archived release. Qualify only selected workload/profile; retain remaining capability as backlog. |
| F05 eSBOM | SBOM manager: SPDX/CycloneDX generation and tracking | ebuild + .github / E | G4 | Generate target-specific software/component and AI inventory, including firmware and rights; validate against actual artifact. Qualify only selected workload/profile; retain remaining capability as backlog. |
| F06 eSign | Code signing: Release signing and verification | release engineering; eSec trust policy / E | G4 | Separate signing authority from CI/agents; consumer rejects unsigned or unauthorized artifact. Qualify only selected workload/profile; retain remaining capability as backlog. |
| F07 eTest | Test orchestration: Unit, integration and regression testing | EoSim + .github + component tests / E | G0 | Run nonempty deterministic test suites, negative tests and publish evidence tied to commit/profile. Qualify only selected workload/profile; retain remaining capability as backlog. |
| F08 eHIL | Hardware-in-loop testing: Automated physical hardware testing | EoSim + hardware lab / E | G1 | Run actual board tests with hardware revision, instrumentation and outcome recorded separately from emulation. Qualify only selected workload/profile; retain remaining capability as backlog. |
| F09 eDeps | Dependency manager: Dependency resolution and auditing | ebuild + stack lockfile / E | G0 | Resolve exact revisions and license metadata; recreate dependency closure without floating branch dependencies. Qualify only selected workload/profile; retain remaining capability as backlog. |
| F10 eRelease | Release manager: Versioning, release channels and promotion | stack composition + release engineering / E | G4 | Generate compatibility record, support channel and immutable release manifest; gate promotion on evidence. Qualify only selected workload/profile; retain remaining capability as backlog. |
| F11 eRepro | Reproducible builds: Build provenance and reproducibility | ebuild + stack / E | G4 | Second engineer rebuilds from pinned inputs; compare artifacts or document justified nondeterminism. Native/ebuild build parity G1, repeatability G4, independent reproduction G7. |
| F12 eDocs | Documentation service: Versioned API and developer documentation | eBooks/developer portal + component docs / E/G | G0 | Publish versioned API references and maturity derived from evidence, not hand-copied capability counts. Qualify only selected workload/profile; retain remaining capability as backlog. |

## Application runtime and middleware

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| G01 eAppManager | Application manager: Application lifecycle and supervision | eos runtime; eApps distribution adapter / G | G9 | Install, launch, stop and remove a scoped application; verify permission and data migration behavior. Basic supervisor G1; general app manager G9. |
| G02 eService | Service manager: Start, stop, restart and dependency management | eos task supervision; systemd on Linux / D/G | G1 | Prove bounded startup/shutdown and restart, readiness separate from process existence; avoid dependency cycles. Qualify only selected workload/profile; retain remaining capability as backlog. |
| G03 eContainer | Container runtime: OCI-compatible container support where practical | gateway profile; upstream OCI runtime / G/S | G9 | Demonstrate isolated approved workload with resource and network limits; no raw actuator access. Qualify only selected workload/profile; retain remaining capability as backlog. |
| G04 eVM | Virtual machine manager: Hardware-assisted virtualization | host profile; upstream hypervisor / G/S/X | G9 | Prove isolation and recovery on selected virtualization-capable hardware; no VM requirement on MCU. Qualify only selected workload/profile; retain remaining capability as backlog. |
| G05 eCompositor | Graphics compositor: Window and display composition | Linux UI adapter; optional compositor / G | G9 | Qualify display/input and recovery with bounded CPU/GPU resource use. Optional display/media at G5 if pilot requires; otherwise G9. |
| G06 eGPU | Graphics acceleration: GPU and graphics API integration | OS GPU driver + application graphics API / G | G9 | Verify graphics backend compatibility, memory isolation and reset under load. Optional graphics/codec at G5 if required, otherwise G9. |
| G07 eAudio | Audio framework: Audio routing, codecs and DSP | eos audio drivers; host audio adapter / D/G | G9 | Qualify audio capture/playback, buffer underrun, permissions and latency for selected task. Optional audio at G5 if required, otherwise G9. |
| G08 eMedia | Media framework: Video, camera and media pipelines | eos media driver; host media adapter / G | G9 | Verify selected camera/video pipeline, permissions, buffer lifetime and failure recovery. Optional media cluster G5 if required, otherwise G9. |
| G09 eInput | Input framework: Touch, keyboard, mouse and game controllers | eos input/HAL; host input adapter / G | G9 | Verify authorized input and operator recovery UX; no unintended actions during disconnect/restart. Minimal operator UI at G3; full input framework G9. |
| G10 ePermissions | Permissions manager: Application sandboxing and access control | eSec; OS-native sandbox / D/G/S | G3 | Attempt prohibited filesystem, network and device access; verify denial at enforcement boundary. Qualify only selected workload/profile; retain remaining capability as backlog. |
| G11 eWorkload | Background scheduler: Resource-aware application scheduling | OS scheduler; eFlow tasks; eAI resource admission / G/S | G9 | Bound concurrent workloads, deadlines and cancellations; demonstrate control is not starved. RTOS/host baseline scheduler G1; distributed workload scheduling G9. |
| G12 eServiceDiscovery | IPC service registry: Runtime service registration and lookup | eIPC registry + eNet discovery / G | G3 | Resolve service instance and protocol version; authenticate peer and handle stale registry entry. Qualify only selected workload/profile; retain remaining capability as backlog. |

## Industrial and automotive middleware

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| H01 eCAN | Automotive bus: CAN and CAN-FD | eos/drivers CAN; eNet adapter / D/G | G9 | Qualify one CAN/CAN-FD interface including bus-off, load and loss handling. Qualify only selected workload/profile; retain remaining capability as backlog. |
| H02 eUDS | Automotive diagnostics: UDS diagnostics | domain adapter; eSec authorization / G | G9 | Authorize specific diagnostic functions; test rejected service and prevent unsafe operational changes. Qualify only selected workload/profile; retain remaining capability as backlog. |
| H03 eIndustrial | Industrial automation: Modbus, OPC UA | domain adapter; upstream OPC UA/Modbus / G | G9 | Qualify actual protocol mapping, units, failure behavior and allowed operations. Qualify only selected workload/profile; retain remaining capability as backlog. |
| H04 eRobot | Robotics middleware: Robot communication and component lifecycle | robot domain; selected ROS 2 middleware / G/R | G9 | Qualify a single robot task, frame conventions, loss/restart and controller authority. Qualify only selected workload/profile; retain remaining capability as backlog. |
| H05 eMotion | Motion control: Coordinated motion and actuator abstractions | eos local controller; domain motion layer / D/R | G2 | Demonstrate one guarded control loop and limits independently of AI; full motion framework later. Only safe bench scope at G2; motion-control domain G9. |
| H06 eFieldbus | Fieldbus: EtherCAT, CANopen and related protocols | domain adapter; selected fieldbus stack / D/G | G9 | Measure actual bus cycle, timeouts, topology and recovery for intended task. Qualify only selected workload/profile; retain remaining capability as backlog. |
| H07 eFusion | Sensor fusion: IMU, GNSS, camera and sensor fusion | eos sensor pipeline; eAI/domain adapter / D/R | G9 | Verify timestamps, frame alignment, uncertainty and invalid sensor handling. Classical required controller estimator G2 if selected; world/robot fusion G5/G9. |
| H08 eVehicle | Vehicle networking: Automotive communication abstraction | automotive domain adapter / D/G | G9 | Define signal semantics, access, timeout and required domain evidence before vehicle use. Qualify only selected workload/profile; retain remaining capability as backlog. |
| H09 eSafety | Functional safety: Safety monitoring and fault management | eos control/protection + domain safety owner / D/R | G2 | Define hazards and fallback; prove AI/broker/host loss cannot defeat required protection on selected rig. Hazard requirements G0, protection G2; domain certification separate. |
| H10 eRedundancy | Redundancy management: Failover, voting and health supervision | domain safety; hardware and controller design / D/R | G9 | Analyze common-cause faults and demonstrate intended failover behavior on qualified configuration. Qualify only selected workload/profile; retain remaining capability as backlog. |
| H11 eFlight | Flight systems: Flight-control integration framework | eos-aero domain / D/R | G9 | Define specific intended function, hazards, simulation and hardware evidence; no flight qualification inferred. Qualify only selected workload/profile; retain remaining capability as backlog. |
| H12 ePower | Power management: Battery, charging and energy management | eos/power; HAL/BSP / D/G | G2 | Measure brownout, watchdog, thermal and energy constraints; prove required recovery behavior. Qualify only selected workload/profile; retain remaining capability as backlog. |

## Cloud and edge computing

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| I01 eCloudControl | Cloud control plane: Centralized platform management | eFleet control plane / S | G9 | Manage approved sites and roles; preserve local autonomy and recover control-plane failure. Qualify only selected workload/profile; retain remaining capability as backlog. |
| I02 eEdge | Edge orchestration: Workload deployment and management | eFleet workload adapter; host runtime / G/S | G9 | Deploy an authorized workload to compatible host and verify resource limits and rollback. Qualify only selected workload/profile; retain remaining capability as backlog. |
| I03 eGateway | IoT gateway: Device-to-cloud communication | gateway profile; eNet/eIPC / G | G3 | Validate selected device-to-site bridge, identity, protocol semantics and outage behavior. Local gateway only G3; cloud bridge G9. |
| I04 eBroker | Message broker: Distributed messaging | gateway Mosquitto; optional site bridge / G/S | G3 | Verify authenticated topics, bounded queues and reconnect; higher-scale broker only with measured need. Qualify only selected workload/profile; retain remaining capability as backlog. |
| I05 eAPI | API gateway: API routing, authentication and rate limiting | gateway application API + eSec / G/S | G3 | Authorize operation at receiver, validate schema and rate limit; reject expired/incorrectly scoped requests. Local scoped operator API G3; scalable API gateway later. |
| I06 eCloudIAM | Cloud identity: Users, organizations and tenant management | eSec IAM provider + eFleet tenancy / S | G9 | Prove tenant separation, federated identity and lifecycle; local control not dependent on external SSO. Qualify only selected workload/profile; retain remaining capability as backlog. |
| I07 eTwinCloud | Device shadow service: Desired/reported device state | eFleet twin; eDB local state / G/S | G9 | Reconcile desired and reported versions across offline sites; no stale command replay. Qualify only selected workload/profile; retain remaining capability as backlog. |
| I08 eFleetAnalytics | Fleet analytics: Fleet-level analytics | eFleet analytics; eDB export / S | G9 | Aggregate authorized measurements with version, completeness and quality metadata. Qualify only selected workload/profile; retain remaining capability as backlog. |
| I09 eEdgeSync | Edge synchronization: Offline-first data synchronization | eDB outbox; eFleet sync / G/S | G4 | Resume bounded offline sync with deduplication and conflict policy; no data leakage across tenants. Qualify only selected workload/profile; retain remaining capability as backlog. |
| I10 eCommand | Remote command service: Secure remote device commands | eFleet request adapter; eSec; local controller / S/G/D | G9 | Reject stale, unauthorized or wrong-mode remote request; reconcile unknown result before retry. Qualify only selected workload/profile; retain remaining capability as backlog. |
| I11 eCloudStorage | Cloud storage: Device backups and object storage | eFleet storage adapter; eDB backup / S | G9 | Test tenant-scoped backups, restore, encryption, retention and cost/quotas. Qualify only selected workload/profile; retain remaining capability as backlog. |
| I12 eModelHub | Model distribution: AI model distribution and versioning | eAI model registry metadata + artifact distribution / G/S/E | G4 | Resolve signed model by digest, verify compatibility and prevent unauthorized activation. Authenticated artifact distribution G4; model activation G5. |
| I13 eDigitalTwin | Digital twin platform: Device and physical-system models | eDB typed state + EoSim models + eFleet / G/S/E | G9 | Distinguish desired/reported state, simulated predictions and measured reality; calibrate and record model limits. Qualify only selected workload/profile; retain remaining capability as backlog. |
| I14 eWorkflow | Workflow orchestration: Automated cloud and device workflows | eFlow; optional eFleet workflow adapter / G/S | G9 | Persist task checkpoints and reconcile outcomes after restart; no duplicate physical action. Basic deterministic event handler at G3; durable workflows/agent orchestration G9. |

## AI infrastructure services

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| J01 eModelHub | Model registry: Versioned model storage | eAI model registry metadata; artifact store / G/E | G5 | Register exact task/model/runtime/preprocessing identity and provenance; reject missing mandatory metadata. Artifact metadata and rights G4; model admission G5. |
| J02 eModelDeploy | Model deployment: Model rollout and rollback | eAI admission + local updater; eFleet later / D/G/S | G5 | Authenticate stage/test/activate compatible model; recover prior approved set after failure. Only model-scoped lifecycle after G4 verified local updater. |
| J03 eModelConvert | Model conversion: ONNX and TFLite conversion | eAI engineering tools; ebuild / E | G5 | Convert selected model reproducibly; compare reference vectors and record operator limitations. Only conversion needed for first real model; other formats separately qualified. |
| J04 eModelOpt | Model optimization: Quantization and hardware optimization | eAI engineering tools; backend vendor tools / E | G5 | Measure quality, size, latency and energy before/after quantization on actual target. Qualify only selected workload/profile; retain remaining capability as backlog. |
| J05 eNPU | AI accelerator manager: NPU and accelerator abstraction | eAI accelerator delegate; OS drivers / D/G | G5 | Qualify one available backend; reject unsupported operators and account for memory; no mock success. Only selected delegate, unsupported fails closed. |
| J06 eInference | Inference scheduler: CPU/GPU/NPU scheduling | eAI runtime; OS resource scheduler / D/G | G5 | Enforce bounded inference jobs, memory and cancellation; measure interference and fallback. Bounded admission; server multi-GPU separately qualified. |
| J07 eFeature | Feature store: Reusable AI feature data | eDB context fabric; eAI preprocessing / G/S | G9 | Version feature definitions and lineage; prevent stale or unauthorized feature retrieval. Qualify only selected workload/profile; retain remaining capability as backlog. |
| J08 eFederation | Federated learning manager: Distributed training coordination | eAI research lane / X/S | G9 | Evaluate privacy, update authorization and rollback on isolated research data; no silent production learning. Qualify only selected workload/profile; retain remaining capability as backlog. |
| J09 eAIObserve | AI observability: Inference latency and accuracy metrics | eAI metrics; eDB/observability / D/G/S | G5 | Record actual model version, latency, errors and task metrics with appropriate ground truth; no fabricated scores. Qualify only selected workload/profile; retain remaining capability as backlog. |
| J10 eAgent | Agent runtime: Agent lifecycle and tool permissions | eFlow task runtime; eAI/eVera / G/S | G9 | Enforce versioned agent registry, scoped tools/memory/budgets, cancellation and action reconciliation. Read-only isolated experiments can precede G9, deploy action-capable only after prerequisite gates. |
| J11 eVector | Vector database: Embedding storage and similarity search | eDB context/search adapter; optional vector index / G/S | G9 | Benchmark retrieval quality/access separation and deletion; choose index only if justified. Vector store not mandatory; first eDB scoped retrieval, measured need required. |
| J12 eAISecurity | AI security: Model integrity and AI-specific policy controls | eAI + eSec + release engineering / D/G/S/E | G5 | Reject untrusted, oversized or incompatible model; verify tool authorization and prompt-injection boundaries. Qualify only selected workload/profile; retain remaining capability as backlog. |

## Enterprise management services

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| K01 eOrg | Organization management: Multi-organization administration | eFleet enterprise tenant layer; eSec / S | G9 | Create isolated organizations with audited ownership and access boundaries. Qualify only selected workload/profile; retain remaining capability as backlog. |
| K02 eSSO | Enterprise SSO: SAML and OIDC integration | eSec IAM provider / S | G9 | Qualify federation, revocation and account recovery; no requirement for offline controllers. Qualify only selected workload/profile; retain remaining capability as backlog. |
| K03 eEnterprisePolicy | Policy management: Organization-wide rules | eSec policy; eFleet distribution / S/G | G9 | Version organization policy, scope to site/device, reject incompatible change and retain authorized local policy. Qualify only selected workload/profile; retain remaining capability as backlog. |
| K04 eAsset | Asset management: Hardware and software inventory | eFleet registry; ePhysicalAI-PCB-Hardware-Designs inventory metadata / S | G9 | Reconcile hardware/software asset identities and support status with actual observed device records. Qualify only selected workload/profile; retain remaining capability as backlog. |
| K05 eLicense | License management: Software licensing and entitlements | eApps + ebuild rights inventory; optional enterprise adapter / S/E | G9 | Track artifact licenses and permitted entitlements without disabling required physical safety on license loss. Qualify only selected workload/profile; retain remaining capability as backlog. |
| K06 eCompliance | Compliance management: Evidence collection and reporting | .github/stack evidence ledger; eSec / E/S | G7 | Export scoped requirements/test/support evidence; no certification asserted from documents alone. Evidence and applicability review from G0; independent maintainability check G7. |
| K07 eEnterpriseBackup | Backup management: Enterprise backup policies | eDB backup; eFleet enterprise storage / S | G9 | Prove restore and recovery objectives for authorized tenant data. Qualify only selected workload/profile; retain remaining capability as backlog. |
| K08 eNotify | Notification service: Email, push, SMS and system notifications | eFlow + eSyncBridge-Agents/notification adapters / G/S | G9 | Deliver approved notification, avoid duplicates/loops, redact data and handle external outage. Qualify only selected workload/profile; retain remaining capability as backlog. |
| K09 eWorkflow | Workflow engine: Enterprise process automation | eFlow; enterprise adapters / G/S | G9 | Demonstrate durable scoped workflow with approvals and replay-safe external operations. Qualify only selected workload/profile; retain remaining capability as backlog. |
| K10 eSupport | Support portal: Support cases and device diagnostics | eFleet support UI; operator support / S | G9 | Open and resolve a support case with consent-scoped diagnostic evidence and access audit. Qualify only selected workload/profile; retain remaining capability as backlog. |

## Hardware and silicon enablement

| ID / name | Requirement | Owner / profile | v10 gate | Acceptance / scope |
| --- | --- | --- | --- | --- |
| L01 eBSP | Board support manager: Validated board packages | eos/boards; EoSim; hardware lab / D/G/E | G1 | Boot and operate one exact board revision; descriptor alone does not qualify a BSP. Qualify only selected workload/profile; retain remaining capability as backlog. |
| L02 eDeviceTree | Device tree manager: Hardware description and configuration | eos devicetree/BSP; platform adapter / D/G/E | G1 | Validate hardware description against actual board, interrupts, pins and buses; reject mismatch. Qualify only selected workload/profile; retain remaining capability as backlog. |
| L03 eCompat | Firmware compatibility: Hardware/software compatibility | eos-specs + stack compatibility manifest / E/D/G | G0 | Reject incompatible hardware/firmware/model/policy combinations; maintain approved migration path. Qualify only selected workload/profile; retain remaining capability as backlog. |
| L04 eDrivers | Driver registry: Versioned and validated driver catalogue | eos/drivers; ebuild capability inventory / D/G/E | G1 | List driver version/board/peripheral/test evidence; unsupported operation returns explicit error. Qualify only selected workload/profile; retain remaining capability as backlog. |
| L05 ePowerProfile | Power profiling: Hardware power characterization | eos/power; EoSim/lab / D/G/E | G2 | Measure actual idle/active/inference power and thermal profile under specified workload. Measured board power/thermal at G2; product-specific tests. |
| L06 eHWDiag | Hardware diagnostics: Board and peripheral testing | eos diagnostics; EoSim/lab / D/G/E | G1 | Check actual peripherals, reset cause, memory and faults using authorized diagnostics. Qualify only selected workload/profile; retain remaining capability as backlog. |
| L07 eFPGA | FPGA runtime: FPGA configuration and management | eFPGA research + eos FPGA adapter / X/D/G | X2 | Qualify signed bitstream and hardware interface in a defined experiment; preserve conventional fallback. Research FPGA only X2; promotion independently qualified. |
| L08 eAccelerator | Accelerator runtime: NPU, DSP and GPU integration | OS accelerator drivers + eAI delegate / D/G | G5 | Record selected driver, firmware, operator support and memory/timing behavior; reject incompatible target. Qualify only selected workload/profile; retain remaining capability as backlog. |
| L09 eHWInventory | Hardware inventory: Hardware identification and revision tracking | eos/BSP identity; eFleet registry / D/G/E | G1 | Capture actual board and component revisions; identify mismatch before provisioning/update. Qualify only selected workload/profile; retain remaining capability as backlog. |
| L10 eFactory | Manufacturing provisioning: Production programming and device enrollment | ePhysicalAI-PCB-Hardware-Designs manufacturing; eSec enrollment; ebuild / E/D | G9 | Exercise production programming, unique identity, calibration record and controlled ownership transfer. Basic local unique enrollment G3; production factory automation G9 after qualification. |
| L11 eBoardTest | Hardware test automation: Automated board qualification | EoSim + ebuild + hardware lab / E | G1 | Automate repeatable on-board tests, retain fixture/software/board identities and separate simulation results. Qualify only selected workload/profile; retain remaining capability as backlog. |

## Source B aliases and extra scope (63)

| ID | Source name / requirement | Canonical IDs | v10 gates | Owner / acceptance |
| --- | --- | --- | --- | --- |
| S2-01 | Device Management (eDM): Device registration, provisioning, inventory, remote configuration and fleet management | B01, B02, B03, B05 | G3, G4, G9 | eFleet device registry (local prototype in stack); eSec enrollment; eFleet coordinator; eFleet device management (local prototype); eFleet; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-02 | OTA Management Server: Centralized firmware distribution, rollout groups, staged deployment, rollback and update monitoring | B04, B09, F02 | G4 | eFirmware + eBoot + local updater; eFleet rollout later; ebuild/stack release; signed artifact store; ebuild + stack release + eFleet; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-03 | Identity & Access Management (eIAM): Users, devices, roles, SSO, OAuth2/OIDC, MFA and authorization | C02, C07, K02 | G3, G9 | eSec; selected IAM provider; eSec policy; receiver-side enforcement; eSec IAM provider; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-04 | Certificate Authority (eCA): Device certificates, PKI, certificate issuance, rotation and revocation | C01, C03 | G3, G4 | eSec; selected PKI provider; eSec certificate lifecycle; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-05 | Cloud/Edge Gateway (eGateway): Secure device-to-cloud communication, protocol translation and message routing | I03, I04, I05 | G3 | gateway profile; eNet/eIPC; gateway Mosquitto; optional site bridge; gateway application API + eSec; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-06 | Observability Platform (eObserve): Logs, metrics, traces, health monitoring, alerts and diagnostics | E01, E02, E03, E04, E05, E06, E07, E08, E09, E10 | G2, G3, G4, G9 | eos core logging; gateway logging adapter; eos operational health; host metrics exporter; eIPC/eFlow/eDB trace contract; host tracing adapter; eos watchdog and health service; host supervisor; gateway alert adapter; eFlow; eos diagnostics; eSec redaction; eos kernel/runtime instrumentation; EoSim/lab; eNet bridge; eDB outbox; eFleet; operator UI; eFleet; eSec + eFleet/support; eFlow; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-07 | Secrets Management (eVault): Secure key storage, credential management, rotation and hardware-backed secrets | C04, C05 | G3, G4 | eSec secret references; platform key store; eSec hardware trust adapter; eos/HAL; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-08 | Networking Service (eNet): Unified network management, TCP/IP, Wi-Fi, Ethernet, BLE, cellular and VPN integration | A01, A02, A06, A07, A09, A10 | G3, G9 | eos/net; eNet; eos/net; platform drivers; eNet; host network adapter; eNet client; gateway profile/Mosquitto; eos/drivers; eNet; eos/net; operational health adapter; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-09 | eMQTT: MQTT broker and client infrastructure | A07, I04 | G3 | eNet client; gateway profile/Mosquitto; gateway Mosquitto; optional site bridge; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-10 | eDDS: Data Distribution Service for robotics and real-time systems | H04 | G9 | robot domain; selected ROS 2 middleware; Qualify one DDS/ROS 2 RMW adapter with bounded queues, QoS and loss behavior; use only in selected robot profile. |
| S2-11 | eDiscovery: Device and service discovery | A12, G12 | G3 | eNet; eIPC service registry; eIPC registry + eNet discovery; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-12 | eSync: Time synchronization using NTP/PTP | A11 | G3 | eos time/clock service; host time adapter; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-13 | eStorage: Unified filesystem, storage management and encryption | D01, D02, D03, D10 | G2, G4 | eos/services/filesystem; upstream filesystem; eos storage/HAL; appropriate flash layer; eSec + eos storage; eDB + eSec data policy; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-14 | eBackup: Device and application backup and recovery | D05, K07 | G4, G9 | eDB; eos storage; operator support; eDB backup; eFleet enterprise storage; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-15 | eContainer: Lightweight application/container runtime | G03 | G9 | gateway profile; upstream OCI runtime; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-16 | eVirtual: Hardware and application virtualization | G04 | G9 | host profile; upstream hypervisor; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-17 | eScheduler: Distributed task and workload orchestration | G11, I02, I14 | G9 | OS scheduler; eFlow tasks; eAI resource admission; eFleet workload adapter; host runtime; eFlow; optional eFleet workflow adapter; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-18 | eMessage: Event bus, queues and asynchronous messaging | D07, D08, A07, I04 | G3 | eos acquisition; eNet/eIPC streaming; eDB event ingestion; gateway adapter; eNet client; gateway profile/Mosquitto; gateway Mosquitto; optional site bridge; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-19 | eConfig: Centralized configuration and policy management | B08, K03 | G3, G9 | eos-specs config; device/gateway service; eFleet; eSec policy; eFleet distribution; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-20 | eAPI: API gateway, service registry and API lifecycle management | I05, G12 | G3 | gateway application API + eSec; eIPC registry + eNet discovery; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-21 | eCI: Continuous integration and automated builds | F01 | G0 | .github + ebuild; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-22 | eCD: Continuous delivery and deployment | F02 | G4 | ebuild + stack release + eFleet; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-23 | eTest: Automated unit, integration and hardware-in-loop testing | F07, F08 | G0, G1 | EoSim + .github + component tests; EoSim + hardware lab; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-24 | eDebug: Remote debugging and device diagnostics | B07, E06, L06 | G1, G4 | eos diagnostics; eFleet; eSec; eos diagnostics; eSec redaction; eos diagnostics; EoSim/lab; Scope interactive debugging to authorized maintenance mode; test audit, redaction and disable-on-production policy. |
| S2-25 | eTrace: Execution tracing and performance profiling | E03, E07 | G2, G3 | eIPC/eFlow/eDB trace contract; host tracing adapter; eos kernel/runtime instrumentation; EoSim/lab; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-26 | ePackage: Package manager and dependency resolver | F03, F09 | G0, G4 | ebuild/eApps; artifact registry; ebuild + stack lockfile; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-27 | eRegistry: Binary, firmware and container artifact registry | F03, F04, B09 | G4 | ebuild/eApps; artifact registry; ebuild/stack; external artifact store; ebuild/stack release; signed artifact store; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-28 | eSDK: Versioned SDK distribution and developer environment management | F09, F12 | G0 | ebuild + stack lockfile; eBooks/developer portal + component docs; Distribute a pinned SDK and toolchain; build the reference app from clean environment; verify compiler and dependency identity. |
| S2-29 | eDocs: API documentation generation and hosting | F12 | G0 | eBooks/developer portal + component docs; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-30 | eCompliance: SBOM, vulnerability scanning and compliance evidence | F05, C09, K06 | G0, G4, G7 | ebuild + .github; .github/ebuild; security maintainers; .github/stack evidence ledger; eSec; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-31 | eSecurity: Centralized security policy enforcement | C07, C08, K03 | G3, G9 | eSec policy; receiver-side enforcement; eSec + observability; operations; eSec policy; eFleet distribution; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-32 | eHSM: Hardware security module integration | C05 | G4 | eSec hardware trust adapter; eos/HAL; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-33 | eAttest: Device identity and remote attestation | C02, C06 | G3, G9 | eSec; selected IAM provider; eSec attestation adapter; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-34 | eFirewall: Host and network firewall management | C07, A06 | G3, G9 | eSec + host network policy; Verify default-deny inbound/egress, explicitly allowed flows and recovery; firewall does not replace application authorization. |
| S2-35 | eIDS: Intrusion detection and anomaly detection | C08, E05 | G4, G9 | eSec + observability; Evaluate selected detection on authorized fixtures; measure false alerts and response; no intrusion detection claim without validation. |
| S2-36 | eAudit: Centralized security audit and compliance logs | C12, K06 | G3, G7 | eSec + eDB audit sink; .github/stack evidence ledger; eSec; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-37 | eVuln: Vulnerability and CVE management | C09 | G0 | .github/ebuild; security maintainers; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-38 | ePolicy: Device security policies and enforcement | C07, K03 | G3, G9 | eSec policy; receiver-side enforcement; eSec policy; eFleet distribution; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-39 | ePrivacy: Data privacy, consent and data lifecycle controls | D10, C07 | G3, G4 | eSec + eDB privacy policy; Demonstrate consent/authorization where applicable, deletion/retention and bounded export with audit; no sensitive context leakage. |
| S2-40 | eIdentity: Enterprise user identity and SSO | C02, K02 | G3, G9 | eSec; selected IAM provider; eSec IAM provider; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-41 | eChat: Messaging and team communication | K08 | G9 | eOffice/eApps; eSyncBridge-Agents adapter; Integrate approved messaging service with identities, retention, scoped channels and loop prevention; optional application. |
| S2-42 | eMeet: Video and audio conferencing | K08 | G9 | eOffice/eApps; approved conferencing adapter; Test consent, identity, media permissions and network loss; conferencing not required for EoS control. |
| S2-43 | eNotify: Push notifications and alerts | K08 | G9 | eFlow + eSyncBridge-Agents/notification adapters; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-44 | eWorkflow: Workflow and business process automation | K09, I14 | G9 | eFlow; enterprise adapters; eFlow; optional eFleet workflow adapter; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-45 | eCRM: Customer relationship management | K01, K04 | G9 | eApps enterprise integration; eSyncBridge-Agents connector; Integrate selected CRM using scoped credentials and audit; no new CRM kernel subsystem. |
| S2-46 | eERP: Enterprise resource planning | K01, K04 | G9 | eApps enterprise integration; Integrate selected ERP via versioned adapter and permissions; isolate financial/business data. |
| S2-47 | eAnalytics: Reporting, dashboards and analytics | I08, E09 | G9 | eFleet analytics; eDB export; operator UI; eFleet; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-48 | eSearch: Cross-platform search engine | J11 | G9 | eDB context fabric; eApps search UI; Search only authorized indexed sources; evaluate relevance, provenance, stale content and removal. |
| S2-49 | eSync: Cross-device data synchronization | D06, I09 | G4 | eDB outbox; eFleet sync; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-50 | eCloud: Cloud storage and synchronization backend | I11, D06 | G4, G9 | eFleet storage adapter; eDB backup; eDB outbox; eFleet sync; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-51 | eBackup: Enterprise backup and disaster recovery | D05, K07 | G4, G9 | eDB; eos storage; operator support; eDB backup; eFleet enterprise storage; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-52 | eIoT: Complete IoT device management framework | B01, B02, B03, B04, B05, I01, I03 | G3, G4, G9 | eFleet device registry (local prototype in stack); eSec enrollment; eFleet coordinator; eFleet device management (local prototype); eFirmware + eBoot + local updater; eFleet rollout later; eFleet; eFleet control plane; gateway profile; eNet/eIPC; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-53 | eFleet: Industrial device fleet management | B05 | G9 | eFleet; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-54 | eRobot: Robotics middleware and hardware abstraction | H04 | G9 | robot domain; selected ROS 2 middleware; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-55 | eMotion: Motor, actuator and motion-control framework | H05 | G2 | eos local controller; domain motion layer; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-56 | eSensor: Unified sensor management and data acquisition | D07, H07 | G2, G3, G9 | eos sensor service/HAL; domain adapter; Qualify actual acquisition, explicit validity/units, calibration, timestamp, overflow and loss. |
| S2-57 | eCAN: CAN, CAN-FD and automotive communication services | H01 | G9 | eos/drivers CAN; eNet adapter; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-58 | eIndustrial: Modbus, OPC UA and industrial protocol stack | H03 | G9 | domain adapter; upstream OPC UA/Modbus; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-59 | eSafety: Functional safety monitoring and fault management | H09, H10 | G2, G9 | eos control/protection + domain safety owner; domain safety; hardware and controller design; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-60 | eTelemetry: Device telemetry collection and streaming | E08 | G3 | eNet bridge; eDB outbox; eFleet; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-61 | eEdge: Edge computing workload management | I02 | G9 | eFleet workload adapter; host runtime; All applicable linked requirements pass; confirm source-specific scope during G0. |
| S2-62 | eMesh: Device mesh networking | A02, A09 | G3, G9 | eNet mesh adapter; Evaluate one actual mesh protocol with topology change, authentication, bounded resources and failure recovery. |
| S2-63 | eDigitalTwin: Digital twin management and synchronization | I13, B06, I07 | G4, G9 | eDB typed state + EoSim models + eFleet; eDB state/outbox; eFleet reconciliation; eFleet twin; eDB local state; All applicable linked requirements pass; confirm source-specific scope during G0. |

## Cross-project requirements (12)

| ID | Requirement | References | Acceptance |
| --- | --- | --- | --- |
| CP01 | Unified service discovery | A12, G12 | Authenticate discovered peer; test stale registry entries. |
| CP02 | Version compatibility framework | L03, F10 | Reject incompatible combinations, negotiate supported protocol versions. |
| CP03 | Common configuration format | B08 | Schema and migration tests; rollback invalid configuration. |
| CP04 | Unified error codes | G0 / eos-specs | Typed status; unsupported and invalid are distinct from successful zero values. |
| CP05 | Common event model | D07, D08 | Versioned envelope, IDs, units, validity, timestamps and origin. |
| CP06 | Resource accounting | E07, J06 | Budget memory, CPU, DMA, thermal, power, queues and inference. |
| CP07 | Service isolation | G10, G02 | Test denied accesses and restart/dependency failure. |
| CP08 | Offline-first operation | D06, I09 | Exercise internet, broker and identity failure separately. |
| CP09 | Interoperability standards | A07, H03, H04 | Qualify selected adapters using conformance fixtures. |
| CP10 | Lifecycle and migration support | D05, B04, L03 | Recover across update/power loss and restore to spare target. |
| CP11 | Common API authentication | C02, C07, I05 | Shared trust semantics and enforcement at every receiver. |
| CP12 | Release compatibility matrix | F10, L03 | Generate from pinned artifacts and actual target evidence. |

## Hardware requirements (32)

| ID | Requirement | Owner | v10 gates | Acceptance |
| --- | --- | --- | --- | --- |
| HW01 | Hardware identity/BOM/errata | ePhysicalAI-PCB-Hardware-Designs | G0 | Exact revisions, supplier limits and compatible profile recorded |
| HW02 | ISA/ABI/privilege | eos | G0, G1 | Startup and ABI tests on named target; privilege boundary defined |
| HW03 | HSI/reg map versioning | ePhysicalAI-PCB-Hardware-Designs + eos-specs | G0 | Generated header/RTL/mock agree; invalid revision rejected |
| HW04 | Clock/reset/power domains | ePhysicalAI-PCB-Hardware-Designs + eos | G1 | Reset/clock fault tests and defined startup outputs |
| HW05 | Interconnect access control | ePhysicalAI-PCB-Hardware-Designs + eos | G1, G2, X2 | Unapproved master cannot reach protected regions |
| HW06 | DMA/cache/IRQ ownership | eos | G1, G2, G4 | Stress and restart tests; no stale/overwritten buffers |
| HW07 | Memory hierarchy and map | eos/ePhysicalAI-PCB-Hardware-Designs | G0, G1 | Linker/MPU/MMU and reserved regions checked |
| HW08 | DRAM init/training if applicable | BSP | G1 | Selected board memory tests and recovery behavior |
| HW09 | Flash cell/media taxonomy | ePhysicalAI-PCB-Hardware-Designs/eos | G0 | Exact part and raw/managed responsibilities documented |
| HW10 | Raw flash geometry/program semantics | eos | G2 | Misaligned/out-of-range/invalid operations rejected |
| HW11 | Raw NAND ECC/OOB/bad blocks | eos | G2 | Correctable/uncorrectable and bad-block handling verified |
| HW12 | Managed storage flush/cache | eos | G2 | Power-cut/durability checks match declared guarantees |
| HW13 | Wear/retention budgeting | eos + ePhysicalAI-PCB-Hardware-Designs | G2 | Workload and vendor limits support target life or migration |
| HW14 | Media health and full behavior | eos/health | G2 | Bounded logs, full-device response, supported health flags |
| HW15 | Boot ROM media compatibility | eBoot/BSP | G1 | Selected media boots using exact ROM constraints |
| HW16 | Authorized flashing paths | eFirmware/ePhysicalAI-PCB-Hardware-Designs | G1, G4 | Correct target/image and logged verification; no unauthorized write |
| HW17 | Factory identity and debug lifecycle | eSec/ePhysicalAI-PCB-Hardware-Designs | G4, G7 | Unique enrollment, approved irreversible-operation controls |
| HW18 | A/B or alternative recovery | eBoot/eFirmware | G4 | Interruptions at tested stages restore authorized operable configuration |
| HW19 | Security epoch / data migration | eBoot/eSec/eDB | G4 | Failed trial cannot destroy authorized recovery; old forbidden image rejected |
| HW20 | XIP and storage contention | eos | G2, G4 | Required control remains within validated bounds or enters approved fallback |
| HW21 | PCB SI/PI/thermal/EMC | ePhysicalAI-PCB-Hardware-Designs | G1, G7 | Intended-use electrical/environmental evidence |
| HW22 | Independent control/protection | eos/ePhysicalAI-PCB-Hardware-Designs | G1, G2, G4 | Controlled fault tests and authority/common-cause analysis |
| HW23 | RTL style, lint and simulation | hardware research | X1, X2 | Repeatable regression and reviewed failures |
| HW24 | Assertions/formal/CDC/RDC | hardware verification | X2 | Critical properties and crossing checks with assumptions |
| HW25 | Functional/code coverage and V&V | hardware verification | X2 | Requirement coverage with reviewed exclusions and test results |
| HW26 | FPGA constraints and bitstream | eFPGA research | X2 | Named board/bitstream and measured timing/workload |
| HW27 | Analog/mixed signal verification | ePhysicalAI-PCB-Hardware-Designs research | X3 | Required PVT/extracted/mismatch tests |
| HW28 | ASIC synthesis/DFT/physical signoff | conditional epu | X3 | Foundry-required checks and approved test plan |
| HW29 | Fab, package, silicon characterization | conditional epu/partner | X4 | Actual test/errata and qualification records |
| HW30 | Board test, fixture and factory trace | ePhysicalAI-PCB-Hardware-Designs/EoSim | G7, X4 | Reproducible test, calibrated instruments and traceable release |
| HW31 | Supply/repair/migration and tool rights | release/support | G7 | Approved alternatives or plan, backups, maintainers and funding |
| HW32 | Separation of dev and production authority | .github/ebuild/eSec | G0, G7 | AI/CI cannot self-approve signing, factory security state or release |

## Agentic and v10 refinements (48)

| ID | Requirement | Owner | Gates | Acceptance |
| --- | --- | --- | --- | --- |
| AO01 | Versioned agent registry/package lifecycle | eFlow/eAI | G9 | Exact owner, model, prompts, tools, rights, budgets and evaluation approved; altered package re-reviewed. |
| AO02 | Durable execution, delegation and uncertain outcomes | eFlow | G9 | Crash after an external action reconciles actual state, no blind replay. |
| AO03 | Scoped memory and data rights | eDB/eSec | G9 | Tenant/purpose filters and revocation/deletion tested at index and retrieval. |
| AO04 | Inherited task budgets | eFlow/eAI | G9 | Loop/delegation cannot exceed parent time/tool/cost/resource budget. |
| AO05 | Agent and worker isolation | eSec/platform | G9 | Undeclared file, device, network, secret and key access denied. |
| AO06 | Operator task/approval console | gateway/eFlow | G9 | Pause/revoke, failures, actual results and audit export visible. |
| AO07 | Versioned MCP and external agent adapters | eFlow/eSyncBridge-Agents | G9 | No authority expansion, cancellation and task semantics preserved. |
| AO08 | Continuous controlled threat validation | eSec/EoSim | G7, G9 | Authorized fixtures, finding/remediation/retest evidence, no live unsafe tests. |
| V1001 | Canonical layer/plane/profile vocabulary | eos-specs | G0 | Every old view maps to one stable layer/domain/zone; no conflicting gate IDs. |
| V1002 | Single schema and composer authorities | technical steering | G0 | Resolve aliases/private existence and assign one normative owner; no duplicate source. |
| V1003 | Default-deny flow matrix | eos-specs/eSec | G0, G3 | Every cross-zone operation is explicit; negative tests deny direct agent/controller, updater and signer flows. |
| V1004 | Controller authority lifecycle | eos control | G2, G3 | Startup self-test, epoch and lease expiry, restart, protective and maintenance transitions measured. |
| V1005 | Deployable unit inventory and privilege split | gateway profile | G3 | Manifest-derived count; per-unit identity/ACL/readiness/dependency/failure map, no circular boot. |
| V1006 | Native and portable build parity | ebuild | G1, G7 | Compare native west/BitBake and ebuild on pinned inputs; independent rebuild or explained variance. |
| V1007 | Platform and HSI capability admission | eos/ePhysicalAI-PCB-Hardware-Designs/eos-specs | G0, G1 | Board/ABI/revision, missing required capability explicitly rejected; no board catalog claim. |
| V1008 | Media buffer ABI | eos media/eos-specs | G5, G9 | Formats, strides, plane lengths, clock, ownership/fences and resource bounds validated; revoke on restart. |
| V1009 | Camera and video pipeline | media adapter | G5, G9 | Selected V4L2/libcamera/GStreamer path, dropped/stale/invalid frame and permissions tested. |
| V1010 | Audio capture/playback and routing | media adapter | G5, G9 | Selected ALSA/PipeWire path, timestamp and consent, underrun and hotplug handled. |
| V1011 | Display/graphics and input | media/experience | G9 | Qualified DRM/KMS/Mesa or upstream UI, restart and permissions; no required control dependency. |
| V1012 | Time-aligned sensor fusion | eos control/eAI | G2, G5, G9 | Clock/frame/units/uncertainty, dropout/outlier and calibration tests; separate control estimator from planner. |
| V1013 | World-model and predictive-state semantics | eAI/eDB | G5, G9 | Observed vs inferred/simulated state distinct, horizon/uncertainty, compare to measured truth; proposal only. |
| V1014 | Tensor vs conversational interface | eAI/eLLM | G5 | Binary caller-owned typed tensors separate from text/tool API, shape/size/lifetime checks. |
| V1015 | Model bundle resource admission and real execution | eAI | G5 | Signed compatible bundle, load/run peak, real vectors/task eval, no silent mock fallback. |
| V1016 | Accelerator delegate capability ABI | eAI | G5, X2 | Versioned ops/dtypes/queues/memory/firmware/reset, explicit unsupported, qualified fallback. |
| V1017 | Heterogeneous contention and timing | eos/ePhysicalAI-PCB-Hardware-Designs/eAI | G2, G5 | Test shared DMA/cache/bus/thermal/accelerator under max defined load; hard bound separately justified. |
| V1018 | Cloud model provider routing and refusal/fallback | eAI/eFlow | G9 | Budget/credential/privacy, timeout/cancel and approved fallback; no core control dependency. |
| V1019 | Shared context quality and provenance | eDB/eFlow | G5, G9 | Stale/conflicting/revoked/calibration-invalid information is labeled or rejected, access scoped. |
| V1020 | Model and weight update continuity | eAI/eFirmware | G4, G5 | Coherent runtime/preprocess/policy/data/weights trial and authorized recovery, no autonomous active mutation. |
| V1021 | Independent protection and common-cause analysis | ePhysicalAI-PCB-Hardware-Designs/eos/domain lead | G0, G2 | Shared power/reset/clock/bus and controller authority risks analyzed and tested; safe response function-specific. |
| V1022 | Factory/repair/retirement traceability | ePhysicalAI-PCB-Hardware-Designs/eSec | G3, G7, G9 | Identity/BOM/fixture/calibration, authorized key/debug lifecycle and secure retirement. |
| V1023 | Secure supply-chain evidence | ebuild/.github | G0, G4, G7 | Pinned revisions, SBOM/AI-BOM/rights, actual tests, independent signer and consumer verify. |
| V1024 | Optional site/server/fleet boundary | eFleet | G9 | Partition/tenant/desired-reported reconciliation, no central direct actuator authority. |
| V1025 | Multi-accelerator/server research | eAI research | G9, X1 | Exact MoE/GPU/DPU/runtime model and tenant/memory budgets, not required on MCU. |
| V1026 | EPU hypothesis and measured comparison | epu/eAI research | X1, X2, X3, X4 | Full sensor-to-output latency/energy/quality against commodity, actual silicon distinct from FPGA, no zero latency claim. |
| V1027 | Competitive benchmark discipline | architecture/EoSim | G0, G6 | Same board/task/versions and measured conditions; candidates classified by role, no invented performance/market scores. |
| V1028 | Edge Kit and partner value hypothesis | program/product | G6 | One nonclinical pilot, documented acceptance, time to useful operation, recovery and continued use measured. |
| V1029 | Clinical and domain separation | domain lead/eos-health/eos-aero | G9, HC0-HC4 | Separate intended use, approvals, evidence and protected data; no inherited certification. |
| V1030 | Configuration-specific LTS and succession | support/release | G7, G8 | Named owners/funds/dates, dependency EOL coverage, independent rebuild, spare restore, key/model/backend and schema migration drills. |
| V1031 | Long-horizon research and commercialization | program/board | G8, G9, X1-X4 | 10-20+ continuity via migration; EPU, Living Limb, CompanionBot, Precision Agri-Hand, Silent Sentinel and Aether Drone concepts gated; no unsupported promises. |
| V1032 | Public claims and repository maturity truth | .github/public portals | G0, G7 | Generate scope and evidence from pinned tests; historical status and counts reconciled, no build-only hardware support. |
| V1033 | Standards applicability, licensing and data rights | security/release/domain | G0, G7 | Review exact licenses, PDK/model/data rights and applicable standards; informed/mapped/tested/certified distinct. |
| V1034 | Engineering agents and release authority | EoStudio/.github/ebuild | G0, G4 | Agent work logs and branch ownership, independent CI artifacts, no self-approval or production signing. |
| V1035 | Heterogeneous research capability taxonomy | eAI/ePhysicalAI-PCB-Hardware-Designs | X1, G9 | CPU/MCU/DSP/GPU/NPU/TPU/DPU/FPGA/EPU/QPU and emerging adapters differentiated; no generic interchangeability. |
| V1036 | LTS-qualified release migration and lifecycle drills | embeddedos-stack/support | G7, G8 | All seven S07 drills plus hardware/storage replacement tested per scope; archive/offline rights recorded. |
| V1037 | Operator experience and accessibility | gateway UI/eApps | G3, G6, G9 | Clear readiness/fault/approval/maintenance and restricted UI, recovery and accessibility tested with operator. |
| V1038 | Token reduction and network comparison | eAI/eNet/EoSim | G5 | Matched workload comparison HTTP/cloud, MQTT/cloud, MQTT/local, filtered MQTT/local; bytes/tokens/energy/latency/quality measured separately. |
| V1039 | ABI/API versioning and generated bindings | eos-specs/ebuild | G0, G3 | Golden vectors, old/new peers, unknown required fields reject, generated headers no divergence. |
| V1040 | Irreversible security state and rollback ordering | eBoot/eSec/eFirmware | G4 | Power-cut/trial failure retains authorized recovery, incompatible schema and forbidden epoch rejected. |
