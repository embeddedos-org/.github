# Editable design diagrams

> **Status:** Annex to EoS v10.2.1. This edition ([architecture.md](../../architecture.md)) governs the annex for repository names, counts and superseded plans. For any interface an org ADR-2xx would change, the v10 baseline text remains in force until that ADR is [Accepted](../../../../decisions/README.md); once Accepted, the ADR governs. Repository names updated to current names on 2026-12-15 (see [crosswalk.md](../../crosswalk.md)).

Proposed conceptual flows, not deployable configurations. Use v10 master and explicit flow matrix for authorization. These are Mermaid source files; rendering depends on viewer.

## 01-system

```mermaid
flowchart TB
  S[Sensor and calibrated capture] --> C[Deterministic controller Z0]
  C --> D[Actuator driver and power stage]
  P[Independent protection where required] --> D
  S --> I[Optional bounded inference Z3]
  I -->|typed observation| E[Eventd and local state Z2]
  S -->|typed events| B[MQTT broker Z2]
  B --> E
  E --> U[Operator API Z2]
  E --> A[Scoped agent Z3]
  A -->|proposal only| W[Durable workflow Z2]
  U --> W
  W --> T[Trust policy Z1]
  T -->|scoped decision| W
  W --> V[Restricted deviced Z2]
  V -->|validated request| C
  C -->|correlated result| V
  V --> E
  F[Optional site fleet Z6] -->|desired configuration| E
  E -->|approved summaries| F
  F -->|signed artifacts| M[Maintenance Z4]
  M -->|authorized update| C
```

## 02-hardware

```mermaid
flowchart TB
  CPU[Application CPU SMP] --> AX[AXI or selected main fabric]
  NPU[NPU GPU DSP] --> AX
  AX --> RAM[DDR controller PHY memory]
  AX --> DMA[DMA IOMMU and SRAM ECC]
  AX --> SEC[Security IP]
  AX --> BR[Restricted mailbox bridge]
  BR --> MCU[Control MCU AMP local memory]
  MCU --> BUS[AHB APB peripherals]
  BUS --> SEN[Sensor IO]
  BUS --> PWM[Output driver interface]
  PWM --> OUT[Power stage and actuator]
  PRO[Independent protection] --> OUT
```

## 03-storage

```mermaid
flowchart LR
  R[Raw NAND] --> ECC[Controller ECC OOB bad blocks]
  ECC --> MTD[Raw flash interface]
  MTD --> UBI[Qualified volume or FTL filesystem]
  N[NOR] --> NOR[Flash driver and geometry]
  NOR --> PART[Raw partition or flash filesystem]
  M[Managed eMMC UFS SSD] --> FTL[Internal controller ECC FTL]
  FTL --> BLK[Host block driver]
  BLK --> FS[Partition and block filesystem]
  UBI --> S[Bounded state and storage contract]
  PART --> S
  FS --> S
  S --> U[Verified staged update and recovery]
```

## 04-daemon-readiness

```mermaid
flowchart TB
  B[Verified host boot] --> S[Storage recovery and supervisor]
  S --> T[eos-trustd]
  S --> A[eos-auditd]
  T --> N[Network and local Mosquitto]
  N --> D[eos-deviced]
  S --> E[eos-eventd and state]
  N --> E
  T --> D
  D --> U[eos-apid]
  E --> U
  T --> M[eos-updated maintenance only]
  S --> M
  E -.-> I[Optional eos-aid and worker]
  E -.-> W[Optional eos-workflowd]
  T -.-> W
  W -.-> C[Optional MCP adapter]
  C -.-> AG[Optional agent worker]
```

## 05-update

```mermaid
stateDiagram-v2
  [*] --> Discovered
  Discovered --> Staged
  Staged --> Authenticated
  Authenticated --> Compatible
  Compatible --> Tested
  Tested --> AuthorizedMaintenance
  AuthorizedMaintenance --> Trial
  Trial --> Confirmed: required health passes
  Confirmed --> Committed
  Staged --> Rejected: invalid or unavailable
  Authenticated --> Rejected: incompatible
  Trial --> Recovery: failed health or power interruption
  Recovery --> AuthorizedPrevious: verify eligible fallback
  Recovery --> ForwardRecovery: schema or security barrier
  AuthorizedPrevious --> [*]
  ForwardRecovery --> [*]
  Committed --> [*]
  Rejected --> [*]
```

## 06-control-authority

```mermaid
stateDiagram-v2
  [*] --> BOOT
  BOOT --> SELF_TEST
  SELF_TEST --> READY: required checks pass
  SELF_TEST --> PROTECTIVE: failed check
  READY --> AUTHORIZED_SESSION: valid authority and mode
  AUTHORIZED_SESSION --> ACTIVE: validated operation
  ACTIVE --> READY: complete and reconcile
  ACTIVE --> PROTECTIVE: fault or expired lease
  AUTHORIZED_SESSION --> PROTECTIVE: loss of authority
  READY --> MAINTENANCE: authorized safe transition
  MAINTENANCE --> BOOT: activate or recover
  PROTECTIVE --> SELF_TEST: approved recovery

```

## 07-engineering

```mermaid
flowchart LR
  Q[Requirements and hazards] --> A[Architecture and ADR]
  A --> S[Source RTL firmware software]
  S --> V[Review and CI tests]
  V --> H[Physical board HIL and workload evidence]
  H --> L[Approved release and support ledger]
  L --> K[Independent signer]
  K --> P[Publish and verify]
  P --> M[Operate monitor patch migrate]
  M --> Q
  A --> X[Parallel EPU hypothesis]
  X --> F[FPGA verification and benchmark]
  F --> G{Benefit funding signoff}
  G -->|Go| T[ASIC fabrication and characterization]
  T --> H
  G -->|No go| M
```

## 08-gates

```mermaid
flowchart LR
  G0[Truth G0] --> G1[Platform G1]
  G1 --> G2[Device G2]
  G2 --> G3[Secure link G3]
  G3 --> G4[Lifecycle G4]
  G4 --> G6[Pilot G6]
  G4 --> G5[AI G5 if required]
  G5 --> G6
  G6 --> G7[Maintainability G7]
  G7 --> G8[Funded LTS G8]
  G8 --> G9[Qualified expansion G9]
  G0 --> X1[EPU study X1]
  X1 --> X2[FPGA X2]
  X2 --> X3[Conditional ASIC X3]
  X3 --> X4[Actual silicon X4]
  X4 -.-> G9
```
