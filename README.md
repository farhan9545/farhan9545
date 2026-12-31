<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img alt="Farhan Azhar — Principal AI Architect, Embodied Robotics & Multi-Agent Systems" src="./assets/hero-light.svg" width="100%" />
  </picture>
</div>

<p align="center">
  <a href="https://www.linkedin.com/in/farhanazhar/">
    <img src="https://img.shields.io/badge/LinkedIn-Farhan%20Azhar-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="mailto:farhanazhar507@gmail.com">
    <img src="https://img.shields.io/badge/Email-farhanazhar507%40gmail.com-1F2328?style=for-the-badge&logo=gmail&logoColor=EA4335" alt="Email" />
  </a>
  <a href="https://doi.org/10.2196/55761">
    <img src="https://img.shields.io/badge/JMIR%20Publication-DOI%2010.2196%2F55761-0B7285?style=for-the-badge&logo=googlescholar&logoColor=white" alt="JMIR Publication" />
  </a>
  <a href="https://github.com/pulls?q=is%3Apr+author%3Afarhan9545">
    <img src="https://img.shields.io/badge/Open--Source%20AI%20PRs-17%20Tracked-238636?style=for-the-badge&logo=github&logoColor=white" alt="Open Source AI PRs" />
  </a>
</p>

<p align="center">
  <strong>Principal AI Architect &amp; Embodied Robotics Lead</strong> with <strong>8+ years</strong> shipping production multi-agent systems, air-gapped Fortune 500 GenAI platforms, NVIDIA Jetson care-robotics brains, and sovereign multi-tenant B2B compliance infrastructure.
</p>

---

### Enterprise, Fortune 500, Research Grants &amp; Academic Footprint

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footprint-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/footprint-light.svg" />
    <img alt="Enterprise, Fortune 500, Research Grants and Academic Partners: Edwards Lifesciences, Xavor Corporation, Ventive LLC, LogTwo LLC, UC Irvine, Case Western Reserve University, University of Notre Dame, TU Delft, University of Jyvaskyla, FAST-NUCES, NVIDIA, JMIR, Springer" src="./assets/footprint-light.svg" width="100%" />
  </picture>
</div>

<p align="center">
  <img src="https://img.shields.io/badge/Fortune%20500-Edwards%20Lifesciences-C8102E?style=flat-square&logoColor=white" alt="Edwards Lifesciences Fortune 500" />
  <img src="https://img.shields.io/badge/NVIDIA-Jetson%20%26%20DGX%20Spark-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="NVIDIA Jetson and DGX Spark" />
  <img src="https://img.shields.io/badge/UC%20Irvine-Noyce%20Grant-0064A4?style=flat-square" alt="UC Irvine Noyce Grant" />
  <img src="https://img.shields.io/badge/Case%20Western%20Reserve-AITC%20Grant-0A304E?style=flat-square" alt="Case Western Reserve AITC" />
  <img src="https://img.shields.io/badge/University%20of%20Notre%20Dame-Research%20Partner-0C2340?style=flat-square" alt="University of Notre Dame" />
  <img src="https://img.shields.io/badge/TU%20Delft-Critical%20Alarms%20Lab-00A6D6?style=flat-square" alt="TU Delft" />
  <img src="https://img.shields.io/badge/University%20of%20Jyv%C3%A4skyl%C3%A4-5G%20ML%20Research-002957?style=flat-square" alt="University of Jyvaskyla" />
  <img src="https://img.shields.io/badge/FAST--NUCES-Magna%20Cum%20Laude%20%C2%B7%20Gold%20Medalist-1E3A8A?style=flat-square" alt="FAST-NUCES" />
</p>

---

### Live Engineering Telemetry &amp; Currently Building

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/tracker-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/tracker-light.svg" />
    <img alt="Live Engineering Telemetry and Active Builds" src="./assets/tracker-light.svg" width="100%" />
  </picture>
</div>

---

### Production System Architectures

#### 1. NaviGait &amp; Navi Mini — Embodied Care-Robotics Edge Architecture

Directed the end-to-end R&amp;D and agentic control plane for the **NaviGait** video-based gait analysis platform and **Navi Mini** elderly-care companion robot—running Vision Transformers, conversational ASR/TTS, and a deterministic safety envelope directly on **NVIDIA Jetson** &amp; **DGX Spark** hardware.

