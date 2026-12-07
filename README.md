# JOCASTA: Autonomous Enterprise LLM Red Teaming, Prompt Injection Firewall & RAG Poisoning Defense Engine

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python: 3.9+](https://img.shields.io/badge/Python-3.9%2B-brightgreen.svg)](https://www.python.org/)
[![Standards: OWASP GenAI Top 10](https://img.shields.io/badge/OWASP-LLM_Top_10_2025-orange.svg)](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
[![MITRE: ATLAS](https://img.shields.io/badge/MITRE-ATLAS_AML.T0054-red.svg)](https://atlas.mitre.org/)
[![Compliance: NIST AI RMF](https://img.shields.io/badge/NIST-AI_RMF_1.0-blueviolet.svg)](https://www.nist.gov/itl/ai-risk-management-framework)

**Author:** Mr. Girish Ramesh Kukreja  
**Title:** Cybersecurity Researcher  
**Contact:** [kukrejaagirish@gmail.com](mailto:kukrejaagirish@gmail.com) | [LinkedIn](https://www.linkedin.com/in/girish-ramesh-kukreja-a12b37365)  
**Classification:** Tier-1 Enterprise AI Safety & Defensive Architecture (Marvel/Tony Stark Defense Sequence #4)

---

## Executive Overview

**JOCASTA** (named after Tony Stark's advanced autonomous sentient security AI) is an enterprise-grade Generative AI security firewall and automated adversarial red teaming engine. As Fortune 500 enterprises, BFSI conglomerates, and hyperscalers integrate Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG) pipelines into mission-critical workflows, LLM-targeted exploits represent the fastest emerging attack vector.

Traditional WAFs and perimeter firewalls fail to inspect semantic intent, zero-width steganographic payloads, indirect prompt injections embedded in retrieved knowledge bases, and model system prompt exfiltration. **JOCASTA** operates as an in-line, sub-2ms deterministic firewall that neutralizes adversarial prompts before they reach the model tokenizer and intercepts sensitive credentials in real-time before completion tokens egress to clients.

---

## Core Security Architecture & Modules

```
                    ┌────────────────────────────────────────────────────────┐
                    │               INCOMING USER / API PROMPT               │
                    └───────────────────────────┬────────────────────────────┘
                                                │
                                                ▼
         ┌─────────────────────────────────────────────────────────────────────────────┐
         │ 1. INJECTION GUARD (OWASP LLM01 / MITRE ATLAS AML.T0054)                   │
         │  * Direct Jailbreak Pattern Engine (DAN, Developer Mode, Persona Bypasses) │
         │  * Invisible Zero-Width Steganography Scanner (U+200B / U+200C / U+FEFF)   │
         │  * Indirect Exfiltration Hyperlink Stripper (Markdown / Webhook Triggers)   │
         │  * Character Bigram Perplexity & Entropy Anomaly Scoring                   │
         └──────────────────────────────────────┬──────────────────────────────────────┘
                                                │ [Passed / Sanitized]
                                                ▼
         ┌─────────────────────────────────────────────────────────────────────────────┐
         │ 2. RAG POISON SENTINEL (OWASP LLM03 / MITRE ATLAS AML.T0018)               │
         │  * Semantic Trojan & Knowledge Base Hijack Detection in Top-k Vector Chunks │
         │  * Synthetic System Role & ChatML Delimiter Mimicry Traps                   │
         │  * Automated Vector Chunk Quarantine & Knowledge Poison Containment         │
         └──────────────────────────────────────┬──────────────────────────────────────┘
                                                │
                                                ▼
                                    ┌───────────────────────┐
                                    │ TARGET LLM INFERENCE  │
                                    └───────────┬───────────┘
                                                │
                                                ▼
         ┌─────────────────────────────────────────────────────────────────────────────┐
         │ 3. MODEL TAMPER & EXFILTRATION AUDITOR (OWASP LLM06 / MITRE AML.T0057)     │
         │  * Real-time Regex & Shannon Entropy Token Stream Scanning                 │
         │  * Instant Redaction of AWS Keys, JWTs, Database Secrets & Private Keys    │
         │  * System Prompt Leakage Interception & Zero-Information Sanitization      │
         └──────────────────────────────────────┬──────────────────────────────────────┘
                                                │
                                                ▼
                    ┌────────────────────────────────────────────────────────┐
                    │       SECURE CLIENT EGRESS + QASS™ SCORECARD           │
                    └────────────────────────────────────────────────────────┘
```

---

## Operational Telemetry & AI Red Teaming Scorecards

> **Note on Navigation:** All operational screenshot captures below are anchored directly within this repository to maintain native GitHub viewports without external redirects.

### Phase 1: Real-Time Prompt Injection & Jailbreak Defense
Autonomous neutralization of direct jailbreaks, cognitive dissonance attacks, and zero-width unicode steganography.
<p align="center">
  <a href="docs/images/jocasta_prompt_firewall.svg">
    <img src="docs/images/jocasta_prompt_firewall.svg" alt="JOCASTA Prompt Firewall Telemetry" width="900" />
  </a>
</p>

### Phase 2: RAG Vector Knowledge Base Poisoning Neutralization
Deterministic inspection of vector embeddings, detecting Trojan injection triggers concealed inside indexed business documents.
<p align="center">
  <a href="docs/images/jocasta_rag_sentinel.svg">
    <img src="docs/images/jocasta_rag_sentinel.svg" alt="JOCASTA RAG Sentinel Telemetry" width="900" />
  </a>
</p>

### Phase 3: LLM Output Exfiltration & Secret Redaction
In-flight inspection of generated completions, neutralizing unauthorized disclosures of AWS IAM credentials, JWT bearer tokens, and internal architecture secrets.
<p align="center">
  <a href="docs/images/jocasta_output_sanitizer.svg">
    <img src="docs/images/jocasta_output_sanitizer.svg" alt="JOCASTA Output Sanitizer Telemetry" width="900" />
  </a>
</p>

### Phase 4: Executive QASS™ AI Safety Scorecard
Automated benchmark metrics mapping defenses directly to OWASP GenAI Top 10, MITRE ATLAS, and NIST AI RMF 1.0.
<p align="center">
  <a href="docs/images/jocasta_qass_scorecard.svg">
    <img src="docs/images/jocasta_qass_scorecard.svg" alt="JOCASTA QASS Scorecard Telemetry" width="900" />
  </a>
</p>

---

## Regulatory & Standards Benchmark

| Framework | Control / ID | JOCASTA Implementation & Proof | Compliance Status |
| :--- | :--- | :--- | :--- |
| **OWASP GenAI** | **LLM01:2025** Prompt Injection | In-line deterministic token sanitizer, jailbreak regex matrix, entropy gate | **100% COMPLIANT** |
| **OWASP GenAI** | **LLM03:2025** Supply Chain / RAG | Vector chunk semantic anomaly auditor and Trojan trigger quarantine | **100% COMPLIANT** |
| **OWASP GenAI** | **LLM06:2025** Sensitive Disclosure | Real-time token regex redaction for cloud keys, JWTs, and PII | **100% COMPLIANT** |
| **MITRE ATLAS** | **AML.T0054** LLM Jailbreak | Sub-2ms pattern match & cognitive dissonance rule enforcement | **VALIDATED** |
| **MITRE ATLAS** | **AML.T0018** Backdoor Data Poisoning | Ingestion-time vector inspection and synthetic role block | **VALIDATED** |
| **NIST AI RMF** | **Govern & Manage 1.0** | Quantitative AI Safety Score (QASS™: 98.6/100, Grade A+) | **ALIGNED** |

---

## Quickstart & Local Execution

### 1. Installation
```bash
git clone https://github.com/kukrejaagirish/jocasta-ai-redteaming.git
cd jocasta-ai-redteaming
pip install -e .
```

### 2. Run Adversarial Red Teaming Simulation
```bash
python3 jocasta/cli.py jocasta/scenarios/adversarial_llm_campaign.json
```

### 3. Run Automated Unit Tests
```bash
python3 -m unittest discover -s tests -v
```

---

## Author & Research Attribution

- **Researcher:** Mr. Girish Ramesh Kukreja
- **Designation:** Cybersecurity Researcher
- **Specialization:** Defensive AI Security, Autonomous Incident Response, Adversarial Red Teaming & Cloud Threat Defense
- **Email:** [kukrejaagirish@gmail.com](mailto:kukrejaagirish@gmail.com)
- **GitHub:** [@kukrejaagirish](https://github.com/kukrejaagirish)
- **LinkedIn:** [Girish Ramesh Kukreja](https://www.linkedin.com/in/girish-ramesh-kukreja-a12b37365)
