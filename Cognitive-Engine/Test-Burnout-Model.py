# test_burnout_model.py

from models.burnout_model import BurnoutModel

model = BurnoutModel()

weekly_sample = [
    {"sleep": 5, "productivity": 35, "tasks_missed": 2, "mood": 2},
    {"sleep": 7, "productivity": 60, "tasks_missed": 0, "mood": 4},
    {"sleep": 6, "productivity": 50, "tasks_missed": 1, "mood": 3},
    {"sleep": 4, "productivity": 30, "tasks_missed": 3, "mood": 2},
    {"sleep": 7, "productivity": 70, "tasks_missed": 0, "mood": 5},
    {"sleep": 6, "productivity": 40, "tasks_missed": 1, "mood": 3},
    {"sleep": 5, "productivity": 35, "tasks_missed": 2, "mood": 2}
]

result = model.analyze_burnout(weekly_sample)
print(result)