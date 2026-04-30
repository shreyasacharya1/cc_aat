import { useCallback, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useDropzone } from 'react-dropzone'
import { uploadDataset, loadSampleDataset } from '../api'
import { Upload, Zap, TrendingUp, Brain, Search, BarChart3, Network, Sparkles, ArrowRight } from 'lucide-react'

const FEATURES = [
  { icon: <Brain size={18}/>, title: 'NLP Analysis Engine', desc: 'Keyword extraction, TF-IDF ranking, topic clustering, and co-occurrence mapping.' },
  { icon: <TrendingUp size={18}/>, title: 'Trend Intelligence', desc: 'Growth rates, heat scores, and momentum across hundreds of research topics.' },
  { icon: <BarChart3 size={18}/>, title: 'Visual Analytics', desc: 'Line charts, heatmaps, word clouds, and network graphs — beautifully rendered.' },
  { icon: <Sparkles size={18}/>, title: 'AI Predictions', desc: 'Forecast hot topics, identify research gaps, and find best project domains.' },
  { icon: <Search size={18}/>, title: 'Deep Search', desc: 'Filter by year, category, growth rate. Sort by frequency, TF-IDF, or recency.' },
  { icon: <Network size={18}/>, title: 'Recommendations', desc: 'Get related topics, project ideas, market relevance, and innovation scores.' },
]