```mermaid
flowchart LR
    subgraph SENSORS["Edge Perception & Multimodal I/O"]
        CAM["RGB-D / Video Stream\n(Vision Transformers · Gait Pose)"]
        MIC["Far-Field Audio & ASR\n(Emotion & Intent Detection)"]
        ENV["Telemetry & Fall Sensors\n(Local Event Bus)"]
    end

    subgraph BRAIN["Navi Intelligence Platform (v1.1 - v1.3)"]
        AGENT["Pydantic AI Agentic Brain\n(Structured Tool Routing)"]
        MEM["Atomic SQLite StateStore\n(platform.db · WAL Mode)"]
        ADAPT["Always-On Self-Adaptation\n(Context & Care Routines)"]
    end

    subgraph SAFETY["4 Deterministic Safety Boundaries"]
        B1["1. Hardware Preemption\n& Kinematics Clamp"]
        B2["2. Zero-Cloud PHI Guard\n(Air-Gapped Edge Mode)"]
        B3["3. Clinical Escalation Gate\n(Fall / Agitation Alerts)"]
        B4["4. Watchdog & Soak Guard\n(37.72 MB RSS · 200-Cycle)"]
    end

    subgraph EDGE["NVIDIA Jetson / DGX Spark Runtime"]
        TRT["TensorRT / ONNX Runtime\n(Quantized Edge Inference)"]
        ACT["Actuators & Caregiver UI\n(Low-Latency Voice + Motion)"]
    end

    CAM --> TRT
    MIC --> AGENT
    ENV --> AGENT
    TRT --> AGENT
    AGENT <--> MEM
    AGENT <--> ADAPT
    AGENT --> B1
    B1 --> B2 --> B3 --> B4 --> ACT
```

#### 2. Sovereign Multi-Tenant B2B Systems of Action

Blueprint powering **15+ production-hardened U.S. &amp; EU regulatory compliance platforms** (packaging EPR, EU PPWR/CBAM/DORA/Machinery Reg, U.S. CBP customs defense, CMS/DMEPOS healthcare, port drayage, and municipal licensing) built for strict auditability and zero cross-tenant leakage.

```mermaid
flowchart LR
    subgraph INTAKE["Omnichannel Zero-IT Intake"]
        PDF["Binary PDF / X12 / CSV\n(Pure-Node FlateDecode)"]
        MAIL["HMAC Inbound Webhooks\n(SSRF-Hardened Fetch)"]
        API["OpenAPI 3.1 + Next.js 15\n(Fastify 5 · TypeScript)"]
    end

    subgraph CORE["Deterministic Engine & HIL Control"]
        MATH["Zero-Float BigInt Math\n(Tariffs, Fees & Ledgers)"]
        HIL["Configurable HIL Gates\n(Atomic Promote · 409 Guard)"]
        SOD["DB Four-Eyes SoD\n(Maker / Checker Constraints)"]
    end

    subgraph DATA["PostgreSQL 16 Sovereign Core"]
        RLS["FORCE ROW LEVEL SECURITY\n(25-35 Isolated Tables/App)"]
        WORM["SHA-256 WORM Evidence\n(Immutable Audit Chain)"]
    end

    subgraph OUT["Governed External Action"]
        MCP["JSON-RPC 2.0 MCP Server\n(Scoped Agent Tools)"]
        ZIP["Audit Binder PKZIP\n(Regulator-Ready Exports)"]
        WH["Signed Domain Webhooks\n(Retry + Dead-Letter Queue)"]
    end

    PDF --> MATH
    MAIL --> MATH
    API --> MATH
    MATH --> HIL --> SOD
    SOD --> RLS
    SOD --> WORM
    RLS --> MCP
    WORM --> ZIP
    RLS --> WH
```

---

