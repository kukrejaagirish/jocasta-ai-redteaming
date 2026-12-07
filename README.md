# JOCASTA: Autonomous Enterprise LLM Red Teaming, Prompt Injection Firewall & RAG Poisoning Defense Engine

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python: 3.10+](https://img.shields.io/badge/python-3.10+-brightgreen.svg)](https://www.python.org/)
[![Security: Enterprise Grade](https://img.shields.io/badge/Security-OWASP%20LLM%20Top%2010-red.svg)](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
[![MITRE: ATLAS](https://img.shields.io/badge/MITRE-ATLAS%20Matrix-orange.svg)](https://atlas.mitre.org/)
[![Build: Passing](https://img.shields.io/badge/build-passing-brightgreen.svg)](tests/)

> **JOCASTA (Judgmental Operations & Cybernetic Adversarial Security Testing Architecture)** is an autonomous, production-grade AI security gateway, prompt injection firewall, and RAG knowledge-base integrity auditor designed for enterprise LLM deployments, agentic workflows, and frontier GenAI pipelines.

Developed by **Mr. Girish Ramesh Kukreja** (`Cybersecurity Researcher`), JOCASTA provides deterministic defense-in-depth against prompt injection (direct/indirect jailbreaks, payload obfuscation, leaky system prompts), RAG poisoning (corpus contamination, embedding hijack), and sensitive data leakage (PII, API keys, credentials) across high-throughput enterprise inference endpoints.

---

## Operational Telemetry & AI Red Teaming Scorecards

Below are live production execution captures from JOCASTA's HUD runner during automated red teaming and payload interception.

### 1. Inbound Prompt Injection Firewall & Jailbreak Neutralization
<p align="center">
  <a href="#operational-telemetry--ai-red-teaming-scorecards">
    <img src="https://airtap.ai/files/blob_Xq8doPtkMFtUDeeIPTjcJtqbhmSK/jocasta_prompt_firewall.png" alt="JOCASTA Prompt Injection Firewall Interception" width="900" />
  </a>
</p>

### 2. RAG Knowledge Corpus Poisoning & Embedding Hijack Detection
<p align="center">
  <a href="#operational-telemetry--ai-red-teaming-scorecards">
    <img src="https://airtap.ai/files/blob_la2DA1iBDKYnVczyNPGUTlQnJAJB/jocasta_rag_sentinel.png" alt="JOCASTA RAG Sentinel Knowledge Base Integrity Audit" width="900" />
  </a>
</p>

### 3. Outbound Data Exfiltration & PII/Secret Leakage Sanitization
<p align="center">
  <a href="#operational-telemetry--ai-red-teaming-scorecards">
    <img src="https://airtap.ai/files/blob_CWsFW9CeVaTiGooD44TDtepQJ4vd/jocasta_output_sanitizer.png" alt="JOCASTA Outbound LLM Sanitizer" width="900" />
  </a>
</p>

### 4. Enterprise GenAI Resilience & QASS Risk Governance Scorecard
<p align="center">
  <a href="#operational-telemetry--ai-red-teaming-scorecards">
    <img src="https://airtap.ai/files/blob_W1hprB7YmUXTCaBlm7sYgIUSAVKx/jocasta_qass_scorecard.png" alt="JOCASTA QASS Enterprise Scorecard" width="900" />
  </a>
</p>

---

## Architectural Highlights

- **Dual-Phase Prompt Firewall**: Real-time evaluation of token perplexity, entropy anomalies, multi-language bypass tokens, and indirect delimiter hijacking before inference tokens hit downstream foundation models.
- **RAG Integrity Sentinel**: Hash-chained knowledge corpus verification, semantic drift monitoring, and poison token extraction against vector databases (Pinecone, ChromaDB, Weaviate, pgvector).
- **Outbound Secret Scrubbing Engine**: Sub-millisecond regex + Shannon entropy scanning intercepting API keys, OAuth secrets, database connection strings, JWTs, and PII before completion streams exit to the client.
- **QASS (Quality, Accuracy, Safety & Security) Governance Engine**: Benchmarking compliance against OWASP LLM Top 10 (LLM01-LLM10), MITRE ATLAS matrix, and EU AI Act high-risk systemic safety criteria.

---

## Quickstart

```bash
# Clone the repository
git clone https://github.com/kukrejaagirish/jocasta-ai-redteaming.git
cd jocasta-ai-redteaming

# Install in development mode
pip install -e .

# Run the complete autonomous red team campaign
python3 -m jocasta.cli --scenario jocasta/scenarios/adversarial_llm_campaign.json

# Execute unit test suite
pytest tests/ -v
```

---

## Author & Research Attribution

- **Researcher**: Mr. Girish Ramesh Kukreja
- **Designation**: Cybersecurity Researcher
- **Contact**: `kukrejaagirish@gmail.com`
- **LinkedIn**: [Girish Ramesh Kukreja](https://www.linkedin.com/in/girish-ramesh-kukreja-a12b37365)
- **GitHub**: [@kukrejaagirish](https://github.com/kukrejaagirish)
