import { useMemo } from 'react'
const C=['#7C5CFF','#3BA3FF','#34D399','#F472B6','#FBBF24','#9C7BFF','#F87171','#60A5FA','#A78BFA','#FB923C']
export default function WordCloud({words}){
  const items=useMemo(()=>{if(!words?.length)return[];const s=[...words].sort((a,b)=>b.value-a.value).slice(0,55),max=s[0]?.value||1,min=s[s.length-1]?.value||1;return s.map((w,i)=>{const r=max===min?.5:(w.value-min)/(max-min);return{...w,size:13+r*36,color:C[i%C.length],opacity:.45+r*.55}})},[words])
  if(!items.length)return<p style={{color:'var(--text-dim)',textAlign:'center'}}>No data</p>
  return<div className="word-cloud-container">{items.map((w,i)=><span key={i} title={`${w.text}: ${w.value}`} style={{fontSize:w.size,color:w.color,opacity:w.opacity,fontWeight:w.size>30?800:w.size>20?600:400,padding:'2px 5px',cursor:'default',display:'inline-block',transition:'all .3s cubic-bezier(.34,1.56,.64,1)',borderRadius:4,letterSpacing:w.size>28?'-.5px':'0'}} onMouseEnter={e=>{e.target.style.transform='scale(1.2)';e.target.style.background='rgba(124,92,255,.08)';e.target.style.opacity='1'}} onMouseLeave={e=>{e.target.style.transform='scale(1)';e.target.style.background='transparent';e.target.style.opacity=w.opacity}}>{w.text}</span>)}</div>
}
