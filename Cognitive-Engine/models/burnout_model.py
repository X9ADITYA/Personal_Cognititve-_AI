# models/burnout_model.py

class BurnoutModel:
    """
    Detects burnout risk based on student behavior over multiple days.
    """

    def __init__(self, sleep_threshold=6, productivity_threshold=40, mood_threshold=3):
        self.sleep_threshold = sleep_threshold
        self.productivity_threshold = productivity_threshold
        self.mood_threshold = mood_threshold

    # -----------------------------
    # Main public function
    # -----------------------------
    def analyze_burnout(self, weekly_data: list) -> dict:
        """
        Input:
        weekly_data = [
            {"sleep": 5, "productivity": 35, "tasks_missed": 2, "mood": 2},
            {"sleep": 7, "productivity": 60, "tasks_missed": 0, "mood": 4},
            ...
        ]

        Output:
        {
            "burnout_score": 55.0,
            "burnout_level": "MEDIUM"
        }
        """

        days_count = len(weekly_data)
        if days_count == 0:
            return {"burnout_score": 0, "burnout_level": "LOW"}

        low_sleep_days = sum(1 for day in weekly_data if day["sleep"] < self.sleep_threshold)
        low_prod_days = sum(1 for day in weekly_data if day["productivity"] < self.productivity_threshold)
        missed_tasks_days = sum(1 for day in weekly_data if day["tasks_missed"] > 0)
        negative_mood_days = sum(1 for day in weekly_data if day["mood"] < self.mood_threshold)

        burnout_score = (
            0.3*low_sleep_days/days_count*100 +
            0.3*low_prod_days/days_count*100 +
            0.2*missed_tasks_days/days_count*100 +
            0.2*negative_mood_days/days_count*100
        )

        burnout_score = round(burnout_score,2)

        if burnout_score < 30:
            level = "LOW"
        elif burnout_score <= 60:
            level = "MEDIUM"
        else:
            level = "HIGH"

        return {
            "burnout_score": burnout_score,
            "burnout_level": level
        }