# models/recommendation_engine.py

class RecommendationEngine:
    """
    Generates actionable recommendations based on outputs from
    ForgettingCurveModel, ProductivityModel, BurnoutModel, and PatternAnalyzer.
    """

    def __init__(self):
        pass

    def generate_recommendations(self,
                                 revision_data: dict,
                                 productivity_data: dict,
                                 burnout_data: dict,
                                 pattern_data: dict) -> dict:
        """
        Input: dictionaries from all modules
        Output: consolidated recommendations and insights
        """

        recommendations = []
        insights = []

        # -----------------------------
        # 1. Revision suggestions
        # -----------------------------
        revision_recs = revision_data.get("revision_recommendations", [])
        recommendations.extend(revision_recs)

        # -----------------------------
        # 2. Adjust workload if burnout risk
        # -----------------------------
        burnout_level = burnout_data.get("burnout_level", "LOW")
        if burnout_level == "HIGH":
            recommendations.append("Reduce workload today")
            insights.append("High burnout risk detected. Prioritize rest.")
        elif burnout_level == "MEDIUM":
            recommendations.append("Moderate your workload")
            insights.append("Some burnout risk detected. Take breaks between sessions.")

        # -----------------------------
        # 3. Productivity-based insights
        # -----------------------------
        prod_level = productivity_data.get("productivity_level", "NORMAL")
        prod_score = productivity_data.get("productivity_score", 0)
        insights.append(f"Productivity level: {prod_level} ({prod_score})")

        # -----------------------------
        # 4. Pattern-based recommendations
        # -----------------------------
        best_hours = pattern_data.get("best_study_hours", [])
        if best_hours:
            insights.append(f"Best study hours: {', '.join(map(str, best_hours))}")

        subjects_attention = pattern_data.get("subjects_needing_attention", [])
        for subj in subjects_attention:
            recommendations.append(f"Spend more time on {subj}")

        procrast_days = pattern_data.get("procrastination_days", [])
        if procrast_days:
            insights.append(f"Procrastination is high on: {', '.join(procrast_days)}")

        return {
            "revision_recommendations": recommendations,
            "insights": insights
        }