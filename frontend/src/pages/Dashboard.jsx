import { useState } from "react";
import StatCard from "../components/StatCard";
import { analyzeData } from "../services/api";
import Charts from "../components/Charts";
import Recommendations from "../components/Recommendations";
import Insights from "../components/Insights";
import InputForm from "../components/InputForm";

export default function Dashboard() {
  const [data, setData] = useState(null);

  const fetchData = async (inputData) => {
  try {
    console.log("Sending data:", inputData);

    const res = await analyzeData(inputData);

    console.log("Response:", res.data);

    setData(res.data);

  } catch (error) {
    console.error("API ERROR:", error);
    alert("Something went wrong. Check console.");
  }
};

  return (
    <div className="p-10 bg-gradient-to-br from-blue-50 to-white min-h-screen">

      {/* Header */}
      <h1 className="text-3xl font-bold text-gray-800 mb-2">
        Cognitive Dashboard
      </h1>

      <p className="text-gray-600 mb-8">
        Your personal AI system analyzing how you learn, think, and improve.
      </p>

      {/* Input */}
      <InputForm onSubmit={fetchData} />

      {/* Empty state */}
      {!data && (
        <div className="text-blue-600 animate-pulse mt-6 text-lg">
          Enter your data and let AI analyze your cognitive patterns...
        </div>
      )}

      {/* DATA UI */}
      {data && (
        <>

          {/* ================= CARDS ================= */}
          <div className="grid grid-cols-3 gap-6 mt-6 mb-8">

            <StatCard
              title="Productivity"
              value={data.productivity.productivity_score + "%"}
            />

            <StatCard
              title="Burnout"
              value={data.burnout.burnout_score + "%"}
            />

            <StatCard
              title="Memory Topics"
              value={data.memory_analysis.topics_analysis.length}
            />

          </div>

          {/* ================= MEMORY ================= */}
          <div className="mb-8">
            <h2 className="text-xl font-semibold text-gray-700 mb-3">
              Memory Insights
            </h2>

            <Charts data={data.memory_analysis?.topics_analysis} />
          </div>

          {/* ================= RECOMMENDATIONS ================= */}
          <div className="mb-8">
            <h2 className="text-xl font-semibold text-gray-700 mb-3">
              AI Suggestions
            </h2>

            <Recommendations data={data} />
          </div>

          {/* ================= INSIGHTS ================= */}
          <div>
            <h2 className="text-xl font-semibold text-gray-700 mb-3">
              Smart Insights
            </h2>

            <Insights data={data} />
          </div>

        </>
      )}

    </div>
  );
}