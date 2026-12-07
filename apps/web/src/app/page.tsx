const rawMode = (process.env.NEXT_PUBLIC_EXECUTION_MODE ?? "paper").trim().toLowerCase();
const executionMode = rawMode === "paper" ? "Paper Mode" : "Restricted (Paper Mode Required)";

export default function HomePage() {
  return (
    <main>
      <h1>SM-EquityAI</h1>
      <p data-testid="execution-mode">
        Execution Mode: <strong>{executionMode}</strong>
      </p>
      <p>Foundation startup smoke route (SEAI-001). Dashboard and PWA are reserved for SEAI-006.</p>
    </main>
  );
}
