// Skill copy of the Rotary Design System component, flattened to pure Brand Center colors (no gradients, tints, or opacity).
// Seven areas of focus, in the Brand Center's fixed published order, each
// carrying its own official color. The 2014 single-neutral-color rule is
// superseded. Icons here are Lucide stand-ins: the official areas of focus
// icons come from the Brand Center and cannot be altered.
const AREAS = [
  {name:'Peacebuilding and conflict prevention', icon:'handshake',   color:'#0067c8'},
  {name:'Disease prevention and treatment',      icon:'heart-pulse', color:'#e02927'},
  {name:'Water, sanitation, and hygiene',        icon:'droplet',     color:'#00a2e0'},
  {name:'Maternal and child health',             icon:'baby',        color:'#901f93'},
  {name:'Basic education and literacy',          icon:'book-open',   color:'#ff7600'},
  {name:'Community economic development',        icon:'trending-up', color:'#00adbb'},
  {name:'Environment',                           icon:'leaf',        color:'#009739'},
];

export function AreasOfFocus({
  eyebrow = 'What we do',
  heading = 'Our areas of focus',
  intro = 'We channel our commitment to service into seven areas where Rotary makes the most lasting difference for communities worldwide.',
  areas = AREAS,
} = {}) {
  React.useEffect(()=>{ if (window.lucide) window.lucide.createIcons(); });
  return (
    <section style={{padding:'80px 64px',background:'#fff'}}>
      <div style={{maxWidth:1200,margin:'0 auto'}}>
        <div style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,letterSpacing:'.16em',textTransform:'uppercase',fontSize:13,color:'#0067c8',marginBottom:10}}>{eyebrow}</div>
        <h2 style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,fontSize:42,color:'#17458f',margin:'0 0 18px',letterSpacing:'-0.008em',lineHeight:1.12}}>{heading}</h2>
        <p style={{maxWidth:680,fontSize:17,lineHeight:1.55,color:'#54565a',marginBottom:48}}>{intro}</p>
        <div style={{display:'grid',gridTemplateColumns:'repeat(auto-fit,minmax(220px,1fr))',gap:24}}>
          {areas.map(a => (
            <a key={a.name} onClick={e=>e.preventDefault()} style={{display:'flex',flexDirection:'column',alignItems:'flex-start',gap:14,padding:'20px 4px',textDecoration:'none',color:'#54565a',cursor:'pointer'}}>
              <div style={{width:72,height:72,borderRadius:'50%',background:a.color,display:'flex',alignItems:'center',justifyContent:'center'}}>
                <i data-lucide={a.icon} style={{width:32,height:32,color:'#ffffff'}}/>
              </div>
              <h3 style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:700,color:'#17458f',fontSize:18,margin:0,lineHeight:1.3,letterSpacing:'-0.005em'}}>{a.name}</h3>
            </a>
          ))}
        </div>
        <p style={{marginTop:28,fontSize:13,lineHeight:1.5,color:'#898a8d'}}>Official Areas of Focus icons come from the Brand Center; these are placeholders.</p>
      </div>
    </section>
  );
}
