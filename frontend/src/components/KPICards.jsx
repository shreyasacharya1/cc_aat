import { useEffect, useState, useRef } from 'react'
import { FileText, Hash, Layers, Flame, Sparkles } from 'lucide-react'

function Counter({value,duration=1200}){const[n,setN]=useState(0),ref=useRef();useEffect(()=>{const end=typeof value==='number'?value:parseInt(value)||0,start=Date.now(),tick=()=>{const p=Math.min((Date.now()-start)/duration,1);setN(Math.round(end*(1-Math.pow(1-p,4))));if(p<1)ref.current=requestAnimationFrame(tick)};ref.current=requestAnimationFrame(tick);return()=>cancelAnimationFrame(ref.current)},[value,duration]);return<span className="counter">{n.toLocaleString()}</span>}

export default function KPICards({summary,trends}){
  if(!summary)return null
  const top=trends?.fastest_growing?.[0],ec=trends?.emerging?.length||0
  const items=[
    {label:'Total Papers',value:<Counter value={summary.total_papers}/>,sub:`${summary.analyzed_papers} analyzed`,cls:'',icon:<FileText size={14}/>},
    {label:'Keywords',value:<Counter value={summary.total_keywords_extracted}/>,sub:'Unique terms',cls:'green',icon:<Hash size={14}/>},
    {label:'Categories',value:<Counter value={summary.unique_categories}/>,sub:`${summary.year_range?.[0]}–${summary.year_range?.[1]}`,cls:'purple',icon:<Layers size={14}/>},
    {label:'Fastest Growing',value:<span style={{fontSize:16,fontWeight:700}}>{top?.keyword||'—'}</span>,sub:top?`+${top.growth_rate}% growth`:'',cls:'orange',icon:<Flame size={14}/>},
    {label:'Emerging',value:<Counter value={ec}/>,sub:'New in 2 years',cls:'',icon:<Sparkles size={14}/>},
  ]
  return<div className="kpi-grid">{items.map((k,i)=><div className={`kpi-card ${k.cls} anim d${i+1}`} key={i}><div className="kpi-label"><span style={{opacity:.5}}>{k.icon}</span>{k.label}</div><div className="kpi-value">{k.value}</div><div className="kpi-sub">{k.sub}</div></div>)}</div>
}
