import { useState, useEffect } from "react";
import { addSession, getSessions } from "../services/api";

export default function StudyTracker() {

  const [subject, setSubject] = useState("");
  const [duration, setDuration] = useState("");
  const [difficulty, setDifficulty] = useState("");
  const [sessions, setSessions] = useState([]);

  // ✅ Fetch sessions
  const fetchSessions = async () => {
    try {
      const res = await getSessions();
      setSessions(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    fetchSessions();
  }, []);

  // ✅ Add session
  const handleAddSession = async () => {

    if (!subject || !duration || !difficulty) {
      alert("Fill all fields");
      return;
    }

    const newSession = {
      subject,
      duration: Number(duration),
      difficulty: Number(difficulty),
      date: new Date().toLocaleDateString(),
      hour: new Date().getHours()
    };

    try {
      await addSession(newSession);
      fetchSessions(); // refresh
      setSubject("");
      setDuration("");
      setDifficulty("");
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="p-10">

      <h1 className="text-2xl font-bold mb-4">Study Tracker</h1>

      {/* FORM */}
      <div className="bg-white p-6 rounded-2xl shadow mb-6">

        <h2 className="text-lg font-semibold mb-4">
          Log New Study Session
        </h2>

        <div className="grid grid-cols-3 gap-4 mb-4">

          <input
            placeholder="Subject"
            value={subject}
            onChange={(e) => setSubject(e.target.value)}
            className="border p-2 rounded"
          />

          <input
            placeholder="Duration (min)"
            type="number"
            value={duration}
            onChange={(e) => setDuration(e.target.value)}
            className="border p-2 rounded"
          />

          <input
            placeholder="Difficulty (1-5)"
            type="number"
            value={difficulty}
            onChange={(e) => setDifficulty(e.target.value)}
            className="border p-2 rounded"
          />

        </div>

        <button
          onClick={handleAddSession}
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Add Session
        </button>

      </div>

      {/* TABLE */}
      <div className="bg-white p-6 rounded-2xl shadow">

        <h2 className="text-lg font-semibold mb-4">
          Study Sessions
        </h2>

        <table className="w-full text-left">

          <thead>
            <tr className="border-b">
              <th>Subject</th>
              <th>Duration</th>
              <th>Difficulty</th>
              <th>Date</th>
            </tr>
          </thead>

          <tbody>
            {sessions.map((s, i) => (
              <tr key={i} className="border-b">
                <td>{s.subject}</td>
                <td>{s.duration} min</td>
                <td>{s.difficulty}</td>
                <td>{s.date}</td>
              </tr>
            ))}
          </tbody>

        </table>

      </div>

    </div>
  );
}