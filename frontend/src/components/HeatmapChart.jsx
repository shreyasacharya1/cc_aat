import { useMemo, useState } from 'react'
export default function HeatmapChart({data}){
  const[hc,setHc]=useState(null)
  const{grid,keywords,years}=useMemo(()=>{if(!data?.length)return{grid:[],keywords:[],years:[]};const ks=new Set(),ys=new Set();data.forEach(d=>{ks.add(d.keyword);ys.add(d.year)});const keywords=[...ks].slice(0,15),years=[...ys].sort();const lu={};data.forEach(d=>{lu[`${d.keyword}-${d.year}`]=d.count});const mx=Math.max(...data.map(d=>d.count),1),grid=[];keywords.forEach((kw,ki)=>{years.forEach((yr,yi)=>{const c=lu[`${kw}-${yr}`]||0;grid.push({kw,yr,count:c,intensity:c/mx,ki,yi})})});return{grid,keywords,years}},[data])
  if(!grid.length)return<p style={{color:'var(--text-dim)',textAlign:'center',fontSize:16}}>No heatmap data available</p>
  const cw=64, ch=38

  return<div style={{overflowX:'auto'}}><div style={{display:'inline-block',minWidth:500}}>
    <div style={{display:'flex',marginLeft:140,marginBottom:8}}>
      {years.map(y=><div key={y} style={{width:cw,textAlign:'center',fontSize:13,color:'var(--text-dim)',fontWeight:600}}>{y}</div>)}
    </div>
    {keywords.map((kw,ki)=><div key={ki} style={{display:'flex',alignItems:'center',marginBottom:3}}>
      <div style={{width:135,fontSize:14,textAlign:'right',paddingRight:10,color:'var(--text-dim)',overflow:'hidden',textOverflow:'ellipsis',whiteSpace:'nowrap',fontWeight:500}} title={kw}>{kw}</div>
      {years.map((yr,yi)=>{
        const cell=grid.find(g=>g.ki===ki&&g.yi===yi),int=cell?.intensity||0,h=hc===`${ki}-${yi}`
        const bg=int===0?'rgba(255,255,255,.02)':`rgba(124,92,255,${.1+int*.85})`
        return<div key={yi} title={`${kw} (${yr}): ${cell?.count||0}`} onMouseEnter={()=>setHc(`${ki}-${yi}`)} onMouseLeave={()=>setHc(null)}
          style={{width:cw-3,height:ch,background:bg,borderRadius:5,margin:1.5,display:'flex',alignItems:'center',justifyContent:'center',
            fontSize:13,color:int>.4?'#fff':'var(--text-muted)',fontWeight:int>.5?700:500,
            transition:'all .15s',transform:h?'scale(1.1)':'scale(1)',
            boxShadow:h?'0 0 14px rgba(124,92,255,.3)':'none',zIndex:h?5:1,position:'relative',cursor:'default'}}
        >{cell?.count||''}</div>
      })}
    </div>)}
  </div></div>
}
