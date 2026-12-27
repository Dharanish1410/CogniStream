import { useEffect, useState } from "react";
import { Card, Title, Text } from "@tremor/react";
import Bar3D from "./Bar3D";

const API = "http://127.0.0.1:8000";

const get = (path) =>
  fetch(`${API}${path}`).then((r) => {
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    return r.json();
  });

export default function App() {
  const [day, setDay] = useState("2026-12-22");
  const [teamFilter, setTeamFilter] = useState("ALL");
  const [teams, setTeams] = useState([]);
  const [interruptions, setInterruptions] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    Promise.all([get(`/teams?day=${day}`), get(`/interruptions?day=${day}`)])
      .then(([t, i]) => {
        setTeams(t.teams || []);
        setInterruptions(i.by_team || []);
      })
      .catch(() => {
        setTeams([]);
        setInterruptions([]);
        setError("Unable to reach API. Verify FastAPI is running on port 8000.");
      });
  }, [day]);

  const match = (r) => teamFilter === "ALL" || r.team === teamFilter;
  const shownTeams = teams.filter(match);
  const shownInterruptions = interruptions.filter(match);
  const sum = (rows, key) => rows.reduce((n, r) => n + Number(r[key] || 0), 0);

  const cards = [
    ["Total Blocks", sum(shownTeams, "total_blocks")],
    ["90m+ Flow Blocks", sum(shownTeams, "flow_blocks")],
    ["Flow Minutes", sum(shownTeams, "flow_minutes").toFixed(1)],
    ["Interruptions (Slack/CI)", sum(shownInterruptions, "total_interruptions")],
  ];

  return (
    <div style={{ maxWidth: 960, margin: "2rem auto", padding: "0 1rem" }}>
      <h1 className="text-2xl font-semibold">CogniStream Team Flow &amp; Context-Switching</h1>
      <Text>Non-punitive team view. Individual rankings are omitted.</Text>

      <div style={{ display: "flex", gap: 16, marginTop: 16 }}>
        <label>
          Date: <input type="date" value={day} onChange={(e) => { setError(""); setDay(e.target.value); }} />
        </label>
        <label>
          Team:{" "}
          <select value={teamFilter} onChange={(e) => setTeamFilter(e.target.value)}>
            <option value="ALL">All Teams</option>
            <option value="Team A">Team A</option>
            <option value="Team B">Team B</option>
          </select>
        </label>
      </div>

      {error && <p style={{ color: "crimson" }}>{error}</p>}

      <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 12, margin: "1.5rem 0" }}>
        {cards.map(([label, value]) => (
          <Card key={label}>
            <Text>{label}</Text>
            <Title>{value}</Title>
          </Card>
        ))}
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }}>
        <Card>
          <Title>Team Flow Minutes</Title>
          <Bar3D data={shownTeams} index="team" category="flow_minutes" color="#10b981" />
        </Card>
        <Card>
          <Title>Context-Switching Cost (Est. Min)</Title>
          <Bar3D data={shownInterruptions} index="team" category="est_context_switch_minutes" color="#f59e0b" />
          <Text>Estimate: 15 minutes per interruption.</Text>
        </Card>
      </div>
    </div>
  );
}