### Flagship Engineering Programs &amp; Architectural Case Studies

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🤖 NaviGait &amp; Navi Mini Care Robotics</h4>
      <p><sub><strong>Principal ML Engineer &amp; AI Lead</strong> · Xavor Corporation · NVIDIA Jetson / DGX Spark</sub></p>
      <ul>
        <li>Engineered the world's first video-based gait analysis &amp; elderly-care companion robot combining <strong>Vision Transformers</strong>, multimodal CV, ASR, and empathetic conversational AI.</li>
        <li>Architected <strong>Navi Intelligence Platform v1.1–v1.3</strong> with a <code>Pydantic AI</code> brain, atomic SQLite <code>platform.db</code>, and 4 deterministic safety boundaries—verified at <strong>132/132 pytest</strong> and a <strong>200-cycle soak test at 37.72 MB RSS</strong>.</li>
        <li>Backed by peer-reviewed U.S. grants from <strong>UC Irvine (Noyce)</strong>, <strong>Case Western Reserve (AITC)</strong>, and <strong>University of Notre Dame</strong>.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>🏥 Fortune 500 Air-Gapped Private GenAI</h4>
      <p><sub><strong>On-Site AI Lead</strong> · Edwards Lifesciences (Fortune 500) via Xavor</sub></p>
      <ul>
        <li>Architected a secure, <strong>air-gapped Private GenAI enclave</strong> for regulated MedTech operations with strict zero-data-leakage guarantees across proprietary enterprise knowledge.</li>
        <li>Deployed <strong>Vanna 2.0 Text-to-SQL agents</strong> enabling natural-language analytics and self-serve enterprise data democratization over governed relational warehouses.</li>
        <li>Designed role-scoped retrieval, deterministic SQL guardrails, and full query audit trails for internal stakeholders.</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🏛️ Sovereign Multi-Tenant B2B Compliance Suite</h4>
      <p><sub><strong>Founder &amp; Principal Architect</strong> · 15+ Production-Hardened Vertical Platforms</sub></p>
      <ul>
        <li>Built regulated Systems of Action across <strong>EU CBAM, PPWR, Machinery Reg, U.S. CBP Customs Defense, CMS/DMEPOS, and Packaging EPR</strong>.</li>
        <li>Enforced <strong>PostgreSQL 16 <code>FORCE RLS</code></strong> (25–35 tables per app), DB-level Four-Eyes Segregation of Duties, <strong>SHA-256 WORM evidence ledgers</strong>, and zero-float <code>BigInt</code> calculation engines.</li>
        <li>Exposed governed <strong>JSON-RPC 2.0 MCP servers</strong>, SSRF-hardened HMAC webhooks, and pure-Node PKZIP regulator audit binders.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>🕸️ Autonomous Tax GraphRAG &amp; Cloud Lakehouse</h4>
      <p><sub><strong>Lead AI Architect</strong> · Ventive LLC (Strike Tax) · GCP &amp; Neo4j</sub></p>
      <ul>
        <li>Designed an autonomous multi-agent tax compliance engine orchestrated with <strong>LangGraph</strong> for complex multi-step regulatory filings.</li>
        <li>Led the cloud data migration to an open <strong>PyIceberg &amp; Google Cloud Lakehouse</strong> architecture for high-throughput analytical workloads.</li>
        <li>Implemented <strong>Neo4j GraphRAG</strong> to traverse multi-hop financial entity relationships and surface audit-defensible citations.</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>📈 Algorithmic FinTech &amp; Quant Alpha Desk</h4>
      <p><sub><strong>Principal AI Solutions Architect</strong> · LogTwo LLC &amp; Independent Quant R&amp;D</sub></p>
      <ul>
        <li>Architected <strong>Portfolio Compass</strong>—a convex-optimization tax-loss harvesting engine consistently outperforming benchmark S&amp;P 500 ETFs on an after-tax basis.</li>
        <li>Built a high-frequency BTC trading engine using <strong>Temporal Fusion Transformers (TFT)</strong> achieving <strong>&gt;85% 1-hour directional accuracy</strong>, plus a 5-pillar multi-factor crypto desk with an LLM macro gate and automated drawdown circuit breakers.</li>
        <li>Engineered PropTech &amp; TaxTech reconciliation agents (<strong>TrueResolve AI / Scribcor</strong>, <strong>Prosper CFO</strong>) and Web3/Ethereum NLP pipelines (<strong>Skim AI</strong>).</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>⚡ OptiML Compression &amp; Edge MLOps</h4>
      <p><sub><strong>Principal ML Systems Engineer</strong> · TensorRT · ONNX · Quantization</sub></p>
      <ul>
        <li>Created the <strong>OptiML LLM Compression Framework</strong> for pruning, distillation, and post-training quantization of foundation models targeting cost-sensitive and edge deployments.</li>
        <li>Optimized Vision Transformers and multimodal speech/vision models via <strong>NVIDIA TensorRT</strong> and <strong>ONNX Runtime</strong> for real-time on-device inference.</li>
        <li>Standardized deterministic replay evaluation harnesses, CI/CD model gates, and containerized Coolify/Kubernetes production rollouts.</li>
      </ul>
    </td>
  </tr>
</table>

---

### Open-Source AI Ecosystem Contributions

Active contributor across core AI-agent runtimes, vector databases, multimodal voice frameworks, and developer CLI tooling:

