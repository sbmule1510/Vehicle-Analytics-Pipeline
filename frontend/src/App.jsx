import { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [vehicles, setVehicles] = useState([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [colorSummary, setColorSummary] = useState({});
  
useEffect(() => {
  axios.get("http://127.0.0.1:5000/api/color-summary")
  .then((response) => {
    setColorSummary(response.data.color_summary || {});
  })
  .catch((error) => {
    console.log("Color Summary Error:", error);
  });
  const fetchVehicles = () => {
    axios.get("http://127.0.0.1:5000/api/vehicles")
      .then((response) => {
        setVehicles(response.data.vehicles || []);
        setTotal(response.data.total_vehicles || 0);
        setError("");
        setLoading(false);
      })
      .catch(() => {
        setError("Backend not connected. Please start Flask.");
        setLoading(false);
      });
  };
  fetchVehicles();
  const interval = setInterval(fetchVehicles, 3000);
  return () => clearInterval(interval);
}, []);

  const countType = (type) =>
    vehicles.filter((v) => v.vehicle_type?.toLowerCase() === type).length;
  const countDirection = (direction) =>
  vehicles.filter(
    (v) => v.direction?.toUpperCase() === direction
  ).length;
  return (
    <div className="dashboard">
      <header className="header">
        <div>
          <h1>Vehicle Analytics</h1>
          <p>Real-Time Vehicle Monitoring Dashboard</p>
        </div>
        <span className="status">Analytics Dashboard</span>
      </header>
      <h2>Overview</h2>
      <div className="cards">
        <div className="card">
          <h3>Total Vehicles</h3>
          <h1>{total}</h1>
        </div>
        <div className="card">
          <h3>Cars</h3>
          <h1>{countType("car")}</h1>
        </div>
        <div className="card">
          <h3>Buses</h3>
          <h1>{countType("bus")}</h1>
        </div>
        <div className="card">
          <h3>Trucks</h3>
          <h1>{countType("truck")}</h1>
        </div>
        <div className="card">
          <h3>Motorcycles</h3>
          <h1>{countType("motorcycle")}</h1>
        </div>
        <div className="card">
  <h3>Vehicles IN</h3>
  <h1>{countDirection("IN")}</h1>
</div>
<div className="card">
  <h3>Vehicles OUT</h3>
  <h1>{countDirection("OUT")}</h1>
</div>
      </div>
      <section className="table-section">
  <h2>Vehicle Color Breakdown</h2>
  <div className="cards">
    {Object.entries(colorSummary).map(([color, count]) => (
      <div className="card" key={color}>
        <h3>{color} Vehicles</h3>
        <h1>{count}</h1>
      </div>
    ))}
  </div>
</section>
      <section className="table-section">
        <h2>Vehicle Detection Records</h2>
        {loading && <p>Loading vehicle data...</p>}
        {error && <p className="error">{error}</p>}
        {!loading && !error && (
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Vehicle ID</th>
                <th>Type</th>
                <th>Color</th>
                <th>Direction</th>
                <th>Timestamp</th>
              </tr>
            </thead>
            <tbody>
              {vehicles.map((vehicle) => (
                <tr key={vehicle.id}>
                  <td>{vehicle.id}</td>
                  <td>{vehicle.vehicle_id}</td>
                  <td>{vehicle.vehicle_type}</td>
                  <td>{vehicle.color}</td>
                  <td>{vehicle.direction}</td>
                  <td>{vehicle.timestamp}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>
    </div>
  );
}

export default App;