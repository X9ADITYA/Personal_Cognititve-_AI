# test_productivity_model.py

from models.productivity_model import ProductivityModel

model = ProductivityModel()

sample_day = {
    "actual_study_time": 90,
    "planned_study_time": 120,
    "completed_tasks": 3,
    "planned_tasks": 5,
    "deep_work_sessions": 2,
    "planned_sessions": 3
}

result = model.analyze_daily_productivity(sample_day)

print(result)