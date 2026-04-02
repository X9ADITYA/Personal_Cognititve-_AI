# models/productivity_model.py

class ProductivityModel:
    """
    Calculates student productivity based on planned vs actual study sessions,
    completed tasks, and focus/deep work sessions.
    """

    def __init__(self):
        # Weights for each component
        self.time_weight = 0.4
        self.task_weight = 0.4
        self.focus_weight = 0.2

    # -----------------------------
    # Helper: calculate productivity score
    # -----------------------------
    def _compute_score(self, actual_time, planned_time,
                       completed_tasks, planned_tasks,
                       deep_work_sessions, planned_sessions) -> float:
        # Avoid division by zero
        time_ratio = actual_time / planned_time if planned_time > 0 else 0
        task_ratio = completed_tasks / planned_tasks if planned_tasks > 0 else 0
        focus_ratio = deep_work_sessions / planned_sessions if planned_sessions > 0 else 0

        score = (self.time_weight * time_ratio +
                 self.task_weight * task_ratio +
                 self.focus_weight * focus_ratio) * 100

        # Clamp between 0-100
        score = max(0, min(score, 100))
        return round(score, 2)

    # -----------------------------
    # Helper: determine productivity level
    # -----------------------------
    def _productivity_level(self, score: float) -> str:
        if score < 40:
            return "LOW"
        elif score <= 70:
            return "NORMAL"
        else:
            return "HIGH"

    # -----------------------------
    # Main public function
    # -----------------------------
    def analyze_daily_productivity(self, daily_data: dict) -> dict:
        """
        Input: daily_data = {
            "actual_study_time": 90,  # in minutes
            "planned_study_time": 120,
            "completed_tasks": 3,
            "planned_tasks": 5,
            "deep_work_sessions": 2,
            "planned_sessions": 3
        }

        Output: {
            "productivity_score": 72.5,
            "productivity_level": "NORMAL"
        }
        """

        score = self._compute_score(
            daily_data.get("actual_study_time", 0),
            daily_data.get("planned_study_time", 0),
            daily_data.get("completed_tasks", 0),
            daily_data.get("planned_tasks", 0),
            daily_data.get("deep_work_sessions", 0),
            daily_data.get("planned_sessions", 0)
        )

        level = self._productivity_level(score)

        return {
            "productivity_score": score,
            "productivity_level": level
        }