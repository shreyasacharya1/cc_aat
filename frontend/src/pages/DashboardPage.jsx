import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { useDropzone } from 'react-dropzone'
import { uploadDataset, loadSampleDataset } from '../api'
import { LayoutDashboard, TrendingUp, Brain, Search, Lightbulb, Upload, Menu, X, Home } from 'lucide-react'
import KPICards from '../components/KPICards'
import TrendCharts from '../components/TrendCharts'
import WordCloud from '../components/WordCloud'
import NetworkGraph from '../components/NetworkGraph'
import InsightsPanel from '../components/InsightsPanel'
import KeywordTable from '../components/KeywordTable'
import RecommendationPanel from '../components/RecommendationPanel'
import HeatmapChart from '../components/HeatmapChart'

const NAV=[
  {id:'overview',label:'Overview',icon:<LayoutDashboard size={17}/>},
  {id:'trends',label:'Trends',icon:<TrendingUp size={17}/>},
  {id:'insights',label:'AI Insights',icon:<Brain size={17}/>},
  {id:'keywords',label:'Keywords',icon:<Search size={17}/>},
  {id:'recommend',label:'Recommend',icon:<Lightbulb size={17}/>},
]

export default function DashboardPage({data,sessionId,setAnalysisData,setSessionId,loading,setLoading}){
  const nav=useNavigate(),[tab,setTab]=useState('overview'),[sb,setSb]=useState(false),[q,setQ]=useState(''),[error,setError]=useState(null)
  const onDrop=async f=>{if(!f.length)return;setLoading(true);setError(null);try{const r=await uploadDataset(f[0]);setAnalysisData(r.analysis);setSessionId(r.session_id)}catch(e){setError(e.message||'Upload failed')}finally{setLoading(false)}}
  const{getRootProps,getInputProps}=useDropzone({onDrop,accept:{'text/csv':['.csv'],'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet':['.xlsx']},maxFiles:1})
  useEffect(()=>{if(!data&&!loading){setLoading(true);loadSampleDataset().then(r=>{setAnalysisData(r.analysis);setSessionId(r.session_id)}).catch(()=>nav('/')).finally(()=>setLoading(false))}},[data,loading,nav,setAnalysisData,setLoading,setSessionId])
  if(loading)return<div className="loading-overlay"><div className="spinner"/><p className="loading-text">Running NLP pipeline...</p></div>
  if(!data)return null
  return(
    <div className="app-layout">
      <aside className={`sidebar ${sb?'open':''}`}>
        <div className="sidebar-logo">
          <div className="logo-mark"><svg width="18" height="18" viewBox="0 0 32 32" fill="none"><path d="M10 16a6 6 0 1112 0" stroke="white" strokeWidth="2.5" fill="none" strokeLinecap="round"/><circle cx="16" cy="12" r="2" fill="white"/></svg></div>
          <div><h2>ResearchLens</h2><span>Trend Intelligence</span></div>
        </div>
        <nav className="sidebar-nav">
          <div className="nav-section">Analysis</div>
          {NAV.map(n=><div key={n.id} className={`nav-item ${tab===n.id?'active':''}`} onClick={()=>{setTab(n.id);setSb(false)}}>{n.icon}{n.label}</div>)}
          <div className="nav-section">Data</div>
          <div {...getRootProps()} className="nav-item"><input {...getInputProps()}/><Upload size={17}/>New dataset</div>
          <div className="nav-item" onClick={()=>nav('/')}><Home size={17}/>Home</div>
        </nav>
        <div className="sidebar-footer"><div className="status">Connected</div>{data.summary?.total_papers} papers · {data.summary?.total_keywords_extracted} keywords</div>
      </aside>
      <main className="main-content">
        <header className="top-bar">
          <div style={{display:'flex',alignItems:'center',gap:12}}>
            <button className="btn-icon mobile-toggle" onClick={()=>setSb(!sb)}>{sb?<X size={16}/>:<Menu size={16}/>}</button>
            <div className="search-box"><Search size={14} color="var(--text-muted)"/><input placeholder="Search keywords..." value={q} onChange={e=>setQ(e.target.value)} onKeyDown={e=>{if(e.key==='Enter')setTab('keywords')}}/></div>
          </div>
          <div className="top-bar-actions"><div className="tag" style={{background:'rgba(52,211,153,.08)',color:'var(--green)'}}>{data.summary?.year_range?.[0]}–{data.summary?.year_range?.[1]}</div></div>
        </header>
        <div className="page">
          {error&&<div className="tag red" style={{marginBottom:16}}>{error}</div>}
          {tab==='overview'&&<Overview data={data}/>}
          {tab==='trends'&&<Trends data={data}/>}
          {tab==='insights'&&<Insights data={data}/>}
          {tab==='keywords'&&<Keywords data={data} sid={sessionId} q={q}/>}
          {tab==='recommend'&&<Recommend sid={sessionId}/>}
        </div>
      </main>
    </div>
  )
}

