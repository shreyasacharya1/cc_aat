import { useMemo, useState } from 'react'
const C=['#7C5CFF','#3BA3FF','#34D399','#F472B6','#FBBF24','#9C7BFF','#F87171','#60A5FA']
export default function NetworkGraph({network}){
  const[hov,setHov]=useState(null)
  const layout=useMemo(()=>{
    if(!network?.nodes?.length)return{nodes:[],edges:[]}
    const nodes=network.nodes.map((n,i)=>{
      const a=(2*Math.PI*i)/network.nodes.length,r=34
      return{...n,x:50+r*Math.cos(a)+(Math.random()-.5)*5,y:50+r*Math.sin(a)+(Math.random()-.5)*5,color:C[i%C.length]}
    })
    const map={};nodes.forEach(n=>{map[n.id]=n})
    const edges=(network.edges||[]).filter(e=>map[e.source]&&map[e.target]).map(e=>({...e,x1:map[e.source].x,y1:map[e.source].y,x2:map[e.target].x,y2:map[e.target].y}))
    return{nodes,edges}
  },[network])
  if(!layout.nodes.length)return<p style={{color:'var(--text-dim)',textAlign:'center',fontSize:16}}>No network data available</p>
  const mw=Math.max(...layout.edges.map(e=>e.weight),1)
  return(
    <div style={{position:'relative',width:'100%',height:500}}>
      <svg viewBox="0 0 100 100" style={{position:'absolute',inset:0,width:'100%',height:'100%'}}>
        <defs>{layout.nodes.map((n,i)=><radialGradient key={i} id={`ng${i}`}><stop offset="0%" stopColor={n.color} stopOpacity=".4"/><stop offset="100%" stopColor={n.color} stopOpacity="0"/></radialGradient>)}</defs>
        {layout.edges.map((e,i)=>{const h=hov&&(e.source===hov||e.target===hov);return<line key={i} x1={e.x1} y1={e.y1} x2={e.x2} y2={e.y2} stroke={h?'rgba(124,92,255,.5)':'rgba(124,92,255,.12)'} strokeWidth={h?.6:.15+(e.weight/mw)*.4} style={{transition:'all .3s'}}/>})}
        {layout.nodes.map((n,i)=>{
          const r=Math.max(2.5,(n.size/50)*4.5)
          const h=hov===n.id
          return<g key={i} style={{cursor:'pointer'}} onMouseEnter={()=>setHov(n.id)} onMouseLeave={()=>setHov(null)}>
            <circle cx={n.x} cy={n.y} r={r*3.5} fill={`url(#ng${i})`} opacity={h?.8:.3}/>
            <circle cx={n.x} cy={n.y} r={h?r*1.5:r} fill={n.color} style={{transition:'all .3s cubic-bezier(.34,1.56,.64,1)',filter:h?`drop-shadow(0 0 5px ${n.color})`:'none'}}/>
            <text x={n.x} y={n.y+r+3.2} textAnchor="middle" fill={h?'#eee':'#888'} fontSize="2.4" fontFamily="Inter" fontWeight={h?700:500} style={{transition:'all .3s'}}>{n.label}</text>
          </g>
        })}
      </svg>
    </div>
  )
}
