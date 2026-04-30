import { LineChart,Line,BarChart,Bar,PieChart,Pie,Cell,AreaChart,Area,XAxis,YAxis,Tooltip,ResponsiveContainer,Legend } from 'recharts'
const C=['#7C5CFF','#3BA3FF','#34D399','#F472B6','#FBBF24','#9C7BFF','#F87171','#60A5FA','#A78BFA','#FB923C','#2DD4BF','#818CF8','#4ADE80','#F59E0B','#EC4899']

function Tip({active,payload,label}){
  if(!active||!payload?.length)return null
  return<div style={{background:'rgba(13,17,23,.92)',backdropFilter:'blur(20px)',border:'1px solid rgba(255,255,255,.08)',borderRadius:12,padding:'12px 16px',boxShadow:'0 12px 40px rgba(0,0,0,.5)',minWidth:130}}>
    {label&&<div style={{fontSize:10,color:'rgba(255,255,255,.35)',fontWeight:600,marginBottom:7,letterSpacing:'.6px',textTransform:'uppercase'}}>{label}</div>}
    {payload.map((p,i)=><div key={i} style={{display:'flex',alignItems:'center',justifyContent:'space-between',gap:14,padding:'2px 0'}}>
      <div style={{display:'flex',alignItems:'center',gap:7}}><div style={{width:7,height:7,borderRadius:'50%',background:p.color,boxShadow:`0 0 5px ${p.color}50`}}/><span style={{fontSize:12,color:'rgba(255,255,255,.6)',fontWeight:500}}>{p.dataKey}</span></div>
      <span style={{fontSize:12,color:'#fff',fontWeight:700,fontFamily:'JetBrains Mono'}}>{typeof p.value==='number'?p.value.toLocaleString():p.value}</span>
    </div>)}
  </div>
}
function Dot({cx,cy,stroke}){return cx&&cy?<circle cx={cx} cy={cy} r={3.5} fill="#070B14" stroke={stroke} strokeWidth={2}/>:null}
function ADot({cx,cy,stroke}){return cx&&cy?<g><circle cx={cx} cy={cy} r={14} fill={stroke} opacity={.06}><animate attributeName="r" from="10" to="18" dur="1.5s" repeatCount="indefinite"/><animate attributeName="opacity" from=".1" to="0" dur="1.5s" repeatCount="indefinite"/></circle><circle cx={cx} cy={cy} r={4.5} fill="#070B14" stroke={stroke} strokeWidth={2}/></g>:null}
const ax={stroke:'none',tick:{fill:'rgba(255,255,255,.25)',fontSize:11,fontFamily:'Inter'},axisLine:false,tickLine:false}

export default function TrendCharts({data,type}){
  if(!data)return null
  if(type==='line')return<LChart data={data}/>;if(type==='bar')return<BChart data={data}/>
  if(type==='pie')return<PChart data={data}/>;if(type==='area')return<AChart data={data}/>
  if(type==='heat')return<HChart data={data}/>;return null
}

function LChart({data}){
  const kw=data.trends?.top_keywords_over_time||{},keys=Object.keys(kw).slice(0,6)
  if(!keys.length)return<p style={{color:'var(--text-dim)'}}>No data</p>
  const yrs=Object.keys(kw[keys[0]]||{}).sort(),cd=yrs.map(y=>{const p={year:y};keys.forEach(k=>{p[k]=kw[k]?.[y]||0});return p})
  return<ResponsiveContainer width="100%" height={360}><LineChart data={cd} margin={{top:4,right:4,bottom:0,left:-16}}>
    <XAxis dataKey="year" {...ax} dy={6}/><YAxis {...ax} dx={-4}/>
    <Tooltip content={<Tip/>} cursor={{stroke:'rgba(124,92,255,.08)'}}/><Legend wrapperStyle={{fontSize:11,paddingTop:10,opacity:.6}}/>
    {keys.map((k,i)=><Line key={k} type="monotone" dataKey={k} stroke={C[i]} strokeWidth={2} dot={<Dot stroke={C[i]}/>} activeDot={<ADot stroke={C[i]}/>} strokeLinecap="round" animationDuration={1000}/>)}
  </LineChart></ResponsiveContainer>
}

