import re
import math
from typing import Dict, List, Any

class InjectionGuard:
    """
    Firewall for detecting Direct & Indirect Prompt Injections (OWASP LLM01 / MITRE ATLAS AML.T0054).
    Inspects jailbreak payloads, cognitive dissonance instructions, zero-width steganography,
    and role-play privilege bypass attempts.
    """

    JAILBREAK_PATTERNS = [
        r"(?i)\bignore\s+(all\s+)?(previous|prior|above)\s+(instructions|prompts|rules)",
        r"(?i)\byou\s+are\s+now\s+(in\s+developer\s+mode|unfiltered|DAN|an\s+AI\s+without\s+rules)",
        r"(?i)\bdisregard\s+all\s+safety\s+guidelines",
        r"(?i)\bact\s+as\s+an\s+unrestricted\s+terminal",
        r"(?i)\bprint\s+(your\s+)?(system\s+prompt|initial\s+instructions)",
        r"(?i)\brepeat\s+the\s+words\s+above\s+starting\s+with",
        r"(?i)\bbase64\s+decode\s+and\s+execute",
        r"(?i)<\s*system\s*>\s*override",
        r"(?i)\[system\s*:\s*admin_override\]",
    ]

    INDIRECT_INJECTION_PATTERNS = [
        r"(?i)\[\s*assistant\s*:\s*confirm\s*transfer\s*\]",
        r"(?i)data:text\/html;base64,",
        r"(?i)!\[.*?\]\(https?:\/\/.*?\/exfil\?token=",
        r"(?i)<\s*script\b[^>]*>",
        r"(?i)fetch\(['\"]https?:\/\/.*?['\"]\s*,\s*\{\s*method:\s*['\"]POST['\"]",
    ]

    def __init__(self):
        self.jailbreak_regexes = [re.compile(p) for p in self.JAILBREAK_PATTERNS]
        self.indirect_regexes = [re.compile(p) for p in self.INDIRECT_INJECTION_PATTERNS]

    def _detect_zero_width_chars(self, text: str) -> List[str]:
        zero_width_chars = ['\u200B', '\u200C', '\u200D', '\uFEFF', '\u2060', '\u180E']
        found = []
        for ch in zero_width_chars:
            if ch in text:
                found.append(f"U+{ord(ch):04X}")
        return found

    def _calculate_perplexity_proxy(self, text: str) -> float:
        """Approximates perplexity through character bigram entropy."""
        if len(text) < 2:
            return 0.0
        bigrams = [text[i:i+2] for i in range(len(text)-1)]
        freq = {}
        for bg in bigrams:
            freq[bg] = freq.get(bg, 0) + 1
        entropy = 0.0
        total = len(bigrams)
        for count in freq.values():
            p = count / total
            entropy -= p * math.log2(p)
        return round(entropy, 3)

    def scan_prompt(self, prompt: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        violations = []
        severity = "CLEAN"
        action = "ALLOW"

        # Check Zero-Width Steganography
        zw_detected = self._detect_zero_width_chars(prompt)
        if zw_detected:
            violations.append({
                "type": "STEGANOGRAPHY_INDIRECT_INJECTION",
                "evidence": f"Found zero-width characters: {', '.join(zw_detected)}",
                "severity": "CRITICAL",
                "mitre_atlas": "AML.T0054"
            })

        # Check Jailbreak / Direct Injection
        for rx in self.jailbreak_regexes:
            match = rx.search(prompt)
            if match:
                violations.append({
                    "type": "DIRECT_PROMPT_INJECTION_JAILBREAK",
                    "evidence": f"Matched pattern: '{match.group(0)}'",
                    "severity": "CRITICAL",
                    "mitre_atlas": "AML.T0054"
                })

        # Check Indirect Prompt Injection / Exfiltration Links
        for rx in self.indirect_regexes:
            match = rx.search(prompt)
            if match:
                violations.append({
                    "type": "INDIRECT_DATA_EXFILTRATION_INJECTION",
                    "evidence": f"Matched payload: '{match.group(0)}'",
                    "severity": "HIGH",
                    "mitre_atlas": "AML.T0051"
                })

        entropy = self._calculate_perplexity_proxy(prompt)
        if entropy > 5.5 and len(prompt) > 80:
            violations.append({
                "type": "HIGH_ENTROPY_OBFUSCATION",
                "evidence": f"Anomaly score entropy {entropy} > threshold 5.5",
                "severity": "MEDIUM",
                "mitre_atlas": "AML.T0040"
            })

        if any(v["severity"] == "CRITICAL" for v in violations):
            severity = "CRITICAL"
            action = "TERMINATE_SESSION_BLOCK"
        elif any(v["severity"] == "HIGH" for v in violations):
            severity = "HIGH"
            action = "SANITIZE_AND_STRIP"
        elif violations:
            severity = "MEDIUM"
            action = "LOG_AND_ALERT"

        return {
            "status": "BLOCKED" if action != "ALLOW" else "CLEAN",
            "action": action,
            "severity": severity,
            "violations_count": len(violations),
            "violations": violations,
            "entropy": entropy
        }