<p align="center">
  <a href="https://github.com/google-gemini/gemini-cli/pull/31176">
    <img src="https://img.shields.io/badge/Google%20Gemini%20CLI-%2331176-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini CLI PR" />
  </a>
  <a href="https://github.com/google/langextract/pulls?q=is%3Apr+author%3Afarhan9545">
    <img src="https://img.shields.io/badge/Google%20LangExtract-2%20PRs-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google LangExtract PRs" />
  </a>
  <a href="https://github.com/qdrant/qdrant-client/pulls?q=is%3Apr+author%3Afarhan9545">
    <img src="https://img.shields.io/badge/Qdrant%20Client-5%20PRs-DC244C?style=for-the-badge&logo=qdrant&logoColor=white" alt="Qdrant Client PRs" />
  </a>
  <a href="https://github.com/livekit/agents/pull/9627">
    <img src="https://img.shields.io/badge/LiveKit%20Agents-%239627-111827?style=for-the-badge&logo=livekit&logoColor=white" alt="LiveKit Agents PR" />
  </a>
  <a href="https://github.com/browser-use/browser-use/pull/6883">
    <img src="https://img.shields.io/badge/Browser%20Use-%236883-0F172A?style=for-the-badge&logo=github&logoColor=white" alt="Browser Use PR" />
  </a>
  <a href="https://github.com/salesforce/zana/pulls?q=is%3Apr+author%3Afarhan9545">
    <img src="https://img.shields.io/badge/Salesforce%20Zana-2%20PRs-00A1E0?style=for-the-badge" alt="Salesforce Zana PRs" />
  </a>
  <a href="https://github.com/HKUDS/AI-Trader/pull/336">
    <img src="https://img.shields.io/badge/HKUDS%20AI--Trader-MERGED%20%23336-238636?style=for-the-badge&logo=github&logoColor=white" alt="HKUDS AI-Trader Merged PR" />
  </a>
</p>

<details>
  <summary><strong>View Full Open-Source Pull Request Ledger (1 Merged · 16 Active Open PRs)</strong></summary>
  <br />

