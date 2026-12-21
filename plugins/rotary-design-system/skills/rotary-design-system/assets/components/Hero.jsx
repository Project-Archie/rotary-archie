// Skill copy of the Rotary Design System component, flattened to pure Brand Center colors (no gradients, tints, or opacity).
export function Hero({
  eyebrow = 'People of Action',
  headline = <>Together,<br/>we make change happen</>,
  body = 'Rotary brings together leaders from all continents and cultures to exchange ideas and take action for communities at home and around the world.',
  primaryLabel = 'Join Rotary',
  secondaryLabel = 'Find a club',
} = {}) {
  return (
    <section data-on-dark style={{position:'relative',minHeight:540,display:'flex',alignItems:'center',background:'#17458f',color:'#fff',overflow:'hidden'}}>
      <div style={{position:'absolute',top:24,right:24,fontSize:11,fontFamily:"Georgia,'Times New Roman',serif",fontStyle:'italic',color:'#fff'}}>[ Photo: People of Action, Rotarians taking action ]</div>
      <div style={{position:'relative',maxWidth:920,padding:'80px 64px'}}>
        <div style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,letterSpacing:'.16em',textTransform:'uppercase',fontSize:13,color:'#f7a81b',marginBottom:18}}>{eyebrow}</div>
        <h1 style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,fontSize:'clamp(46px,5.6vw,78px)',lineHeight:1,textTransform:'uppercase',letterSpacing:'.01em',margin:'0 0 24px',color:'#fff'}}>{headline}</h1>
        <p style={{fontSize:19,lineHeight:1.55,maxWidth:600,marginBottom:32,color:'#ffffff'}}>{body}</p>
        <div style={{display:'flex',gap:14}}>
          <button style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,textTransform:'uppercase',letterSpacing:'.09em',fontSize:14,background:'#f7a81b',color:'#17458f',border:0,padding:'14px 26px',borderRadius:4,cursor:'pointer'}}>{primaryLabel}</button>
          <button style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,textTransform:'uppercase',letterSpacing:'.09em',fontSize:14,background:'transparent',color:'#fff',border:'2px solid #fff',padding:'12px 24px',borderRadius:4,cursor:'pointer'}}>{secondaryLabel}</button>
        </div>
      </div>
    </section>
  );
}
