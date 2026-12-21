// Skill copy of the Rotary Design System component, flattened to pure Brand Center colors (no gradients, tints, or opacity).
export function PeopleOfAction({
  eyebrow = 'People of Action',
  heading = 'Where social meets change',
  quote = "When the floods came, our club didn't wait. Within seventy-two hours, twenty-three Rotarians had set up clean-water distribution at three sites across the district.",
  ctaLabel = 'Read more stories',
} = {}) {
  return (
    <section style={{padding:'80px 64px',background:'#d6d1ca'}}>
      <div style={{maxWidth:1100,margin:'0 auto',display:'grid',gridTemplateColumns:'1fr 1fr',gap:64,alignItems:'center'}}>
        <div style={{aspectRatio:'4/3',background:'#d0cfcd',borderRadius:6,position:'relative',overflow:'hidden'}}>
          <div style={{position:'absolute',bottom:14,left:18,fontFamily:"Georgia,'Times New Roman',serif",fontStyle:'italic',fontSize:12,color:'#54565a'}}>[ Photo: Rotarians delivering clean water ]</div>
        </div>
        <div>
          <div style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,letterSpacing:'.16em',textTransform:'uppercase',fontSize:13,color:'#0067c8',marginBottom:10}}>{eyebrow}</div>
          <h2 style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,fontSize:38,color:'#17458f',margin:'0 0 22px',lineHeight:1.12,letterSpacing:'-0.008em'}}>{heading}</h2>
          <blockquote style={{fontFamily:"Georgia,'Times New Roman',serif",fontStyle:'italic',fontSize:21,lineHeight:1.45,color:'#54565a',borderLeft:'4px solid #f7a81b',padding:'4px 0 4px 22px',margin:'0 0 24px'}}>&ldquo;{quote}&rdquo;</blockquote>
          <button style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,textTransform:'uppercase',letterSpacing:'.09em',fontSize:14,background:'#17458f',color:'#fff',border:0,padding:'13px 24px',borderRadius:4,cursor:'pointer'}}>{ctaLabel}</button>
        </div>
      </div>
    </section>
  );
}
