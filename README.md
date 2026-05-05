<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="150" alt="GenAI Security Scanner Logo" />

<h1>GenAI Security Scanner</h1>

<p><strong>The Institutional-Grade Platform for Generative AI Red-Teaming, Prompt Injection Guardrails, and LLM Compliance Orchestration.</strong></p>

[![Standard: AI-Security-Excellence](https://img.shields.io/badge/Standard-AI--Security--Excellence-blue.svg?style=for-the-badge&labelColor=000000)]()
[![Status: Production--Ready](https://img.shields.io/badge/Status-Production--Ready-emerald.svg?style=for-the-badge&labelColor=000000)]()
[![Focus: Secure--LLM--Governance](https://img.shields.io/badge/Focus-Secure--LLM--Governance-indigo.svg?style=for-the-badge&labelColor=000000)]()

<br/>

> **"Industrializing AI security to detect injections and secure models."** 
> **GenAI Security Scanner** is an enterprise-grade platform designed to provide a secure, measurable, and highly automated foundation for global AI operations. It orchestrates the complex lifecycle of AI security—from multi-model scanning and prompt injection detection to distributed PII redaction and unified AI auditing.

</div>

---

## 🏛️ Executive Summary

Fragmented AI silos and manual red-teaming workflows are strategic operational liabilities; lack of centralized AI security orchestration is a primary barrier to organizational AI maturity. Organizations fail to maintain a secure AI foundation not because of a lack of scanners, but because of fragmented security standards, lack of automated prompt validation, and an inability to orchestrate AI security planes with operational precision.

This platform provides the **GenAI Security Intelligence Plane**. It implements a complete **Enterprise GenAI-Scanner-as-Code Framework**, enabling Security and AI teams to manage global AI safety as first-class citizens. By automating the identification of model vulnerabilities through real-time telemetry analysis and orchestrating the deployment of secure prompt-driven guardrails, we ensure that every organizational service—from core LLM gateways to distributed developer sandboxes—is governed by default, audited for history, and strictly aligned with institutional AI frameworks.

---

## 📐 Architecture Storytelling: Principal Reference Models

### 1. Principal Architecture: Global GenAI Security Scanning & Intelligence Plane
This diagram illustrates the end-to-end flow from multi-model scanning ingestion and prompt orchestration to security boundary enforcement, safety validation, and institutional AI auditing.

```mermaid
graph LR
    %% Subgraph Definitions
    subgraph AIScanIngress["AI Model & Prompt Ingress"]
        direction TB
        Global_LLM_Gateways["Azure OpenAI / AWS Bedrock / Vertex"]
        Internal_Sandboxes["Dev Enclaves / Jupyter Hubs"]
        Production_Endpoints["Customer Copilots / Agents"]
    end

    subgraph IntelligenceEngine["GenAI Security Intelligence Hub"]
        direction TB
        API["FastAPI Security Gateway"]
        ScanOrchestrator["Scan Lifecycle & Red-Team Hub"]
        SafetyGuard_Hub["Prompt Injection & PII Hub"]
        AIOps_Validator["AI Drift & Toxicity Hub"]
    end

    subgraph OperationsPlane["Distributed Security Fleet"]
        direction TB
        ScannerWorkers["Managed Scanning & Resource Provisioners"]
        SecurityGateways["Secure AI Access & API Gateways"]
        AuditProxies["Forensic AI Review Proxies"]
    end

    subgraph OperationsHub["Institutional AI Security Hub"]
        direction TB
        Scorecard["GenAI Maturity Scorecard"]
        Analytics["Prompt Safety & Vulnerability Stats"]
        Audit["Forensic GenAI Metadata Lake"]
    end

    subgraph DevOps["GenAI-Scanner-as-Code Framework"]
        direction TB
        TF["Terraform Security Modules"]
        DriftBot["AI Model & Config Drift Validator"]
        ChatOps["AI Security Operations Hub"]
    end

    %% Flow Arrows
    AIScanIngress -->|1. Submit Scan Request| API
    API -->|2. Orchestrate Scan| ScanOrchestrator
    ScanOrchestrator -->|3. Apply Safety Policy| SafetyGuard_Hub
    SafetyGuard_Hub -->|4. Assess AI Drift| AIOps_Validator
    
    AIOps_Validator -->|5. Execute Provision| OperationsPlane
    OperationsPlane -->|6. Notify Status| ChatOps
    API -->|7. Visualize Health| Scorecard
    
    Scorecard -->|8. Track Maturity| Analytics
    Scorecard -->|9. Record Provision| Audit
    
    TF -->|10. Provision Backbone| IntelligenceEngine
    DriftBot -->|11. Inject Security Risk| ScanOrchestrator
    Audit -->|12. Improve Operations| ScannerWorkers

    %% Styling
    classDef ingress fill:#f5f5f5,stroke:#616161,stroke-width:2px;
    classDef intel fill:#e8eaf6,stroke:#1a237e,stroke-width:2px;
    classDef operations fill:#e1f5fe,stroke:#01579b,stroke-width:2px;
    classDef ops fill:#ede7f6,stroke:#311b92,stroke-width:2px;
    classDef devops fill:#e8f5e9,stroke:#1b5e20,stroke-width:2px;

    class AIScanIngress ingress;
    class IntelligenceEngine intel;
    class OperationsPlane operations;
    class OperationsHub ops;
    class DevOps devops;
```

### 2. The GenAI Security Lifecycle Flow
The continuous path of a GenAI security scan from initial submit (prompt/model) and inspect (PII/prompt-inject) to active validate (policy), execute (LLM), and institutional forensic auditing.

```mermaid
graph LR
    Submit["Submit (Prompt/Model)"] --> Inspect["Inspect (PII/Inject)"]
    Inspect --> Validate["Validate (Policy)"]
    Validate --> Execute["Execute (LLM)"]
    Execute --> Audit["Audit & Log"]
```

### 3. Distributed GenAI Security Topology
Strategically orchestrating security scanners across global LLM gateways, internal developer sandboxes, and production inference endpoints, providing a unified institutional view of global AI security and scanning readiness.

```mermaid
graph LR
    Gateway["Edge: Global LLM Gateway"] -->|Sync| Hub["Unified Security Hub"]
    Sandbox["Hub: Internal Dev Sandbox"] -->|Sync| Hub
    Inference["Cloud: Prod Inference Hub"] -->|Sync| Hub
    Hub --- Logic["Global Security Engine"]
```

### 4. Prompt Injection & PII Redaction Flow
Executing complex logic for securing the bridge between user-provided prompts and sensitive organizational data/LLM backends, ensuring every organizational identity is verified and every AI access is according to institutional standards.

```mermaid
graph TD
    UserPrompt["User: Prompt Ingress Data"] --> Bridge["Rule: PII Redaction Hub"]
    Bridge --> InjectDetect["Rule: Injection Detection Map"]
    InjectDetect -->|Evaluate| Context["PATH: Global Security View"]
    Context --- Estimate["Safety Integrity Score"]
```

### 5. Multi-Model Security Isolation & Governance Flow
Automatically managing security isolation and cross-model risk for global AI platforms, ensuring institutional data residency and security boundaries by default.

```mermaid
graph LR
    Org["Global AI Platform"] -->|Apply| Guard["Model Isolation Hub"]
    Guard -->|Violate| Alert["Model Leakage Alert"]
    Guard -->|Pass| Verify["Status: Isolated Model"]
    Verify --- Audit["Isolation Compliance Log"]
```

### 6. Encryption & Model Protection Flow (Weights Standard)
Managing the lifecycle of a model request, automatically enforcing institutional encryption standards for model weights and inputs/outputs as required by security policy, ensuring zero-latency security confidence.

```mermaid
graph LR
    Weights["Model Weights Access Query"] -->|Check| Gatekeeper["Model Protection Bot"]
    Gatekeeper -->|Verify| AES["Encryption & Weight Check"]
    AES -->|Pass| Admit["Status: Secure Model"]
    Admit --- Audit["Security Compliance Log"]
```

### 7. Institutional GenAI Maturity Scorecard
Grading organizational performance based on key indicators: Prompt Safety Grade, Model Vulnerability Index, and Audit Readiness Index.

```mermaid
graph TD
    Post["AI Security: 98%"] --> Risk["Compliance Gap: 2%"]
    Post --- C1["Safety Grade (100%)"]
    Post --- C2["Audit Readiness (95%)"]
```

### 8. Identity & RBAC for GenAI Governance
Managing fine-grained access to security hubs, provisioning workers, and audit logs between AI Security Architects, Data Privacy Officers, and LLM Engineers.

```mermaid
graph TD
    Architect["AI Sec Architect"] --> Hub["Manage Scan rules"]
    Privacy["Privacy Officer"] --> Exec["Execute PII checks"]
    Engineer["LLM Engineer"] --> Audit["Verify AI Proofs"]
```

### 9. IaC Deployment: GenAI-Scanner-as-Code Framework
Using modular Terraform to deploy and manage the versioned distribution of the security tracking hubs, prompt protection workers, and forensic metadata lakes.

```mermaid
graph LR
    HCL["Infrastructure Code"] --> TF["Terraform Apply"]
    TF --> Engine["Security Control Plane"]
    Engine --> Clusters["HA Validation Fleet"]
```

### 10. AIOps AI Drift & Risk Validation Flow
Using advanced analytics to identify sudden surges in toxic outputs, prompt injection attempts, suspicious configuration drifts, or unusual AI pattern changes that could result in institutional risk.

```mermaid
graph LR
    Drift["AI Change Event"] --> Analyzer["Drift Detection Bot"]
    Analyzer -->|Anomaly| Alert["GenAI Integrity Alert"]
    Analyzer -->|Normal| Pass["Status Optimal"]
```

### 11. Metadata Lake for Forensic GenAI Audit
Storing long-term records of every prompt scanned (metadata), every policy change recorded, and every vulnerability event for institutional record-keeping, compliance auditing, and post-provisioning forensics.

```mermaid
graph LR
    Provision["Provision Interaction Event"] --> Stream["Forensic Stream"]
    Stream --> Lake["GenAI Metadata Lake"]
    Lake --> Trends["Security Efficiency Trends"]
```

---

## 🏛️ Core Governance Pillars

1.  **Unified Foundation Coordination**: Maximizing resilience by centralizing all AI measurement through a single institutional plane.
2.  **Automated Model Provisioning**: Eliminating "manual scan" scenarios through proactive orchestration and pattern verification.
3.  **Sequential Safety Intelligence**: Ensuring zero-interruption operations through dependency-aware prompt-driven data engineering.
4.  **Zero-Trust Model Protection**: Automatically enforcing identity-based access and rule evaluation across all AI tiers.
5.  **Autonomous Operations Logic**: Guaranteeing reliability through automated industry-specific AI monitoring runbooks.
6.  **Full AI Auditability**: Immutable recording of every prompt access and scan provision for institutional forensics.

---

## 🛠️ Technical Stack & Implementation

### Security Engine & APIs
*   **Framework**: Python 3.11+ / FastAPI.
*   **Scanner Engine**: Custom Python-based logic for multi-cloud AI provisioning and DORA-style security metrics.
*   **Integrations**: Native connectors for OWASP LLM Top 10, Azure OpenAI, AWS Bedrock, and Google Vertex AI.
*   **Persistence**: PostgreSQL (Security Ledger) and Redis (Live AI State).
*   **Auth Orchestrator**: Federated OIDC/SAML for least-privilege AI management access.

### Governance Dashboard (UI)
*   **Framework**: React 18 / Vite.
*   **Theme**: Dark, Teal, Indigo (Modern high-fidelity AI aesthetic).
*   **Visualization**: D3.js for AI topologies and Recharts for safety velocity analytics.

### Infrastructure & DevOps
*   **Runtime**: AWS EKS or Azure Kubernetes Service (AKS) for management plane.
*   **AI Hub**: Managed event sourcing for immutable AI security timeline reconstruction.
*   **IaC**: Modular Terraform for deploying the GenAI landing zone and validation fleet.

---

## 🏗️ IaC Mapping (Module Structure)

| Module | Purpose | Real Services |
| :--- | :--- | :--- |
| **`infrastructure/security_hub`** | Central management plane | EKS, PostgreSQL, Redis |
| **`infrastructure/scanners`** | Distributed scanner provisioners | K8s Workers, Cloud APIs |
| **`infrastructure/pii_pipes`** | PII Redaction Ingestion Hubs | Webhooks, Lambda |
| **`infrastructure/auditing`** | Forensic AI sinks | S3, Athena, Quicksight |

---

## 🚀 Deployment Guide

### Local Principal Environment
```bash
# Clone the landing zone platform
git clone https://github.com/devopstrio/genai-security-scanner.git
cd genai-security-scanner

# Configure environment
cp .env.example .env

# Launch the GenAI Security stack
make init

# Trigger a mock scan request and automated prompt injection validation simulation
make simulate-scan
```

Access the Management Portal at `http://localhost:3000`.

---

## 📜 License
Distributed under the MIT License. See `LICENSE` for more information.

---
<div align="center">
  <p>© 2026 Devopstrio. All rights reserved.</p>
</div>
