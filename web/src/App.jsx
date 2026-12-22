import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000";

export default function App() {
  const [day, setDay] = useState("2026-12-22");
  const [summary, setSummary] = useState(null);
  const [devs, setDevs] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    setError("");
    Promise.all([
      fetch(`${API}/summary?day=${day}`).then((r) => r.json()),
      fetch(`${API}/developers?day=${day}`).then((r) => r.json()),
    ])
      .then(([s, d]) => {
        setSummary(s);
        setDevs(d.developers || []);
      })
      .catch(() => setError("API reach panna mudiyala — port 8000 check pannunga."));
  }, [day]);

  return (
    <div style={{ fontFamily: "system-ui", maxWidth: 860, margin: "2rem auto", padding: "0 1rem" }}>
      <h1>CogniStream Flow Dashboard</h1>
      <label>
        Date:{" "}
        <input type="date" value={day} onChange={(e) => setDay(e.target.value)} />
      </label>

      {error && <p style={{ color: "crimson" }}>{error}</p>}

      {summary && (
        <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 12, margin: "1.5rem 0" }}>
          <div><strong>Total Blocks</strong><div>{summary.total_blocks}</div></div>
          <div><strong>90m+ Flow Blocks</strong><div>{summary.flow_blocks}</div></div>
          <div><strong>Flow Minutes</strong><div>{Number(summary.flow_minutes).toFixed(1)}</div></div>
        </div>
      )}

      <table border="1" cellPadding="8" cellSpacing="0" width="100%">
        <thead>
          <tr>
            <th>Developer</th>
            <th>Team</th>
            <th>Total Blocks</th>
            <th>Flow Blocks</th>
            <th>Flow Minutes</th>
          </tr>
        </thead>
        <tbody>
          {devs.map((row) => (
            <tr key={`${row.team}-${row.dev_id}`}>
              <td>{row.dev_id}</td>
              <td>{row.team}</td>
              <td>{row.total_blocks}</td>
              <td>{row.flow_blocks}</td>
              <td>{Number(row.flow_minutes).toFixed(1)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
