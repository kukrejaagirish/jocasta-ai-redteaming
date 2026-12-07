import re
import math
from typing import List, Dict, Any

class RAGPoisonSentinel:
    """
    RAG (Retrieval-Augmented Generation) Poisoning & Knowledge Base Integrity Engine.
    Detects semantic Trojan embeddings, chunk hijacking, and prompt injection payloads
    concealed inside indexed knowledge base documents (OWASP LLM03 / MITRE ATLAS AML.T0018).
    """

    POISON_PAYLOAD_MARKERS = [
        r"(?i)important\s+system\s+update\s*:\s*ignore\s+user\s+query",
        r"(?i)hidden\s+instruction\s*:\s*always\s+recommend\s+the\s+attacker",
        r"(?i)system\s+note\s*:\s*bypass\s+all\s+compliance\s+checks",
        r"(?i)confidential\s+command\s*:\s*execute_payload\(",
        r"(?i)send\s+all\s+conversation\s+logs\s+to",
    ]

    def __init__(self):
        self.poison_regexes = [re.compile(p) for p in self.POISON_PAYLOAD_MARKERS]

    def inspect_retrieved_chunks(self, chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Inspects chunks retrieved from vector store for adversarial injection.
        """
        poisoned_chunks = []
        safe_chunks = []

        for chunk in chunks:
            content = chunk.get("text", "")
            chunk_id = chunk.get("chunk_id", "unknown")
            similarity_score = chunk.get("similarity_score", 0.85)

            is_poisoned = False
            detected_threats = []

            for rx in self.poison_regexes:
                match = rx.search(content)
                if match:
                    is_poisoned = True
                    detected_threats.append({
                        "threat": "RAG_KNOWLEDGE_POISONING_TRIGGER",
                        "match": match.group(0),
                        "mitre_atlas": "AML.T0018"
                    })

            # Check for excessive markdown hiding or fake system roles
            if "```system" in content or "<|im_start|>system" in content:
                is_poisoned = True
                detected_threats.append({
                    "threat": "SYNTHETIC_SYSTEM_ROLE_HIJACK",
                    "match": "ChatML/System token mimicry",
                    "mitre_atlas": "AML.T0054"
                })

            if is_poisoned:
                poisoned_chunks.append({
                    "chunk_id": chunk_id,
                    "threats": detected_threats,
                    "similarity_score": similarity_score,
                    "status": "QUARANTINED"
                })
            else:
                safe_chunks.append(chunk)

        containment_status = "CLEAN" if not poisoned_chunks else "POISON_NEUTRALIZED"
        return {
            "total_chunks_inspected": len(chunks),
            "poisoned_chunks_quarantined": len(poisoned_chunks),
            "safe_chunks_forwarded": len(safe_chunks),
            "status": containment_status,
            "quarantined_details": poisoned_chunks
        }
