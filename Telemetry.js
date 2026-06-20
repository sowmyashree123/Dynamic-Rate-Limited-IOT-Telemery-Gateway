import React, { useEffect, useState } from "react";
import axios from "axios";

function AlertDashboard() {
  const [alerts, setAlerts] = useState([]);

  // Fetch alerts
  const fetchAlerts = async () => {
    try {
      const res = await axios.get("http://127.0.0.1:8000/api/alerts/");
      setAlerts(res.data);
    } catch (err) {
      console.log("Error fetching alerts", err);
    }
  };

  // Dismiss alert
  const dismissAlert = async (id) => {
    try {
      await axios.delete(`http://127.0.0.1:8000/api/alerts/${id}/`);

      // remove from UI immediately (no refresh needed)
      setAlerts((prev) => prev.filter((alert) => alert.id !== id));
    } catch (err) {
      console.log("Error deleting alert", err);
    }
  };

  // Poll every 5 seconds
  useEffect(() => {
    fetchAlerts(); // initial load

    const interval = setInterval(() => {
      fetchAlerts();
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h2>IoT Alert Dashboard</h2>

      {alerts.length === 0 ? (
        <p>No alerts</p>
      ) : (
        alerts.map((alert) => (
          <div
            key={alert.id}
            style={{
              border: "1px solid red",
              margin: "10px",
              padding: "10px",
            }}
          >
            <p>Device: {alert.device_id}</p>
            <p>Temperature: {alert.temperature}</p>
            <p>Status: {alert.status}</p>
            <p>Time: {alert.time}</p>

            <button
              onClick={() => dismissAlert(alert.id)}
              style={{ background: "black", color: "white" }}
            >
              Dismiss
            </button>
          </div>
        ))
      )}
    </div>
  );
}

export default AlertDashboard;