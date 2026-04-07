import { useEffect, useState } from "react";
import axios from "axios";

const API_BASE = "http://localhost:8001"; // ✅ FIXED

function App() {
  const [stats, setStats] = useState({});

  const fetchStats = async () => {
    try {
      const res = await axios.get(`${API_BASE}/stats`);
      setStats(res.data);
    } catch (err) {
      console.error("API error:", err);
    }
  };

  useEffect(() => {
    fetchStats();
    const interval = setInterval(fetchStats, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>📊 Dashboard</h1>
      <p>Queue: {stats.queued}</p>
      <p>Status: {stats.status}</p>
      <p>Success: {stats.success}</p>
      <p>Failed: {stats.failed}</p>
    </div>
  );
}

export default App;