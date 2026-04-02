# test_recommendation_engine.py

from models.recommendation_engine import RecommendationEngine

engine = RecommendationEngine()

revision_data = {
    "revision_recommendations": ["Revise Derivatives", "Revise Physics"]
}
productivity_data = {
    "productivity_score": 65,
    "productivity_level": "NORMAL"
}
burnout_data = {
    "burnout_score": 55,
    "burnout_level": "MEDIUM"
}
pattern_data = {
    "best_study_hours": [19,20],
    "subjects_needing_attention": ["Physics"],
    "procrastination_days": ["Monday"]
}

result = engine.generate_recommendations(revision_data,
                                         productivity_data,
                                         burnout_data,
                                         pattern_data)

print(result)