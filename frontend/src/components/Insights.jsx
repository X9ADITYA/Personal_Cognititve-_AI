export default function Insights({ data }) {

  if (!data) return null;

  const bestHours = data.study_patterns?.best_study_hours || [];
  const weakSubjects = data.study_patterns?.subjects_needing_attention || [];

  return (
    <div className="grid grid-cols-2 gap-6 mt-6">

      {/* Best Study Time */}
      <div className="bg-white p-6 rounded-2xl shadow-sm border border-blue-100">
        <h2 className="text-lg font-semibold mb-2 text-blue-500">
          Best Study Hours
        </h2>

        <p className="text-gray-700 text-xl font-bold">
          {bestHours.length > 0 ? bestHours.join(", ") + " hrs" : "No data"}
        </p>
      </div>

      {/* Weak Subjects */}
      <div className="bg-white p-6 rounded-2xl shadow-sm border border-blue-100">
        <h2 className="text-lg font-semibold mb-2 text-blue-500">
          Needs Attention
        </h2>

        <p className="text-gray-700 text-xl font-bold">
          {weakSubjects.length > 0 ? weakSubjects.join(", ") : "All good"}
        </p>
      </div>

    </div>
  );
}