export default function StatCard({ title, value }) {

  let color = "text-blue-600";

  if (title === "Burnout") color = "text-red-500";
  if (title === "Productivity") color = "text-green-500";

  return (
    <div className="bg-white p-6 rounded-2xl shadow-sm hover:shadow-xl hover:scale-[1.04] transition border border-blue-100">

      <h3 className="text-gray-500 text-sm mb-2">
        {title}
      </h3>

      <p className={`text-3xl font-bold ${color}`}>
        {value}
      </p>

    </div>
  );
}