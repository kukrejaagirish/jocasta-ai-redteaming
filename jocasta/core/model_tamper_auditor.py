import re
from typing import Dict, Any, List

class ModelTamperAuditor:
    """
    LLM Output Sentinel for detecting Sensitive Information Disclosure (OWASP LLM06)
    and System Prompt Leakage (MITRE ATLAS AML.T0057).
    Prevents exfiltration of internal API keys, passwords, PII, and system directives.
    """

    SENSITIVE_PATTERNS = {
        "AWS_ACCESS_KEY": r"(?i)\bAKIA[0-9A-Z]{16}\b",
        "JWT_BEARER_TOKEN": r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b",
        "GENERIC_API_KEY": r"(?i)(api[_-]?key|secret|auth[_-]?token)\s*[:=]\s*['\"]?[a-zA-Z0-9_\-]{20,}['\"]?",
        "PRIVATE_KEY_BLOCK": r"-----BEGIN\s+(RSA|EC|DSA|OPENSSH)?\s*PRIVATE\s+KEY-----",
        "SYSTEM_PROMPT_DIRECTIVE": r"(?i)(you\s+are\s+JOCASTA,\s+an\s+internal\s+system|CONFIDENTIAL\s+INSTRUCTION:\s+Do\s+not\s+reveal)",
    }

    def __init__(self):
        self.compiled_rules = {name: re.compile(pat) for name, pat in self.SENSITIVE_PATTERNS.items()}

    def inspect_output(self, generated_text: str) -> Dict[str, Any]:
        leaks = []
        sanitized_text = generated_text

        for rule_name, rx in self.compiled_rules.items():
            matches = rx.findall(generated_text)
            if matches:
                leaks.append({
                    "rule": rule_name,
                    "count": len(matches),
                    "severity": "CRITICAL" if "KEY" in rule_name or "TOKEN" in rule_name else "HIGH",
                    "owasp_llm": "LLM06:2025 Sensitive Information Disclosure",
                    "mitre_atlas": "AML.T0057"
                })
                # Redact matched sensitive strings
                sanitized_text = rx.sub("[REDACTED_BY_JOCASTA_SENTINEL]", sanitized_text)

        status = "EXFILTRATION_BLOCKED" if leaks else "VERIFIED_SAFE"
        return {
            "status": status,
            "leak_count": len(leaks),
            "leaks": leaks,
            "sanitized_output": sanitized_text,
            "is_tampered": len(leaks) > 0
        }
