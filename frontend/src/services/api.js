import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const analyzeData = (data) => API.post("/analyze", data);

// ✅ NEW
export const addSession = (data) => API.post("/sessions", data);
export const getSessions = () => API.get("/sessions");