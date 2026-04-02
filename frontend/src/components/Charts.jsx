export default function Charts({ data }) {

  if (!data || data.length === 0) {
    return (
      <div className="bg-white p-6 rounded-2xl shadow-sm mt-6">
        <p className="text-gray-500">No memory data available</p>
      </div>
    );
  }

  return (
    <div className="bg-white p-6 rounded-2xl shadow-sm mt-6">
      <h2 className="text-lg font-semibold mb-4">
        Memory Analysis
      </h2>

      <div className="space-y-4">
        {data.map((item, index) => (
          <div key={index}>
            
            <div className="flex justify-between text-sm text-gray-600 mb-1">
              <span>{item.topic}</span>
              <span>{item.memory_score}%</span>
            </div>

            <div className="w-full bg-blue-100 rounded-full h-3">
              <div
                className="bg-blue-500 h-3 rounded-full"
                style={{ width: `${item.memory_score}%` }}
              ></div>
            </div>

          </div>
        ))}
      </div>
    </div>
  );
}