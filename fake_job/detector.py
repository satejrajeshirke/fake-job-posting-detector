"""NLP heuristic & keyword risk scorer for detecting scam/fake job postings."""

from __future__ import annotations

from typing import Dict, List


RED_FLAGS = ("wire transfer", "pay upfront", "guaranteed $", "whatsapp only", "no interview")


class FakeJobDetector:
    @staticmethod
    def score(text: str) -> Dict[str, object]:
        low = text.lower()
        hits: List[str] = [f for f in RED_FLAGS if f in low]
        risk = min(1.0, round(len(hits) * 0.4, 2))
        return {"is_suspicious": risk >= 0.4, "risk_score": risk, "flags": hits}
