# models/forgetting_model.py

import math
from datetime import datetime

class ForgettingCurveModel:
    """
    Simulates human memory decay using Ebbinghaus Forgetting Curve.
    Calculates memory strength and revision urgency for each topic.
    """

    def __init__(self):
        pass

    # -----------------------------
    # Helper: calculate days passed
    # -----------------------------
    def _days_since_revision(self, last_revision_date: str) -> int:
        today = datetime.today()
        last_date = datetime.strptime(last_revision_date, "%Y-%m-%d")
        return (today - last_date).days

    # -----------------------------
    # Helper: compute memory score
    # -----------------------------
    def _memory_score(self, days_since_revision: int, revision_count: int) -> float:
        stability = 1 + (0.5 * revision_count)
        score = 100 * math.exp(-days_since_revision / stability)
        return round(score, 2)

    # -----------------------------
    # Helper: classify memory status
    # -----------------------------
    def _memory_status(self, score: float) -> str:
        if score < 40:
            return "REVISE_NOW"
        elif score < 70:
            return "REVIEW_SOON"
        else:
            return "SAFE"

    # -----------------------------
    # Main public function
    # -----------------------------
    def analyze_revision_history(self, revision_history: list) -> dict:
        """
        Input:
        revision_history = [
            {"topic":"Derivatives","last_revision":"2026-03-15","revisions":2}
        ]

        Output:
        Dictionary with memory scores and revision recommendations.
        """

        results = []
        revise_today = []

        for topic_data in revision_history:
            topic = topic_data["topic"]
            last_revision = topic_data["last_revision"]
            revision_count = topic_data["revisions"]

            days = self._days_since_revision(last_revision)
            score = self._memory_score(days, revision_count)
            status = self._memory_status(score)

            topic_result = {
                "topic": topic,
                "days_since_revision": days,
                "memory_score": score,
                "status": status
            }

            results.append(topic_result)

            if status == "REVISE_NOW":
                revise_today.append(f"Revise {topic}")

        return {
            "topics_analysis": results,
            "revision_recommendations": revise_today
        }