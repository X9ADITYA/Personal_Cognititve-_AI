export default function Sidebar() {
  return (
    <div className="w-64 h-screen bg-white border-r border-blue-100 p-6">

      <h1 className="text-2xl font-bold text-blue-600 mb-10">
        Cognitive Twin
      </h1>

      <ul className="space-y-6 text-gray-600">
        <li className="hover:text-blue-600 transition cursor-pointer">
          Dashboard
        </li>
        <li className="hover:text-blue-600 transition cursor-pointer">
          Study Tracker
        </li>
      </ul>

    </div>
  );
}