function Overview({data}){return<>
  <div className="page-header"><h1>Overview</h1><p>Comprehensive analysis across {data.summary?.total_papers} papers and {data.summary?.unique_categories} categories</p></div>
  <KPICards summary={data.summary} trends={data.trends}/>
  <div className="bento">
    <div className="card anim d1"><div className="card-header"><h3>Keyword Growth Over Time</h3></div><div className="card-body"><TrendCharts data={data} type="line"/></div></div>
    <div className="card anim d2"><div className="card-header"><h3>Top Keywords</h3></div><div className="card-body"><TrendCharts data={data} type="bar"/></div></div>
  </div>
  <div className="bento" style={{gridTemplateColumns:'.85fr 1.15fr'}}>
    <div className="card anim d3"><div className="card-header"><h3>Word Cloud</h3></div><div className="card-body"><WordCloud words={data.word_cloud}/></div></div>
    <div className="card anim d4"><div className="card-header"><h3>Category Distribution</h3></div><div className="card-body"><TrendCharts data={data} type="pie"/></div></div>
  </div>
</>}

function Trends({data}){
  const maxGrowth = Math.max(...(data.trends?.fastest_growing||[]).map(t=>t.growth_rate), 1)
  return<>
  <div className="page-header"><h1>Trends</h1><p>Growth analysis, heat scores, and emerging research directions</p></div>
  <KPICards summary={data.summary} trends={data.trends}/>
  <div className="bento">
    <div className="card anim d1"><div className="card-header"><h3>Papers Published Per Year</h3></div><div className="card-body"><TrendCharts data={data} type="area"/></div></div>
    <div className="card anim d2"><div className="card-header"><h3>Heat Scores</h3></div><div className="card-body"><TrendCharts data={data} type="heat"/></div></div>
  </div>
  {/* Full-width Topic Network */}
  <div className="card anim d3" style={{marginBottom:24}}>
    <div className="card-header"><h3>Topic Network</h3></div>
    <div className="card-body" style={{minHeight:500}}><NetworkGraph network={data.network}/></div>
  </div>
  {/* Full-width Keyword Heatmap */}
  <div className="card anim d4" style={{marginBottom:24}}>
    <div className="card-header"><h3>Keyword Heatmap</h3></div>
    <div className="card-body"><HeatmapChart data={data.heatmap}/></div>
  </div>
  <div className="bento-equal">
    <div className="card anim d5"><div className="card-header"><h3>🚀 Fastest Growing</h3></div><div className="card-body">
      {data.trends?.fastest_growing?.slice(0,10).map((t,i)=><div key={i} style={{padding:'14px 0',borderBottom:'1px solid var(--border)'}}>
        <div style={{display:'flex',justifyContent:'space-between',alignItems:'center',marginBottom:8}}>
          <span style={{fontWeight:700,fontSize:16}}>{t.keyword}</span>
          <span className="tag green" style={{fontSize:14,padding:'5px 14px'}}>+{t.growth_rate}%</span>
        </div>
        <div className="progress-bar"><div className="progress-fill" style={{width:`${Math.min(100,(t.growth_rate/maxGrowth)*100)}%`}}/></div>
      </div>)}
    </div></div>
    <div className="card anim d6"><div className="card-header"><h3>📉 Declining</h3></div><div className="card-body">
      {data.trends?.declining?.slice(0,10).map((t,i)=><div key={i} style={{padding:'14px 0',borderBottom:'1px solid var(--border)'}}>
        <div style={{display:'flex',justifyContent:'space-between',alignItems:'center',marginBottom:8}}>
          <span style={{fontWeight:700,fontSize:16}}>{t.keyword}</span>
          <span className="tag red" style={{fontSize:14,padding:'5px 14px'}}>{t.growth_rate}%</span>
        </div>
        <div className="progress-bar"><div className="progress-fill" style={{width:`${Math.min(100,Math.abs(t.growth_rate)/maxGrowth*100)}%`,background:'linear-gradient(90deg,#F87171,#F472B6)'}}/></div>
      </div>)}
    </div></div>
  </div>
</>}

function Insights({data}){return<><div className="page-header"><h1>AI Insights</h1><p>Predictions and analysis powered by NLP</p></div><InsightsPanel insights={data.insights}/></>}
function Keywords({data,sid,q}){return<><div className="page-header"><h1>Keywords</h1><p>Search, filter, and explore all extracted keywords</p></div><KeywordTable keywords={data.keywords} sessionId={sid} initialQuery={q}/></>}
function Recommend({sid}){return<><div className="page-header"><h1>Recommendations</h1><p>Enter a topic to get AI-powered suggestions</p></div><RecommendationPanel sessionId={sid}/></>}
