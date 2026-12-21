// Skill copy of the Rotary Design System component, flattened to pure Brand Center colors (no gradients, tints, or opacity).
const STATS = [
  {n:'99.9%', t:'Reduction in polio cases since 1988.'},
  {n:'1.4M',  t:'Members in 46,000+ clubs worldwide.'},
  {n:'200+',  t:'Countries and geographic areas reached.'},
];

export function StatsBand({ items = STATS } = {}) {
  return (
    <section data-on-dark style={{background:'#17458f',color:'#fff',padding:'72px 64px'}}>
      <div style={{maxWidth:1100,margin:'0 auto',display:'grid',gridTemplateColumns:'repeat(3,1fr)',gap:48}}>
        {items.map(s=>(
          <div key={s.n}>
            <div style={{fontFamily:"'Open Sans',Arial,sans-serif",fontWeight:800,fontSize:84,lineHeight:1,letterSpacing:'-0.02em',color:'#f7a81b'}}>{s.n}</div>
            <div style={{fontSize:16,lineHeight:1.5,marginTop:10,color:'#ffffff',maxWidth:240}}>{s.t}</div>
          </div>
        ))}
      </div>
    </section>
  );
}
