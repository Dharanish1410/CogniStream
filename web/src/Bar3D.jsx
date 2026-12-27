export default function Bar3D({ data, index, category, color = "#3b82f6" }) {
  const max = Math.max(1, ...data.map((d) => Number(d[category])));
  const slot = 360 / Math.max(1, data.length);
  const w = Math.min(80, slot * 0.6);
  const depth = 18;

  return (
    <svg viewBox="0 0 400 260" width="100%">
      <line x1="20" y1="220" x2="390" y2="220" stroke="#d1d5db" />
      {data.map((d, i) => {
        const h = (Number(d[category]) / max) * 170;
        const x = 20 + i * slot + (slot - w - depth) / 2;
        const y = 220 - h;
        return (
          <g key={d[index]}>
            <rect x={x} y={y} width={w} height={h} fill={color} />
            <polygon fill={color} style={{ filter: "brightness(1.35)" }}
              points={`${x},${y} ${x + depth},${y - depth} ${x + w + depth},${y - depth} ${x + w},${y}`} />
            <polygon fill={color} style={{ filter: "brightness(0.65)" }}
              points={`${x + w},${y} ${x + w + depth},${y - depth} ${x + w + depth},${220 - depth} ${x + w},220`} />
            <text x={x + w / 2 + depth / 2} y={y - depth - 6} textAnchor="middle" fontSize="14">
              {d[category]}
            </text>
            <text x={x + w / 2} y="242" textAnchor="middle" fontSize="14">{d[index]}</text>
          </g>
        );
      })}
    </svg>
  );
}