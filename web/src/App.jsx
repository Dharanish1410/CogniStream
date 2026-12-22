import { useEffect, useMemo, useState } from "react";
import { BarChart, Card, Title, Text } from "@tremor/react";

const API = "http://127.0.0.1:8000";

export default function App() {
  const [day, setDay] = useState("2026-12-22");
  const [teamFilter, setTeamFilter] = useState("ALL");
  const [summary, setSummary] = useState(null);
  const [teams, setTeams] = useState([]);
  const [interruptions, setInterruptions] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    setError("");
    Promise.all([
      fetch(`${API}/summary?day=${day}`).then((r) => {
        if (!r.ok) throw new Error(`Summary HTTP ${r.status}`);
        return r.json();
      }),
      fetch(`${API}/teams?day=${day}`).then((r) => {
        if (!r.ok) throw new Error(`Teams HTTP ${r.status}`);
        return r.json();
      }),
      fetch(`${API}/interruptions?day=${day}`).then((r) => {
        if (!r.ok) throw new Error(`Interruptions HTTP ${r.status}`);
        return r.json();
      }),
    ])
      .then(([s, t, intr]) => {
        setSummary(s);
        setTeams(t.teams || []);
        setInterruptions(intr);
      })
      .catch(() =>
        setError("Unable to reach API — verify FastAPI is running on port 8000.")
      );
  }, [day]);

  const filteredTeams = useMemo(() => {
    if (teamFilter === "ALL") return teams;
    return teams.filter((t) => t.team === teamFilter);
  }, [teams, teamFilter]);

  const filteredInterruptions = useMemo(() => {
    const rows = interruptions?.by_team || [];
    if (teamFilter === "ALL") return rows;
    return rows.filter((r) => r.team === teamFilter);
  }, [interruptions, teamFilter]);

  return (
    <div style={{ fontFamily: "system-ui", maxWidth: 960, margin: "2rem auto", padding: "0 1rem" }}>
      <h1>CogniStream Team Flow &amp; Context-Switching</h1>
      <Text>Non-punitive team view — individual rankings are omitted.</Text>

      <div style={{ display: "flex", gap: 16, marginTop: 16, flexWrap: "wrap" }}>
        <label>
          Date:{" "}
          <input type="date" value={day} onChange={(e) => setDay(e.target.value)} />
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

      {summary && (
        <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 12, margin: "1.5rem 0" }}>
          <Card>
            <Text>Total Blocks</Text>
            <Title>{summary.total_blocks}</Title>
          </Card>
          <Card>
            <Text>90m+ Flow Blocks</Text>
            <Title>{summary.flow_blocks}</Title>
          </Card>
          <Card>
            <Text>Flow Minutes</Text>
            <Title>{Number(summary.flow_minutes).toFixed(1)}</Title>
          </Card>
          <Card>
            <Text>Interruptions (Slack/CI)</Text>
            <Title>{interruptions?.total_interruptions ?? 0}</Title>
          </Card>
        </div>
      )}

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }}>
        <Card>
          <Title>Team Flow Minutes</Title>
          <BarChart
            className="mt-4 h-60"
            data={filteredTeams}
            index="team"
            categories={["flow_minutes"]}
            colors={["emerald"]}
          />
        </Card>

        <Card>
          <Title>Context-Switching Cost (Est. Min)</Title>
          <BarChart
            className="mt-4 h-60"
            data={filteredInterruptions}
            index="team"
            categories={["slack_messages", "ci_alerts", "est_context_switch_minutes"]}
            colors={["amber", "rose", "slate"]}
          />
        </Card>
      </div>
    </div>
  );
}