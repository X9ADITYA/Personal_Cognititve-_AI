# models/pattern_model.py

from collections import defaultdict
from statistics import mean

class PatternAnalyzer:
    """
    Analyzes student study patterns from historical data.
    """

    def __init__(self):
        pass

    def analyze_patterns(self, study_sessions: list, task_history: list) -> dict:
        """
        Inputs:
        study_sessions = [
            {"date":"2026-03-20","subject":"Math","duration":90, "hour":19},
            {"date":"2026-03-21","subject":"Physics","duration":60, "hour":20},
            ...
        ]
        task_history = [
            {"date":"2026-03-20","subject":"Math","completed":True},
            {"date":"2026-03-21","subject":"Physics","completed":False},
            ...
        ]

        Output:
        {
            "best_study_hours": [19,20],
            "avg_session_length": {"Math": 85, "Physics": 60},
            "subjects_needing_attention": ["Physics"],
            "procrastination_days": ["Monday"]
        }
        """

        # -----------------------------
        # 1. Best study hours
        # -----------------------------
        hour_count = defaultdict(int)
        for session in study_sessions:
            hour_count[session["hour"]] += 1

        if hour_count:
            max_count = max(hour_count.values())
            best_hours = [hour for hour, count in hour_count.items() if count == max_count]
        else:
            best_hours = []

        # -----------------------------
        # 2. Average session length per subject
        # -----------------------------
        subject_durations = defaultdict(list)
        for session in study_sessions:
            subject_durations[session["subject"]].append(session["duration"])

        avg_session_length = {subj: round(mean(durs),2) for subj, durs in subject_durations.items()}

        # -----------------------------
        # 3. Subjects needing attention
        # -----------------------------
        subjects_needing_attention = []
        subject_completion = defaultdict(lambda: [0,0])  # completed, total

        for task in task_history:
            subject_completion[task["subject"]][1] += 1
            if task["completed"]:
                subject_completion[task["subject"]][0] += 1

        for subj, (completed, total) in subject_completion.items():
            if total > 0 and (completed/total) < 0.7:  # less than 70% completion
                subjects_needing_attention.append(subj)

        # -----------------------------
        # 4. Procrastination trends
        # -----------------------------
        import datetime
        procrastination_days = []
        weekday_missed = defaultdict(int)
        for task in task_history:
            if not task["completed"]:
                date_obj = datetime.datetime.strptime(task["date"], "%Y-%m-%d")
                weekday = date_obj.strftime("%A")
                weekday_missed[weekday] += 1

        if weekday_missed:
            max_missed = max(weekday_missed.values())
            procrastination_days = [day for day, count in weekday_missed.items() if count == max_missed]

        return {
            "best_study_hours": best_hours,
            "avg_session_length": avg_session_length,
            "subjects_needing_attention": subjects_needing_attention,
            "procrastination_days": procrastination_days
        }