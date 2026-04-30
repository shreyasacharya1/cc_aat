import { useState } from 'react'
import { getRecommendations } from '../api'
import { Search, Sparkles } from 'lucide-react'

export default function RecommendationPanel({ sessionId }) {
  const [topic, setTopic] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleSearch = async () => {
    if (!topic.trim()) return
    setLoading(true)
    setError(null)
    try {
      const data = await getRecommendations(topic, sessionId)
      setResult(data)
    } catch (e) {
      setError('Failed to get recommendations')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <div className="reco-input">
        <input placeholder="Enter a research topic (e.g., deep learning, blockchain, IoT)..."
          value={topic} onChange={e => setTopic(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && handleSearch()} />
        <button className="btn btn-primary" onClick={handleSearch} disabled={loading}>
          {loading ? <div className="spinner" style={{ width: 18, height: 18, borderWidth: 2 }} /> : <><Sparkles size={16}/> Analyze</>}
        </button>
      </div>

      {error && <p style={{ color: '#ef4444', marginBottom: 16 }}>{error}</p>}

      {result && (
        <div>
          {/* Score Cards */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: 16, marginBottom: 24 }}>
            <div className="kpi-card">
              <div className="kpi-label">Matched Domain</div>
              <div className="kpi-value" style={{ fontSize: 18 }}>{result.matched_domain}</div>
            </div>
            <div className="kpi-card green">
              <div className="kpi-label">Market Relevance</div>
              <div className="kpi-value">{result.market_relevance}<span style={{ fontSize: 16 }}>/100</span></div>
              <div className="progress-bar" style={{ marginTop: 8 }}>
                <div className="progress-fill" style={{ width: `${result.market_relevance}%` }} />
              </div>
            </div>
            <div className="kpi-card purple">
              <div className="kpi-label">Innovation Potential</div>
              <div className="kpi-value">{result.innovation_potential}<span style={{ fontSize: 16 }}>/100</span></div>
              <div className="progress-bar" style={{ marginTop: 8 }}>
                <div className="progress-fill" style={{ width: `${result.innovation_potential}%`, background: 'linear-gradient(90deg, #8b5cf6, #ec4899)' }} />
              </div>
            </div>
          </div>

          <div className="reco-results">
            {/* Related Topics */}
            <div className="card">
              <div className="card-header"><h3>🔗 Related Topics</h3></div>
              <div className="card-body">
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8 }}>
                  {(result.related_topics || []).map((t, i) => (
                    <span className="tag" key={i} style={{ cursor: 'pointer' }} onClick={() => { setTopic(t); }}>{t}</span>
                  ))}
                </div>
              </div>
            </div>

            {/* Project Ideas */}
            <div className="card">
              <div className="card-header"><h3>💡 Suggested Project Ideas</h3></div>
              <div className="card-body">
                {(result.suggested_projects || []).map((p, i) => (
                  <div key={i} style={{ padding: '10px 0', borderBottom: '1px solid var(--border)', display: 'flex', gap: 10 }}>
                    <span style={{ color: 'var(--accent-blue)', fontWeight: 700 }}>{i + 1}.</span>
                    <span style={{ fontSize: 14 }}>{p}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Research Gaps */}
            {result.research_gaps?.length > 0 && (
              <div className="card">
                <div className="card-header"><h3>🕳️ Research Gaps & Opportunities</h3></div>
                <div className="card-body">
                  {result.research_gaps.map((g, i) => (
                    <div key={i} style={{ padding: '10px 0', borderBottom: '1px solid var(--border)' }}>
                      <div style={{ fontWeight: 600 }}>{g.area}</div>
                      <div style={{ fontSize: 13, color: 'var(--text-secondary)' }}>{g.opportunity}</div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Related Papers */}
            {result.suggested_papers?.length > 0 && (
              <div className="card">
                <div className="card-header"><h3>📄 Related Keywords from Dataset</h3></div>
                <div className="card-body">
                  {result.suggested_papers.map((p, i) => (
                    <div key={i} style={{ display: 'flex', justifyContent: 'space-between', padding: '8px 0', borderBottom: '1px solid var(--border)', fontSize: 14 }}>
                      <span style={{ fontWeight: 500 }}>{p.keyword}</span>
                      <div style={{ display: 'flex', gap: 8 }}>
                        <span className="tag">{p.frequency}x</span>
                        <span style={{ color: 'var(--text-secondary)', fontSize: 12 }}>{p.year_range}</span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      )}

      {!result && !loading && (
        <div className="card" style={{ textAlign: 'center', padding: 60 }}>
          <Search size={48} color="var(--text-secondary)" style={{ marginBottom: 16 }} />
          <h3 style={{ color: 'var(--text-secondary)', fontWeight: 500 }}>Enter a research topic above</h3>
          <p style={{ color: 'var(--text-secondary)', fontSize: 14, marginTop: 8 }}>Get related topics, project ideas, market relevance, and innovation potential</p>
        </div>
      )}
    </div>
  )
}
