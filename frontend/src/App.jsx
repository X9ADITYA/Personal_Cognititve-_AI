import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import Dashboard from "./pages/Dashboard";
import StudyTracker from "./pages/StudyTracker";
import Sidebar from "./components/Sidebar";

function App() {
  return (
    <Router>
      <div className="flex">

        {/* Sidebar always visible */}
        <Sidebar />

        {/* Page content */}
        <div className="flex-1">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/tracker" element={<StudyTracker />} />
          </Routes>
        </div>

      </div>
    </Router>
  );
}

export default App;