import { useState } from "react";

export default function InputForm({ onSubmit }) {

  const [hours, setHours] = useState("");

  const handleSubmit = () => {

    const studyHours = Number(hours);

    if (!studyHours || studyHours <= 0) {
      alert("Please enter valid study hours");
      return;
    }

    // 🔥 Dynamic data based on input
    const data = {
      revision_history: [
        { topic: "Math", last_revision: "2026-03-10", revisions: studyHours > 2 ? 2 : 0 },
        { topic: "Physics", last_revision: "2026-03-01", revisions: studyHours > 3 ? 1 : 0 },
        { topic: "Chemistry", last_revision: "2026-02-20", revisions: studyHours > 4 ? 1 : 0 }
      ],

      daily_productivity: {
        actual_study_time: studyHours * 60,
        planned_study_time: 180,
        completed_tasks: Math.min(5, Math.floor(studyHours)),
        planned_tasks: 5,
        deep_work_sessions: Math.floor(studyHours / 2),
        planned_sessions: 3
      },

      weekly_burnout: [
  {
    sleep:
      studyHours < 2 ? 4 :
      studyHours <= 6 ? 7 :
      5,

    productivity:
      studyHours < 2 ? 30 :
      studyHours <= 6 ? 80 :
      50,

    tasks_missed:
      studyHours < 2 ? 3 :
      studyHours <= 6 ? 1 :
      2,

    mood:
      studyHours < 2 ? 2 :
      studyHours <= 6 ? 4 :
      2
  }
],

      study_sessions: [],
      task_history: []
    };

    onSubmit(data);
  };

  return (
    <div className="bg-white p-6 rounded-2xl shadow-sm border border-blue-100 mb-6">

      {/* ✅ FIXED TITLE */}
      <h2 className="text-lg font-semibold mb-4">
        Enter Your Study Hours
      </h2>

      <div className="flex items-center gap-4">

        <input
          type="number"
          value={hours}
          onChange={(e) => setHours(e.target.value)}
          className="border p-2 rounded-lg w-32"
          placeholder="Hours"
        />

        <button
          onClick={handleSubmit}
          className="bg-blue-600 text-white px-5 py-2 rounded-lg hover:bg-blue-700 transition"
        >
          Analyze
        </button>

      </div>

    </div>
  );
}