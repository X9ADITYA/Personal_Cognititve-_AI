import { Link, useLocation } from "react-router-dom";

export default function Sidebar() {
  const location = useLocation();

  const isActive = (path) => location.pathname === path;

  return (
    <div className="w-64 h-screen bg-white border-r border-blue-100 p-6 shadow-sm">

      {/* Logo */}
      <h1 className="text-2xl font-bold text-blue-600 mb-10">
        Cognitive Twin
      </h1>

      <ul className="space-y-4">

        {/* Dashboard */}
        <li>
          <Link
            to="/"
            className={`flex items-center gap-3 p-3 rounded-lg transition ${
              isActive("/")
                ? "bg-blue-100 text-blue-600 font-semibold"
                : "text-gray-600 hover:bg-blue-50"
            }`}
          >
            📊 Dashboard
          </Link>
        </li>

        {/* Study Tracker */}
        <li>
          <Link
            to="/tracker"
            className={`flex items-center gap-3 p-3 rounded-lg transition ${
              isActive("/tracker")
                ? "bg-blue-100 text-blue-600 font-semibold"
                : "text-gray-600 hover:bg-blue-50"
            }`}
          >
            📚 Study Tracker
          </Link>
        </li>

      </ul>

    </div>
  );
}