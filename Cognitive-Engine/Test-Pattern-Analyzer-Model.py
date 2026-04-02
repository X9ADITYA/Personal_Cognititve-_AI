# test_pattern_model.py

from models.pattern_analyzer_model import PatternAnalyzer

model = PatternAnalyzer()

study_sessions = [
    {"date":"2026-03-20","subject":"Math","duration":90,"hour":19},
    {"date":"2026-03-21","subject":"Physics","duration":60,"hour":20},
    {"date":"2026-03-22","subject":"Math","duration":80,"hour":19}
]

task_history = [
    {"date":"2026-03-20","subject":"Math","completed":True},
    {"date":"2026-03-21","subject":"Physics","completed":False},
    {"date":"2026-03-22","subject":"Math","completed":True}
]

result = model.analyze_patterns(study_sessions, task_history)
print(result)