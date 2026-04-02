from models.forgetting_model import ForgettingCurveModel

# Step 1 — Create model object
model = ForgettingCurveModel()

# Step 2 — Create fake student revision data
sample_revision_data = [
    {
        "topic": "Derivatives",
        "last_revision": "2026-03-10",
        "revisions": 2
    },
    {
        "topic": "Optics",
        "last_revision": "2026-03-28",
        "revisions": 1
    },
    {
        "topic": "Thermodynamics",
        "last_revision": "2026-02-25",
        "revisions": 0
    }
]

# Step 3 — Run model
result = model.analyze_revision_history(sample_revision_data)

# Step 4 — Print results nicely
print("\n===== MEMORY ANALYSIS RESULT =====\n")

for topic in result["topics_analysis"]:
    print(f"Topic: {topic['topic']}")
    print(f"Days since revision: {topic['days_since_revision']}")
    print(f"Memory score: {topic['memory_score']}")
    print(f"Status: {topic['status']}")
    print("----------------------------")

print("\nRevision Recommendations:")
for rec in result["revision_recommendations"]:
    print("-", rec)