function BChart({data}){
  const top=(data.trends?.top_20||[]).slice(0,12);if(!top.length)return null
  return<ResponsiveContainer width="100%" height={360}><BarChart data={top} layout="vertical" margin={{left:4,right:12,top:4,bottom:4}}>
    <defs>{top.map((_,i)=><linearGradient key={i} id={`b${i}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stopColor={C[i%C.length]} stopOpacity={.5}/><stop offset="100%" stopColor={C[i%C.length]} stopOpacity={.9}/></linearGradient>)}</defs>
    <XAxis type="number" {...ax}/><YAxis dataKey="keyword" type="category" {...ax} width={76} tick={{fill:'rgba(255,255,255,.45)',fontSize:11,fontWeight:500}}/>
    <Tooltip content={<Tip/>} cursor={{fill:'rgba(124,92,255,.03)'}}/><Bar dataKey="frequency" radius={[0,6,6,0]} animationDuration={700}>{top.map((_,i)=><Cell key={i} fill={`url(#b${i})`}/>)}</Bar>
  </BarChart></ResponsiveContainer>
}

function PChart({data}){
  const cats=data.categories||{},pd=Object.entries(cats).slice(0,10).map(([n,v])=>({name:n.length>16?n.slice(0,16)+'…':n,value:v}))
  if(!pd.length)return<p style={{color:'var(--text-dim)'}}>No data</p>
  return<ResponsiveContainer width="100%" height={360}><PieChart>
    <Pie data={pd} cx="50%" cy="50%" outerRadius={108} innerRadius={58} dataKey="value"
      label={({cx,cy,midAngle,outerRadius:or,name,percent})=>{if(percent<.05)return null;const r=Math.PI/180,rad=or+18,x=cx+rad*Math.cos(-midAngle*r),y=cy+rad*Math.sin(-midAngle*r);return<text x={x} y={y} fill="rgba(255,255,255,.5)" textAnchor={x>cx?'start':'end'} fontSize={10} fontFamily="Inter" fontWeight={500}>{name} {(percent*100).toFixed(0)}%</text>}}
      labelLine={{stroke:'rgba(255,255,255,.1)',strokeWidth:1}} stroke="rgba(7,11,20,.6)" strokeWidth={2} paddingAngle={2} animationDuration={800}>
      {pd.map((_,i)=><Cell key={i} fill={C[i]}/>)}
    </Pie><Tooltip content={<Tip/>}/>
  </PieChart></ResponsiveContainer>
}

function AChart({data}){
  const counts=data.trends?.yearly_paper_counts||[];if(!counts.length)return null
  return<ResponsiveContainer width="100%" height={360}><AreaChart data={counts} margin={{top:4,right:4,bottom:0,left:-16}}>
    <defs>
      <linearGradient id="ag" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#7C5CFF" stopOpacity={.2}/><stop offset="100%" stopColor="#7C5CFF" stopOpacity={0}/></linearGradient>
      <linearGradient id="as" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stopColor="#7C5CFF" stopOpacity={.4}/><stop offset="50%" stopColor="#3BA3FF"/><stop offset="100%" stopColor="#7C5CFF" stopOpacity={.4}/></linearGradient>
    </defs>
    <XAxis dataKey="year" {...ax} dy={6}/><YAxis {...ax} dx={-4}/>
    <Tooltip content={<Tip/>} cursor={{stroke:'rgba(124,92,255,.06)'}}/>
    <Area type="monotone" dataKey="count" stroke="url(#as)" fill="url(#ag)" strokeWidth={2.5} dot={<Dot stroke="#7C5CFF"/>} activeDot={<ADot stroke="#7C5CFF"/>} strokeLinecap="round" animationDuration={1000}/>
  </AreaChart></ResponsiveContainer>
}

function HChart({data}){
  const scores=data.trends?.heat_scores||{},items=Object.entries(scores).slice(0,12).map(([k,v])=>({keyword:k,score:v}));if(!items.length)return null
  return<ResponsiveContainer width="100%" height={360}><BarChart data={items} layout="vertical" margin={{left:4,right:12,top:4,bottom:4}}>
    <defs>{items.map((it,i)=>{const c=it.score>60?['#34D399','#3BA3FF']:it.score>40?['#FBBF24','#FB923C']:['#F87171','#F472B6'];return<linearGradient key={i} id={`h${i}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stopColor={c[0]} stopOpacity={.4}/><stop offset="100%" stopColor={c[1]} stopOpacity={.85}/></linearGradient>})}</defs>
    <XAxis type="number" domain={[0,100]} {...ax}/><YAxis dataKey="keyword" type="category" {...ax} width={76} tick={{fill:'rgba(255,255,255,.45)',fontSize:11,fontWeight:500}}/>
    <Tooltip content={<Tip/>} cursor={{fill:'rgba(124,92,255,.03)'}}/><Bar dataKey="score" radius={[0,8,8,0]} animationDuration={700}>{items.map((_,i)=><Cell key={i} fill={`url(#h${i})`}/>)}</Bar>
  </BarChart></ResponsiveContainer>
}
