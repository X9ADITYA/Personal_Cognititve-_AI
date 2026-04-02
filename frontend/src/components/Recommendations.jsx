export default function Recommendations({ data }) {

  if (!data) return null;

  const recs = data.recommendations?.revision_recommendations || [];
  const insights = data.recommendations?.insights || [];

  return (
    <div className="bg-white p-6 rounded-2xl shadow-sm mt-6 border border-blue-100">

      <h2 className="text-lg font-semibold mb-4">
        AI Recommendations
      </h2>

      {/* Recommendations */}
      <div className="mb-4">
        <h3 className="text-blue-500 font-medium mb-2">
          Actions to Take
        </h3>

        <ul className="list-disc pl-5 text-gray-600 space-y-1">
          {recs.length > 0 ? (
            recs.map((r, i) => <li key={i}>{r}</li>)
          ) : (
            <li>No urgent actions</li>
          )}
        </ul>
      </div>

      {/* Insights */}
      <div>
        <h3 className="text-blue-500 font-medium mb-2">
          Insights
        </h3>

        <ul className="list-disc pl-5 text-gray-600 space-y-1">
          {insights.length > 0 ? (
            insights.map((i, idx) => <li key={idx}>{i}</li>)
          ) : (
            <li>No insights available</li>
          )}
        </ul>
      </div>

    </div>
  );
}