export default function LandingPage({ setAnalysisData, setSessionId, setLoading, loading }) {
  const navigate = useNavigate()
  const [error, setError] = useState(null)

  const onDrop = useCallback(async (files) => {
    if (!files.length) return
    setLoading(true); setError(null)
    try { const r = await uploadDataset(files[0]); setAnalysisData(r.analysis); setSessionId(r.session_id); navigate('/dashboard') }
    catch (e) { setError(e.message || 'Upload failed.') }
    finally { setLoading(false) }
  }, [navigate, setAnalysisData, setSessionId, setLoading])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({ onDrop, accept: { 'text/csv': ['.csv'], 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx'] }, maxFiles: 1 })

  const handleSample = async () => {
    setLoading(true); setError(null)
    try { const r = await loadSampleDataset(); setAnalysisData(r.analysis); setSessionId(r.session_id); navigate('/dashboard') }
    catch (e) { setError(e.message || 'Failed to load sample.') } finally { setLoading(false) }
  }

  return (
    <div className="landing">
      {loading && <div className="loading-overlay"><div className="spinner"/><p className="loading-text">Analyzing research papers...</p></div>}
      <section className="hero">
        <div className="hero-aurora"><div className="blob blob-1"/><div className="blob blob-2"/><div className="blob blob-3"/></div>
        <div className="hero-grid"/>
        <div className="hero-left">
          <div className="hero-badge"><span className="dot"/> Research Intelligence Platform</div>
          <h1>Map the future<br/>of <span className="grad-text">academic research</span></h1>
          <p className="sub">Upload any research paper dataset. Our NLP engine extracts keywords, tracks trends, and predicts what's next — in seconds.</p>
          <div className="hero-actions">
            <button className="btn btn-primary" onClick={handleSample} id="sample-btn"><Zap size={16}/> Try with sample data</button>
            <button className="btn btn-secondary" onClick={() => document.getElementById('upload-section')?.scrollIntoView({ behavior:'smooth' })} id="upload-cta"><Upload size={16}/> Upload dataset <ArrowRight size={13}/></button>
          </div>
          <div className="social-proof">
            <div className="proof-item"><div className="num">578</div><div className="label">Papers in demo</div></div>
            <div className="proof-item"><div className="num">200+</div><div className="label">Keywords found</div></div>
            <div className="proof-item"><div className="num">&lt;3s</div><div className="label">Analysis time</div></div>
          </div>
        </div>
        <div className="hero-right">
          <div className="hero-visual">
            <div className="hero-preview">
              <div style={{ marginBottom:16 }}>
                <div style={{ fontSize:11, color:'var(--text-muted)', marginBottom:8, textTransform:'uppercase', letterSpacing:'1px', fontWeight:600 }}>Keyword Growth</div>
                <svg viewBox="0 0 300 80" style={{ width:'100%', height:80 }}>
                  <defs><linearGradient id="hg" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#7C5CFF" stopOpacity=".3"/><stop offset="100%" stopColor="#7C5CFF" stopOpacity="0"/></linearGradient></defs>
                  <path d="M0,70 C30,65 60,50 90,45 C120,40 150,55 180,35 C210,20 240,25 270,15 L300,10 L300,80 L0,80 Z" fill="url(#hg)"/>
                  <path d="M0,70 C30,65 60,50 90,45 C120,40 150,55 180,35 C210,20 240,25 270,15 L300,10" fill="none" stroke="#7C5CFF" strokeWidth="2" strokeLinecap="round"/>
                  <circle cx="270" cy="15" r="4" fill="#070B14" stroke="#7C5CFF" strokeWidth="2"/>
                </svg>
              </div>
              <div style={{ display:'grid', gridTemplateColumns:'1fr 1fr 1fr', gap:10 }}>
                {[{l:'Papers',v:'578',c:'var(--text)'},{l:'Keywords',v:'200',c:'var(--primary)'},{l:'Categories',v:'10',c:'var(--secondary)'}].map((k,i)=>(
                  <div key={i} style={{ background:'rgba(255,255,255,.03)', borderRadius:10, padding:'12px 14px', border:'1px solid var(--border)' }}>
                    <div style={{ fontSize:9, color:'var(--text-muted)', textTransform:'uppercase', letterSpacing:'.8px', marginBottom:4, fontWeight:600 }}>{k.l}</div>
                    <div style={{ fontSize:18, fontWeight:800, fontFamily:'var(--mono)', color:k.c, letterSpacing:'-1px' }}>{k.v}</div>
                  </div>
                ))}
              </div>
            </div>
            <div className="float-card float-card-1"><div className="fc-label">Growth Rate</div><div className="fc-value up">+127%</div></div>
            <div className="float-card float-card-2"><div className="fc-label">AI Score</div><div className="fc-value primary">94</div></div>
          </div>
        </div>
      </section>

      <section id="upload-section" style={{ padding:'80px 24px', maxWidth:680, margin:'0 auto' }}>
        <div {...getRootProps()} className={`upload-zone ${isDragActive ? 'active' : ''}`}>
          <input {...getInputProps()} id="file-upload"/>
          <div className="icon">📄</div><h3>Drop your dataset here</h3>
          <p>CSV or Excel • Columns: title, abstract, year, category</p>
          <p style={{ marginTop:12, color:'var(--primary)', fontWeight:600, fontSize:12 }}>or click to browse</p>
        </div>
        {error && <p style={{ color:'var(--red)', marginTop:14, textAlign:'center', fontSize:13 }}>{error}</p>}
      </section>

      <section className="features-section">
        <div className="section-label">Capabilities</div>
        <div className="section-title">Everything you need to<br/>understand research trends</div>
        <p className="section-desc">From raw data to actionable insights. One platform, zero manual work.</p>
        <div className="features-grid">
          {FEATURES.map((f, i) => (<div className={`feature-card anim d${i+1}`} key={i}><div className="feature-icon">{f.icon}</div><h3>{f.title}</h3><p>{f.desc}</p></div>))}
        </div>
      </section>

      <section className="why-section">
        <h2>Built for people who move research forward</h2>
        {[{t:'Students & Researchers',d:'Find trending thesis topics instantly. Skip weeks of manual literature review.'},{t:'Professors & Advisors',d:'Track field evolution. Guide students with data-backed research directions.'},{t:'Innovation Teams',d:'Discover emerging tech before it peaks. Align R&D with academic momentum.'},{t:'Policy & Funding Bodies',d:'See where funding grows, identify gaps, make evidence-based decisions.'}].map((u,i)=>(
          <div className="use-case" key={i}><h4>{u.t}</h4><p>{u.d}</p></div>
        ))}
      </section>

      <section className="demo-flow">
        <div className="card"><div className="card-header"><h3>Quick demo flow — 2 minutes</h3></div><div className="card-body">
          <ol style={{ paddingLeft:18, lineHeight:2.2, color:'var(--text-dim)', fontSize:13 }}>
            <li><strong style={{ color:'var(--text)' }}>Load</strong> — Click "Try with sample data"</li>
            <li><strong style={{ color:'var(--text)' }}>KPIs</strong> — Papers, keywords, categories at a glance</li>
            <li><strong style={{ color:'var(--text)' }}>Trends</strong> — Heat scores, growth rates, emerging topics</li>
            <li><strong style={{ color:'var(--text)' }}>Charts</strong> — Line, bar, word cloud, heatmap, network</li>
            <li><strong style={{ color:'var(--text)' }}>AI</strong> — Predicted hot topics, best project domains</li>
            <li><strong style={{ color:'var(--text)' }}>Recommend</strong> — Type "deep learning" for related ideas</li>
          </ol>
        </div></div>
      </section>
      <footer className="landing-footer">ResearchLens · Research Trend Intelligence</footer>
    </div>
  )
}
