// Skill copy of the Rotary Design System component, flattened to pure Brand Center colors (no gradients, tints, or opacity).
const HEADER_LINKS = ['Who we are','What we do','Get involved','News & media','My Rotary'];

// Logo zone. This system never draws a Rotary mark. By default the header
// reserves the space a club, district, or zone lockup occupies and labels
// it. Pass logoSrc with an official file downloaded from the Brand Center
// and it is placed unaltered.
export function Header({ links = HEADER_LINKS, ctaLabel = 'Donate', logoSrc = null } = {}) {
  const [open, setOpen] = React.useState(false);
  const link = {fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,textTransform:'uppercase',letterSpacing:'.11em',fontSize:13,color:'#17458f',textDecoration:'none',cursor:'pointer'};
  const logoZone = {width:160,height:40,flex:'0 0 auto',display:'flex',alignItems:'center',justifyContent:'center',border:'1px dashed #b1b1b1',borderRadius:2,padding:'0 8px',textAlign:'center'};
  const zoneLabel = {fontFamily:"'Open Sans',Arial,sans-serif",fontSize:9,lineHeight:1.2,letterSpacing:'.04em',color:'#898a8d'};
  return (
    <header style={{display:'flex',alignItems:'center',justifyContent:'space-between',padding:'16px 32px',borderBottom:'1px solid #d0cfcd',background:'#fff',position:'sticky',top:0,zIndex:5}}>
      {logoSrc
        ? <img src={logoSrc} alt="Club, district, or zone logo" style={{height:40}}/>
        : <div style={logoZone}><span style={zoneLabel}>Logo zone: club, district, or zone lockup from the Brand Center</span></div>}
      <nav style={{display:'flex',gap:28}}>
        {links.map(l => <a key={l} style={link} onClick={e=>e.preventDefault()}>{l}</a>)}
      </nav>
      <div style={{display:'flex',gap:10,alignItems:'center'}}>
        <a style={{...link,fontSize:12,color:'#0067c8'}} onClick={e=>e.preventDefault()}>Search</a>
        <button onClick={()=>setOpen(!open)} style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,textTransform:'uppercase',letterSpacing:'.09em',fontSize:12,background:'#f7a81b',color:'#17458f',border:0,padding:'10px 20px',borderRadius:4,cursor:'pointer'}}>{open?'Thanks!':ctaLabel}</button>
      </div>
    </header>
  );
}
