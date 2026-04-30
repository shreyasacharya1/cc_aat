import { useState, useMemo } from 'react'

export default function KeywordTable({ keywords, sessionId, initialQuery }) {
  const [query, setQuery] = useState(initialQuery || '')
  const [sortBy, setSortBy] = useState('frequency')
  const [sortDir, setSortDir] = useState('desc')
  const [page, setPage] = useState(0)
  const perPage = 20

  const filtered = useMemo(() => {
    let items = [...(keywords || [])]
    if (query) items = items.filter(k => k.keyword.toLowerCase().includes(query.toLowerCase()))
    items.sort((a, b) => {
      const va = a[sortBy] || 0, vb = b[sortBy] || 0
      return sortDir === 'desc' ? vb - va : va - vb
    })
    return items
  }, [keywords, query, sortBy, sortDir])

  const paged = filtered.slice(page * perPage, (page + 1) * perPage)
  const totalPages = Math.ceil(filtered.length / perPage)

  const toggleSort = (col) => {
    if (sortBy === col) setSortDir(d => d === 'desc' ? 'asc' : 'desc')
    else { setSortBy(col); setSortDir('desc') }
    setPage(0)
  }

  const sortIcon = (col) => sortBy === col ? (sortDir === 'desc' ? ' ▼' : ' ▲') : ''

  return (
    <div className="card">
      <div className="card-header">
        <h3>Keywords ({filtered.length})</h3>
        <div className="search-box" style={{ width: 250 }}>
          <input placeholder="Filter keywords..." value={query} onChange={e => { setQuery(e.target.value); setPage(0) }} />
        </div>
      </div>
      <div className="card-body" style={{ overflowX: 'auto' }}>
        <table className="data-table">
          <thead>
            <tr>
              <th>#</th>
              <th style={{ cursor: 'pointer' }} onClick={() => toggleSort('keyword')}>Keyword{sortIcon('keyword')}</th>
              <th style={{ cursor: 'pointer' }} onClick={() => toggleSort('frequency')}>Frequency{sortIcon('frequency')}</th>
              <th style={{ cursor: 'pointer' }} onClick={() => toggleSort('growth_pct')}>Growth %{sortIcon('growth_pct')}</th>
              <th style={{ cursor: 'pointer' }} onClick={() => toggleSort('tfidf_score')}>TF-IDF{sortIcon('tfidf_score')}</th>
              <th>Years</th>
            </tr>
          </thead>
          <tbody>
            {paged.map((k, i) => (
              <tr key={i}>
                <td style={{ color: 'var(--text-secondary)' }}>{page * perPage + i + 1}</td>
                <td style={{ fontWeight: 600 }}>{k.keyword}</td>
                <td><span className="tag">{k.frequency}</span></td>
                <td>
                  <span className={`tag ${k.growth_pct > 0 ? 'green' : k.growth_pct < 0 ? 'red' : ''}`}>
                    {k.growth_pct > 0 ? '+' : ''}{k.growth_pct}%
                  </span>
                </td>
                <td style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>{k.tfidf_score?.toFixed(4) || '—'}</td>
                <td style={{ fontSize: 12, color: 'var(--text-secondary)' }}>{k.first_year}–{k.last_year}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {totalPages > 1 && (
          <div style={{ display: 'flex', justifyContent: 'center', gap: 8, marginTop: 16 }}>
            <button className="btn btn-sm btn-secondary" disabled={page === 0} onClick={() => setPage(p => p - 1)}>Prev</button>
            <span style={{ padding: '6px 12px', fontSize: 13, color: 'var(--text-secondary)' }}>Page {page + 1} of {totalPages}</span>
            <button className="btn btn-sm btn-secondary" disabled={page >= totalPages - 1} onClick={() => setPage(p => p + 1)}>Next</button>
          </div>
        )}
      </div>
    </div>
  )
}
