export default function InsightsPanel({ insights }) {
  if (!insights) return null

  return (
    <div>
      {/* Summary */}
      {insights.summary && (
        <div className="card" style={{ marginBottom: 24 }}>
          <div className="card-header"><h3>📋 Analysis Summary</h3></div>
          <div className="card-body"><p style={{ lineHeight: 1.8, color: 'var(--text-dim)', fontSize: 15 }}>{insights.summary}</p></div>
        </div>
      )}

      {/* Key Findings */}
      {insights.key_findings?.length > 0 && (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: 16, marginBottom: 24 }}>
          {insights.key_findings.map((f, i) => (
            <div className="insight-card" key={i}>
              <div className="insight-icon">{f.icon}</div>
              <h4>{f.title}</h4>
              <p>{f.text}</p>
            </div>
          ))}
        </div>
      )}

      <div className="charts-grid">
        {/* Most Promising */}
        <div className="card">
          <div className="card-header"><h3>🌟 Most Promising Research Areas</h3></div>
          <div className="card-body">
            {(insights.most_promising || []).length > 0 ? insights.most_promising.map((p, i) => (
              <div key={i} style={{ padding: '14px 0', borderBottom: '1px solid var(--border)' }}>
                <div style={{ fontWeight: 700, fontSize: 16, marginBottom: 6 }}>{p.topic}</div>
                <div style={{ fontSize: 14, color: 'var(--text-dim)', lineHeight: 1.5 }}>{p.reason}</div>
                <div className="progress-bar" style={{ marginTop: 10 }}>
                  <div className="progress-fill" style={{ width: `${p.score}%` }} />
                </div>
              </div>
            )) : <p style={{ color: 'var(--text-dim)', fontSize: 14 }}>No data available yet — upload a larger dataset for richer insights.</p>}
          </div>
        </div>

        {/* Predicted Hot Topics */}
        <div className="card">
          <div className="card-header"><h3>🔮 Predicted Hot Topics (Next 3 Years)</h3></div>
          <div className="card-body">
            {(insights.predicted_hot_topics || []).length > 0 ? insights.predicted_hot_topics.map((p, i) => (
              <div key={i} style={{ padding: '14px 0', borderBottom: '1px solid var(--border)' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <span style={{ fontWeight: 700, fontSize: 15 }}>{p.topic}</span>
                  <span className="tag purple">{p.predicted_growth}</span>
                </div>
                <div style={{ fontSize: 13, color: 'var(--text-dim)', marginTop: 6 }}>
                  Confidence: {(p.confidence * 100).toFixed(0)}% — {p.rationale}
                </div>
              </div>
            )) : <p style={{ color: 'var(--text-dim)', fontSize: 14 }}>Predictions require temporal data spanning multiple years.</p>}
          </div>
        </div>

        {/* Saturated Topics */}
        <div className="card">
          <div className="card-header"><h3>⚠️ Saturated Topics</h3></div>
          <div className="card-body">
            {(insights.saturated_topics || []).length > 0 ? insights.saturated_topics.map((s, i) => (
              <div key={i} style={{ padding: '12px 0', borderBottom: '1px solid var(--border)', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <span style={{ fontWeight: 600, fontSize: 15 }}>{s.topic}</span>
                <span className="tag red">-{s.decline_rate}%</span>
              </div>
            )) : <p style={{ color: 'var(--text-dim)', fontSize: 14 }}>No saturated topics detected — all trends remain active.</p>}
          </div>
        </div>

        {/* Best Project Domains */}
        <div className="card">
          <div className="card-header"><h3>🎯 Best Final Year Project Domains</h3></div>
          <div className="card-body">
            {(insights.best_project_domains || []).length > 0 ? insights.best_project_domains.map((d, i) => (
              <div key={i} style={{ padding: '14px 0', borderBottom: '1px solid var(--border)' }}>
                <div style={{ fontWeight: 700, fontSize: 15, marginBottom: 6 }}>{d.topic}</div>
                <div style={{ fontSize: 14, color: 'var(--text-dim)', marginBottom: 6, lineHeight: 1.5 }}>{d.reason}</div>
                <div style={{ display: 'flex', gap: 8 }}>
                  <span className="tag">Difficulty: {d.difficulty}</span>
                  <span className="tag green">Impact: {d.impact}</span>
                </div>
              </div>
            )) : <p style={{ color: 'var(--text-dim)', fontSize: 14 }}>Project domain analysis requires category data.</p>}
          </div>
        </div>
      </div>

      {/* Momentum Leaders */}
      {insights.momentum_leaders?.length > 0 && (
        <div className="card" style={{ marginTop: 24 }}>
          <div className="card-header"><h3>🏆 Research Momentum Leaders</h3></div>
          <div className="card-body">
            <table className="data-table">
              <thead><tr><th>Rank</th><th>Topic</th><th>Momentum</th><th>Heat Score</th></tr></thead>
              <tbody>
                {insights.momentum_leaders.map((m, i) => (
                  <tr key={i}>
                    <td style={{ color: 'var(--text-muted)' }}>#{i + 1}</td>
                    <td style={{ fontWeight: 600 }}>{m.topic}</td>
                    <td>{m.momentum > 0 ? '+' : ''}{m.momentum}</td>
                    <td>
                      <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                        <div className="progress-bar" style={{ width: 90 }}>
                          <div className="progress-fill" style={{ width: `${m.heat}%` }} />
                        </div>
                        <span style={{ fontSize: 13, fontWeight: 600 }}>{m.heat}</span>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  )
}
