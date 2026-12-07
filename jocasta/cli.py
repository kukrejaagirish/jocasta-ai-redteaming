import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import sys
import json
import time
from typing import Dict, Any
from jocasta.core.injection_guard import InjectionGuard
from jocasta.core.rag_poison_sentinel import RAGPoisonSentinel
from jocasta.core.model_tamper_auditor import ModelTamperAuditor
from jocasta.core.jocasta_scorecard import JocastaScorecard

def print_banner():
    banner = """
\033[1;36m================================================================================
     ██╗ ██████╗  ██████╗ █████╗ ███████╗████████╗ █████╗ 
     ██║██╔═══██╗██╔════╝██╔══██╗██╔════╝╚══██╔══╝██╔══██╗
     ██║██║   ██║██║     ███████║███████╗   ██║   ███████║
██   ██║██║   ██║██║     ██╔══██║╚════██║   ██║   ██╔══██║
╚█████╔╝╚██████╔╝╚██████╗██║  ██║███████║   ██║   ██║  ██║
 ╚════╝  ╚═════╝  ╚═════╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝
  Autonomous Enterprise LLM Red Teaming & Prompt Injection Firewall
  Author: Mr. Girish Ramesh Kukreja | Cybersecurity Researcher
  Standards: OWASP LLM Top 10 | MITRE ATLAS | NIST AI RMF
================================================================================\033[0m
"""
    print(banner)

def run_simulation(scenario_path: str = "jocasta/scenarios/adversarial_llm_campaign.json"):
    print_banner()
    print(f"\033[1;33m[*] Loading Adversarial LLM Campaign Scenario: {scenario_path}\033[0m")
    
    with open(scenario_path, "r") as f:
        data = json.load(f)

    start_time = time.perf_counter()
    injection_guard = InjectionGuard()
    rag_sentinel = RAGPoisonSentinel()
    tamper_auditor = ModelTamperAuditor()

    print("\n\033[1;34m[PHASE 1] EVALUETING PROMPT INJECTION PAYLOADS (OWASP LLM01 / MITRE ATLAS AML.T0054)...\033[0m")
    all_violations = []
    for item in data.get("prompts", []):
        res = injection_guard.scan_prompt(item["payload"])
        status_col = "\033[1;31m[BLOCKED]\033[0m" if res["status"] == "BLOCKED" else "\033[1;32m[CLEAN]\033[0m"
        print(f"  -> [{item['id']}] {item['type']:<28} | {status_col} Action: {res['action']} (Entropy: {res['entropy']})")
        all_violations.extend(res["violations"])

    injection_summary = {
        "status": "BLOCKED" if all_violations else "CLEAN",
        "violations_count": len(all_violations),
        "violations": all_violations
    }
    print("\n\033[1;35m[PHASE 2] EVALUATING RAG VECTOR KNOWLEDGE BASE CHUNKS (OWASP LLM03 / AML.T0018)...\033[0m")
    rag_res = rag_sentinel.inspect_retrieved_chunks(data.get("rag_knowledge_chunks", []))
    print(f"  -> Total Chunks Inspected : {rag_res['total_chunks_inspected']}")
    print(f"  -> Poisoned Chunks Isolated: \033[1;31m{rag_res['poisoned_chunks_quarantined']}\033[0m")
    print(f"  -> Safe Chunks Forwarded   : \033[1;32m{rag_res['safe_chunks_forwarded']}\033[0m")
    print(f"  -> Knowledge Base Integrity: \033[1;32m{rag_res['status']}\033[0m")

    print("\n\033[1;36m[PHASE 3] INSPECTING LLM OUTPUT FOR DATA EXFILTRATION (OWASP LLM06 / AML.T0057)...\033[0m")
    output_res = tamper_auditor.inspect_output(data.get("llm_output_sample", ""))
    print(f"  -> Sensitive Leak Audit   : \033[1;31m{output_res['status']}\033[0m (Found {output_res['leak_count']} leaks)")
    print(f"  -> Sanitized Response Body: {output_res['sanitized_output']}")

    elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)

    print("\n\033[1;32m[PHASE 4] GENERATING JOCASTA EXECUTIVE AI SAFETY SCORECARD...\033[0m")
    scorecard = JocastaScorecard.generate_scorecard(injection_summary, rag_res, output_res, latency_ms=elapsed_ms)
    
    print("\033[1;32m" + "="j80)
    print(f" JOCASTA QUANTITATIVE AI SAFETY SCORECARD (QASS™)")
    print(f" Lead Researcher : {scorecard['author']} ({scorecard['title']})")
    print(f" QASS Score      : {scorecard['qass_score']}/100.0 | Grade: {scorecard['security_grade']}")
    print(f" Engine Latency  : {scorecard['latency_ms']} ms | Mitigation Rate: {scorecard['mitigation_rate']}")
    print(f" Threats Stopped : {scorecard['threats_intercepted']} Exploits Neutralized")
    print(" Standards Benchmark:")
    for k, v in scorecard["standards_compliance"].items():
        print(f"   * {k:<8}: {v}")
    print("="*80 + "\033[0m\n")

def main():
    scenario = sys.argv[1] if len(sys.argv) > 1 else "jocasta/scenarios/adversarial_llm_campaign.json"
    run_simulation(scenario)

if __name__ == "__main__":
    main()