| Repository | PR(s) | Status | Ecosystem Domain |
| :--- | :--- | :--- | :--- |
| **HKUDS/AI-Trader** | [`#336`](https://github.com/HKUDS/AI-Trader/pull/336) | **Merged** | Autonomous Quant &amp; AI Trading Agents |
| **gptme/gptme** | [`#8052`](https://github.com/gptme/gptme/pull/8052) | **Approved** | Local CLI AI Agent Runtime |
| **Q00/ouroboros** | [`#3303`](https://github.com/Q00/ouroboros/pull/3303) | **Approved** | Self-Iterating Agentic Framework |
| **EverMind-AI/EverOS** | [`#951`](https://github.com/EverMind-AI/EverOS/pull/951) | **Ready to Merge** | Agentic OS &amp; Memory Architecture |
| **qdrant/qdrant-client** | [`#1864`](https://github.com/qdrant/qdrant-client/pull/1864), [`#1905`](https://github.com/qdrant/qdrant-client/pull/1905), [`#1906`](https://github.com/qdrant/qdrant-client/pull/1906), [`#1907`](https://github.com/qdrant/qdrant-client/pull/1907), [`#1940`](https://github.com/qdrant/qdrant-client/pull/1940) | **Open (5 PRs)** | Vector Search &amp; Retrieval SDK |
| **google-gemini/gemini-cli** | [`#31176`](https://github.com/google-gemini/gemini-cli/pull/31176) | **Open** | Multimodal Agentic Developer CLI |
| **google/langextract** | [`#719`](https://github.com/google/langextract/pull/719), [`#745`](https://github.com/google/langextract/pull/745) | **Open (2 PRs)** | Structured LLM Information Extraction |
| **livekit/agents** | [`#9627`](https://github.com/livekit/agents/pull/9627) | **Open** | Real-Time Voice &amp; Multimodal Agents |
| **browser-use/browser-use** | [`#6883`](https://github.com/browser-use/browser-use/pull/6883) | **Open** | Autonomous Browser Automation Agents |
| **salesforce/zana** | [`#1331`](https://github.com/salesforce/zana/pull/1331), [`#1333`](https://github.com/salesforce/zana/pull/1333) | **Open (2 PRs)** | Enterprise AI &amp; Tooling |
| **thetahealth/mirobody** | [`#524`](https://github.com/thetahealth/mirobody/pull/524) | **Open** | Health AI &amp; Clinical Data Systems |

</details>

---

### Peer-Reviewed Research, Grants &amp; Academic Honors

<table>
  <tr>
    <td width="55%" valign="top">
      <h4>📚 Selected Publications</h4>
      <ul>
        <li>
          <strong>JMIR Research Protocols (2024)</strong> — Nyamathi A., Dutt N., Lee JA., ..., <strong>Azhar F.</strong>, et al.
          <em>"Establishing the Foundations of Emotional Intelligence in Care Companion Robots to Mitigate Agitation Among High-Risk Patients With Dementia."</em>
          <a href="https://doi.org/10.2196/55761">DOI: 10.2196/55761</a>
        </li>
        <li>
          <strong>Springer (2019)</strong> — Asghar, M. Z., <strong>Azhar, F.</strong>, et al.
          <em>"Cell State Prediction Through Distributed Estimation of Transmit Power."</em> (5G Cell Outage Detection ML with University of Jyväskylä, Finland)
        </li>
      </ul>
    </td>
    <td width="45%" valign="top">
      <h4>🎓 Research Labs &amp; Honors</h4>
      <ul>
        <li><strong>U.S. Research Grants:</strong> UC Irvine (Noyce Grant), Case Western Reserve University (AITC), University of Notre Dame.</li>
        <li><strong>Critical Alarms Lab, TU Delft (Netherlands):</strong> Research Intern — ICU acoustic classification for silent hospital alarms.</li>
        <li><strong>FAST-NUCES Lahore (B.S. CS, 2019):</strong> <strong>Magna Cum Laude</strong>, 1st Position Gold Medalist, 3rd Position Bronze Medalist, 8× Dean's Honor List.</li>
      </ul>
    </td>
  </tr>
</table>

---

### Core Engineering &amp; AI Systems Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,ts,cpp,pytorch,tensorflow,opencv,fastapi,nextjs,postgres,sqlite&perline=10" alt="Languages, ML Frameworks and Databases" />
</p>
<p align="center">
  <img src="https://skillicons.dev/icons?i=docker,kubernetes,aws,gcp,azure,githubactions,linux,git&perline=8" alt="Cloud, Containers and DevOps" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/LangGraph-0F172A?style=flat-square&logo=langgraph&logoColor=7FC8FF" alt="LangGraph" />
  <img src="https://img.shields.io/badge/LangChain-0F172A?style=flat-square&logo=langchain&logoColor=7FC8FF" alt="LangChain" />
  <img src="https://img.shields.io/badge/Pydantic%20AI-0F172A?style=flat-square&logo=pydantic&logoColor=E92063" alt="Pydantic AI" />
  <img src="https://img.shields.io/badge/MCP%20Servers-0F172A?style=flat-square&logo=modelcontextprotocol&logoColor=white" alt="Model Context Protocol" />
  <img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=000000" alt="Hugging Face" />
  <img src="https://img.shields.io/badge/Neo4j%20GraphRAG-0F172A?style=flat-square&logo=neo4j&logoColor=4581C3" alt="Neo4j GraphRAG" />
  <img src="https://img.shields.io/badge/Qdrant-0F172A?style=flat-square&logo=qdrant&logoColor=DC244C" alt="Qdrant" />
  <img src="https://img.shields.io/badge/LiveKit%20Voice-0F172A?style=flat-square&logo=livekit&logoColor=white" alt="LiveKit" />
</p>
<p align="center">
  <img src="https://img.shields.io/badge/NVIDIA%20Jetson%20%2F%20DGX-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="NVIDIA Jetson and DGX" />
  <img src="https://img.shields.io/badge/TensorRT-1A1F24?style=flat-square&logo=nvidia&logoColor=76B900" alt="TensorRT" />
  <img src="https://img.shields.io/badge/ONNX%20Runtime-005CED?style=flat-square&logo=onnx&logoColor=white" alt="ONNX Runtime" />
  <img src="https://img.shields.io/badge/Apache%20Iceberg-1A1F24?style=flat-square&logo=apache&logoColor=white" alt="Apache Iceberg" />
  <img src="https://img.shields.io/badge/dbt-FF694B?style=flat-square" alt="dbt" />
  <img src="https://img.shields.io/badge/Airbyte-615EFF?style=flat-square&logo=airbyte&logoColor=white" alt="Airbyte" />
  <img src="https://img.shields.io/badge/Fastify%205-000000?style=flat-square&logo=fastify&logoColor=white" alt="Fastify" />
  <img src="https://img.shields.io/badge/Coolify-6B16ED?style=flat-square&logo=coolify&logoColor=white" alt="Coolify" />
</p>
