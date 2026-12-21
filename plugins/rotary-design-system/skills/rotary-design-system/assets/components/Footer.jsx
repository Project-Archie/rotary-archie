// Skill copy of the Rotary Design System component, flattened to pure Brand Center colors (no gradients, tints, or opacity).
const COLUMNS = [
  {heading:'About', items:['Our story','Leadership','Foundation','News','Careers']},
  {heading:'Get involved', items:['Join a club','Volunteer','Donate','Partner','Members']},
  {heading:'Programs', items:['Rotaract','Interact','RYLA','Youth Exchange','Peace Fellowships']},
  {heading:'Connect', items:['Contact us','Brand Center','Newsletter','Social','Magazine']},
];

// Logo zone. This system never draws a Rotary mark. By default the footer
// reserves the space a club, district, or zone lockup occupies and labels
// it. Pass logoSrc with an official file downloaded from the Brand Center
// and it is placed unaltered.
export function Footer({
  blurb = 'Rotary unites 1.4 million people of action committed to making lasting change in communities around the world.',
  columns = COLUMNS,
  logoSrc = null,
} = {}) {
  const logoZone = {width:192,height:48,display:'flex',alignItems:'center',justifyContent:'center',border:'1px dashed #ffffff',borderRadius:2,padding:'0 8px',marginBottom:20,textAlign:'center'};
  const zoneLabel = {fontFamily:"'Open Sans',Arial,sans-serif",fontSize:9,lineHeight:1.2,letterSpacing:'.04em',color:'#ffffff'};
  return (
    <footer data-on-dark style={{background:'#17458f',color:'#fff',padding:'56px 64px 32px'}}>
      <div style={{maxWidth:1200,margin:'0 auto',display:'grid',gridTemplateColumns:'1.5fr 1fr 1fr 1fr 1fr',gap:48,paddingBottom:40,borderBottom:'1px solid #657f99'}}>
        <div>
          {logoSrc
            ? <img src={logoSrc} alt="Club, district, or zone logo" style={{height:48,marginBottom:20}}/>
            : <div style={logoZone}><span style={zoneLabel}>Logo zone: club, district, or zone lockup from the Brand Center</span></div>}
          <p style={{fontSize:14,lineHeight:1.55,color:'#ffffff',maxWidth:280}}>{blurb}</p>
        </div>
        {columns.map(c=>(
          <div key={c.heading}>
            <div style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,textTransform:'uppercase',letterSpacing:'.14em',fontSize:12,color:'#f7a81b',marginBottom:14}}>{c.heading}</div>
            <div style={{display:'flex',flexDirection:'column',gap:8}}>
              {c.items.map(i=> <a key={i} onClick={e=>e.preventDefault()} style={{color:'#ffffff',fontSize:14,textDecoration:'none',cursor:'pointer'}}>{i}</a>)}
            </div>
          </div>
        ))}
      </div>
      <div style={{maxWidth:1200,margin:'0 auto',display:'flex',justifyContent:'space-between',paddingTop:20,fontSize:12,color:'#ffffff'}}>
        <span>&copy; Rotary International. All rights reserved.</span>
        <span style={{fontFamily:"Georgia,'Times New Roman',serif",fontStyle:'italic'}}>Service Above Self</span>
      </div>
    </footer>
  );
}
