import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "./api";

export function DeskPage() {
  const [desk, setDesk] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    api("/api/desk/").then(setDesk).catch((err) => setError(err.message));
  }, []);
  if (error) return <p className="alert" role="alert">{error}</p>;
  if (!desk) return <p>Adding up the desk…</p>;
  const counts = desk.counts || {};
  return (
    <div className="stack">
      <div className="spread">
        <div>
          <h1>{titleFor(desk.role)}</h1>
          <p className="quiet">{desk.business_name}. Figures are counted from tenders, bids and work orders in this database.</p>
        </div>
        <Link className="btn" to={desk.role === "supplier" ? "/bids" : "/tenders"}>
          {desk.role === "supplier" ? "My bids" : "Tenders"}
        </Link>
      </div>
      <dl className="figures">
        {figureList(desk.role, counts).map(([label, value]) => (
          <div key={label}>
            <dt>{label}</dt>
            <dd>{value}</dd>
          </div>
        ))}
      </dl>
      <div className="desk-grid">
        <section className="paper">
          <h2>Bids by month</h2>
          <Bars rows={desk.months || []} />
        </section>
        <section className="paper">
          <h2>{desk.role === "supplier" ? "How you bid" : "Bid channels"}</h2>
          <Bars rows={desk.channels || []} />
        </section>
      </div>
      {desk.supplier && (
        <section className="paper">
          <h2>Selling side</h2>
          <dl className="figures compact">
            {figureList("supplier", desk.supplier.counts || {}).map(([label, value]) => (
              <div key={label}>
                <dt>{label}</dt>
                <dd>{value}</dd>
              </div>
            ))}
          </dl>
        </section>
      )}
      <section className="paper">
        <h2>Recent</h2>
        {(desk.recent || []).length === 0 && (
          <div className="empty">
            <h2>Nothing to chart yet</h2>
            <p>Post a tender or place a sealed bid. The counts above stay at zero until a row exists.</p>
          </div>
        )}
        {(desk.recent || []).length > 0 && (
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Tender</th>
                  <th>Status</th>
                  <th>Bids</th>
                </tr>
              </thead>
              <tbody>
                {desk.recent.map((row) => (
                  <tr key={row.code}>
                    <td>
                      <strong>{row.code}</strong>
                      <div className="quiet">{row.title}</div>
                    </td>
                    <td>{row.sealed ? "Sealed" : row.status}</td>
                    <td>{row.bids ?? (row.sealed ? "Hidden" : taka(row.amount_bdt))}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}

function titleFor(role) {
  if (role === "admin") return "Admin desk";
  if (role === "supplier") return "Supplier desk";
  if (role === "both") return "Buyer desk";
  return "Buyer desk";
}

function figureList(role, counts) {
  if (role === "admin") {
    return [
      ["Businesses", counts.businesses ?? 0],
      ["Open sealed bids", counts.sealed_bids ?? 0],
      ["Awarded spend", taka(counts.spend_bdt)],
      ["SMS sent", counts.sms ?? 0],
      ["Paid plans", counts.plans ?? 0],
    ];
  }
  if (role === "supplier") {
    return [
      ["Bids", counts.bids ?? 0],
      ["Wins", counts.wins ?? 0],
      ["Win rate", `${counts.win_rate ?? 0}%`],
      ["Still sealed", counts.open_bids ?? 0],
      ["Won", taka(counts.won_bdt)],
    ];
  }
  return [
    ["Tenders", counts.tenders ?? 0],
    ["Open", counts.open ?? 0],
    ["Sealed bids", counts.sealed_bids ?? 0],
    ["Awarded", counts.awarded ?? 0],
    ["Spend", taka(counts.spend_bdt)],
  ];
}

function taka(value) {
  const number = Number(value || 0);
  return `৳${new Intl.NumberFormat("en-BD").format(number)}`;
}

function Bars({ rows }) {
  if (!rows.length) {
    return <p className="quiet">No bids in the last six months. The first sealed bid draws this chart.</p>;
  }
  const max = Math.max(1, ...rows.map((row) => row.bids || 0));
  const width = 360;
  const height = rows.length * 32 + 8;
  return (
    <svg className="chart" role="img" aria-label="Bar chart" viewBox={`0 0 ${width} ${height}`}>
      {rows.map((row, index) => {
        const bar = Math.max(2, ((row.bids || 0) / max) * 200);
        const y = 8 + index * 32;
        return (
          <g key={`${row.label}-${index}`}>
            <text x="0" y={y + 14} className="chart-label">{row.label}</text>
            <rect x="92" y={y} width={bar} height="18" rx="2" className="chart-bar" />
            <text x={100 + bar} y={y + 14} className="chart-value">{row.bids}</text>
          </g>
        );
      })}
    </svg>
  );
}
