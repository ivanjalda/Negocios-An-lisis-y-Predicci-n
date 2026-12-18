/* NichoPro · app3.js — Guías clave, atención al cliente y Telegram personal.
   Todo con fuentes oficiales; si falta un dato se muestra «Sin datos». */
const SUPPORT='info@nichopro.com';
(function(){const q=new URLSearchParams(location.search).get('lang');if(q==='es'||q==='en'){lang=q;save('pn-lang',lang)}})();
/* Telegram personal: se rellena cuando exista el bot propio de NichoPro y su servidor gratuito de Cloudflare. */
const TG_BOT='';            // p. ej. 'NichoProBot'
const TG_API='';            // p. ej. 'https://nichopro-telegram.<cuenta>.workers.dev'

Object.assign(T.es,{t_keys:"Guías clave",k_kick:"Guías clave",k_title:"Las respuestas que buscan los emprendedores",
k_lead:"Dónde abrir tu empresa, cómo hacerlo si no vives allí, qué productos venden más en cada plataforma, qué es más rentable para una tienda online y en qué se diferencia vender lujo de vender productos normales. Con enlaces oficiales.",
k_pais:"Mejor país para tu empresa",k_res:"Residente o extranjero",k_mk:"Más vendidos por plataforma",k_tienda:"Lo más rentable para tienda online",k_lujo:"Lujo vs. productos normales",
offer_free:"Gratis: ranking, plan de negocio, guías y noticias",offer_paid:"Premium 5 €/mes: informe diario personal en tu correo y Telegram",offer_btn:"Hazte Premium",
p_2:"Informe diario personal en tu Telegram privado",
tg_t:"Tu Telegram personal",tg_p:"Recibe cada mañana tu informe en privado: oportunidades del día, noticias clave y, con Premium, el informe completo.",tg_b:"Conectar mi Telegram",tg_soon:"Muy pronto: estamos activando el bot de NichoPro. Mientras tanto recibirás tu informe por correo.",
bot_dk:"Puedo ayudarte con: mejores países por sector, una ficha de país, dónde abrir tu empresa, residente o extranjero, Amazon y AliExpress, productos de lujo, bancos y el plan Premium. Si no lo resuelvo, escríbenos a info@nichopro.com y te respondemos.",
bot_n:"Nico · tu asistente de NichoPro",bot_s:"Te acompaño a elegir país, empresa y plan",
bot_hi:"¡Hola! Soy Nico, el asistente de NichoPro 👋 Te ayudo a decidir dónde y qué emprender con datos oficiales. ¿Por dónde empezamos?",
trust:"🔒 Pago seguro con Stripe · Cancela cuando quieras · Se cobra en euros (5 €) y tu tarjeta lo convierte sola",sample:"Ver un ejemplo del informe Premium",usg:"Guías para emprender en EE. UU.",
bot_q:["¿Cómo empiezo?","¿Qué estado me conviene?","¿Qué plan me conviene?","¿Dónde abro mi empresa?","Soy extranjero, ¿qué necesito?","¿Qué se vende más en Amazon?","¿Cómo cancelo?"]});
Object.assign(T.en,{t_keys:"Key guides",k_kick:"Key guides",k_title:"The answers founders are looking for",
k_lead:"Where to open your company, how to do it if you don't live there, what sells most on each platform, what is most profitable for an online store and how selling luxury differs from selling regular products. With official links.",
k_pais:"Best country for your company",k_res:"Resident or foreigner",k_mk:"Best sellers by platform",k_tienda:"Most profitable for an online store",k_lujo:"Luxury vs. regular products",
offer_free:"Free: rankings, business plan, guides and news",offer_paid:"Premium €5/month: personal daily report by email and Telegram",offer_btn:"Go Premium",
p_2:"Personal daily report in your private Telegram",
tg_t:"Your personal Telegram",tg_p:"Get your report privately every morning: today's opportunities, key news and, with Premium, the full report.",tg_b:"Connect my Telegram",tg_soon:"Coming soon: we're switching on the NichoPro bot. Meanwhile you'll get your report by email.",
bot_dk:"I can help with: best countries by sector, a country profile, where to open your company, resident or foreigner, Amazon and AliExpress, luxury products, banks and the Premium plan. If I can't solve it, write to info@nichopro.com and we'll reply.",
bot_n:"Nico · your NichoPro assistant",bot_s:"I'll help you pick a country, company and plan",
bot_hi:"Hi! I'm Nico, NichoPro's assistant 👋 I help you decide where and what to start, using official data. Where shall we begin?",
trust:"🔒 Secure payment with Stripe · Cancel anytime · Billed in euros (€5); your card converts it automatically",sample:"See a sample Premium report",usg:"Guides to start a business in the US",
bot_q:["How do I start?","Which state suits me?","Which plan suits me?","Where should I open my company?","I'm a foreigner, what do I need?","What sells most on Amazon?","How do I cancel?"]});

/* ---------- Contenido con fuentes oficiales ---------- */
const KEYS={
 profiles:[
  {es:"Vendes online a todo el mundo y no vives en EE. UU.",en:"You sell online worldwide and don't live in the US",
   pick:"us-nm",why_es:"Coste de alta bajo, gestión 100 % en remoto y acceso a Stripe y a marketplaces de EE. UU. Necesitas agente registrado y EIN.",why_en:"Low setup cost, fully remote management and access to Stripe and US marketplaces. You need a registered agent and an EIN."},
  {es:"Vives en España y vendes sobre todo en España",en:"You live in Spain and sell mainly in Spain",
   pick:"es-sl",why_es:"Tributas donde resides y vendes: una S.L. (o autónomo al empezar) evita problemas de residencia fiscal.",why_en:"You're taxed where you live and sell: a Spanish S.L. (or sole trader at first) avoids tax-residency issues."},
  {es:"Servicios digitales para clientes de la Unión Europea",en:"Digital services for EU customers",
   pick:"ee-ou",why_es:"Empresa europea gestionada en línea con e-Residency. Necesitas dirección legal y persona de contacto en Estonia.",why_en:"An EU company run online with e-Residency. You need a legal address and contact person in Estonia."},
  {es:"Clientes en Reino Unido o imagen internacional en inglés",en:"UK customers or an international English-speaking image",
   pick:"uk-ltd",why_es:"Alta rápida y barata en Companies House. Necesitas domicilio social en Reino Unido y verificar tu identidad.",why_en:"Fast, cheap registration at Companies House. You need a UK registered office and identity verification."}],
 residency:[
  {flag:"🇪🇸",es:"España · S.L.",en:"Spain · S.L.",
   res_es:"DNI o NIE, alta en Hacienda (modelo 036) y Seguridad Social; capital mínimo 1 €.",res_en:"Spanish ID or NIE, tax registration (form 036) and Social Security; minimum capital €1.",
   for_es:"Necesitas NIE (número de identidad de extranjero) antes de firmar en notaría; puedes hacerlo con poder notarial a un representante.",for_en:"You need an NIE (foreigner ID number) before signing at the notary; a representative can sign with a power of attorney.",
   src:"https://paeelectronico.es/"},
  {flag:"🇺🇸",es:"EE. UU. · LLC",en:"USA · LLC",
   res_es:"Alta en el estado, EIN en línea con tu SSN o ITIN y declaración anual según tu estado.",res_en:"State filing, EIN online with your SSN or ITIN and annual filings per your state.",
   for_es:"Sin SSN, el EIN se pide con el formulario SS-4 por fax o correo al IRS. Necesitas agente registrado en el estado y presentar el 5472 cada año.",for_en:"Without an SSN, request the EIN with Form SS-4 by fax or mail to the IRS. You need a registered agent and must file Form 5472 every year.",
   src:"https://www.irs.gov/forms-pubs/about-form-ss-4"},
  {flag:"🇬🇧",es:"Reino Unido · LTD",en:"UK · LTD",
   res_es:"Alta en línea en Companies House, verificación de identidad y domicilio social en Reino Unido.",res_en:"Online registration at Companies House, identity verification and a UK registered office.",
   for_es:"Puedes ser director sin vivir allí, pero el domicilio social debe estar en Reino Unido (servicios de domicilio).",for_en:"You can be a director without living there, but the registered office must be in the UK (address services).",
   src:"https://www.gov.uk/limited-company-formation"},
  {flag:"🇪🇪",es:"Estonia · OÜ",en:"Estonia · OÜ",
   res_es:"Alta en el portal del Registro Mercantil con tu identificación electrónica.",res_en:"Registration on the Business Register portal with your electronic ID.",
   for_es:"Con la tarjeta de e-Residency gestionas todo en línea; necesitas dirección legal y persona de contacto en Estonia.",for_en:"With the e-Residency card you manage everything online; you need a legal address and contact person in Estonia.",
   src:"https://www.e-resident.gov.ee/"}],
 markets:[
  {name:"Amazon",es:"Más vendidos y los que más suben, actualizados cada hora por Amazon.",en:"Best sellers and movers, updated hourly by Amazon.",url:"https://www.amazon.com/gp/movers-and-shakers"},
  {name:"Walmart",es:"Lista oficial de más vendidos de Walmart (EE. UU.).",en:"Walmart's official best-seller list (US).",url:"https://www.walmart.com/shop/best-sellers"},
  {name:"AliExpress",es:"En la portada, «Top rankings»: los más vendidos por categoría.",en:"On the homepage, “Top rankings”: best sellers by category.",url:"https://www.aliexpress.com/"},
  {name:"TikTok Shop",es:"Creative Center de TikTok: productos en tendencia en anuncios.",en:"TikTok Creative Center: trending products in ads.",url:"https://ads.tiktok.com/business/creativecenter/top-products/pc/en"},
  {name:"Google Trends",es:"Lo que más se busca hoy en cada país.",en:"What people search most today in each country.",url:"https://trends.google.com/trending"},
  {name:"eBay",es:"Ofertas y artículos con más movimiento de eBay.",en:"eBay deals and fast-moving items.",url:"https://www.ebay.com/deals"}],
 store:{
  es:["Margen: precio de venta al menos 3 veces el coste del producto, para cubrir anuncios, envío, comisiones y devoluciones.","Ligero y pequeño: el envío barato aumenta tu margen.","Poco frágil y sin tallas complicadas: menos devoluciones.","Demanda que sube: compruébalo en Amazon «Los que más suben» y en Google Trends.","Recompra o complementos: consumibles y accesorios hacen que el cliente vuelva.","Sin permisos especiales: evita al empezar productos regulados (medicamentos, alimentos, electrónica sin certificar)."],
  en:["Margin: sale price at least 3× product cost, to cover ads, shipping, fees and returns.","Light and small: cheap shipping boosts your margin.","Not fragile, no tricky sizing: fewer returns.","Rising demand: check Amazon Movers & Shakers and Google Trends.","Repeat purchases or add-ons: consumables and accessories bring customers back.","No special permits: at first avoid regulated products (medicines, food, uncertified electronics)."]},
 luxury:[
  {es:"Precio",en:"Price",l_es:"Alto y estable; casi nunca rebajas, para proteger la marca.",l_en:"High and stable; rarely discounted, to protect the brand.",n_es:"Competitivo; se gana por volumen y ofertas.",n_en:"Competitive; you win on volume and deals."},
  {es:"Margen por venta",en:"Margin per sale",l_es:"Alto por unidad, con pocas ventas.",l_en:"High per unit, with fewer sales.",n_es:"Bajo por unidad, con muchas ventas.",n_en:"Low per unit, with many sales."},
  {es:"Cliente",en:"Customer",l_es:"Compra por marca, exclusividad y experiencia.",l_en:"Buys for brand, exclusivity and experience.",n_es:"Compra por precio, utilidad y rapidez.",n_en:"Buys for price, usefulness and speed."},
  {es:"Presentación",en:"Presentation",l_es:"Caja, fotos y atención impecables; cada detalle cuenta.",l_en:"Flawless packaging, photos and service; every detail matters.",n_es:"Correcta y eficiente.",n_en:"Clean and efficient."},
  {es:"Confianza y autenticidad",en:"Trust and authenticity",l_es:"Imprescindible: certificados, factura y política de devoluciones clara. Muchas marcas de lujo necesitan permiso para venderse en Amazon.",l_en:"Essential: certificates, invoice and a clear returns policy. Many luxury brands need approval to be sold on Amazon.",n_es:"Opiniones de clientes y envío rápido.",n_en:"Customer reviews and fast shipping."},
  {es:"Dónde vender",en:"Where to sell",l_es:"Tienda propia, redes con imagen cuidada y plataformas especializadas.",l_en:"Own store, curated social media and specialist platforms.",n_es:"Marketplaces (Amazon, Walmart, eBay, TikTok Shop) y tienda propia.",n_en:"Marketplaces (Amazon, Walmart, eBay, TikTok Shop) and own store."},
  {es:"Riesgo",en:"Risk",l_es:"Más capital en stock y más fraude o falsificaciones.",l_en:"More capital tied in stock and more fraud or counterfeits.",n_es:"Mucha competencia y guerra de precios.",n_en:"Heavy competition and price wars."}],
 luxury_src:"https://sellercentral.amazon.com/help/hub/reference/external/G200333160"
};

function srcLink(u){return u?`<a class="small" href="${esc(u)}" target="_blank" rel="noopener">${lang==='es'?'Fuente oficial':'Official source'} ↗</a>`:''}
function renderKeys(){
  const es=lang==='es';
  const p=document.getElementById('k-pais');
  if(p){const J=G?.jurisdictions||[];const jn=id=>{const j=J.find(x=>x.id===id);return j?`${j.flag} ${esc(j[lang])}`:'—'};
    p.innerHTML=`<div class="grid g2" style="margin-bottom:16px">${KEYS.profiles.map(x=>`<div class="card"><div class="small muted">${es?'Si…':'If…'}</div><h3>${esc(x[lang])}</h3><p style="margin:8px 0"><span class="tag ok">${jn(x.pick)}</span></p><p class="muted">${esc(es?x.why_es:x.why_en)}</p></div>`).join('')}</div>
    ${J.length?`<div class="tbl-wrap"><table><thead><tr><th>${es?'Jurisdicción':'Jurisdiction'}</th><th>${es?'Alta':'Setup'}</th><th>${es?'Cada año':'Yearly'}</th><th>${es?'Capital':'Capital'}</th><th>${es?'En remoto':'Remote'}</th><th>${es?'Fuente':'Source'}</th></tr></thead><tbody>${J.map(j=>`<tr><td><strong>${j.flag} ${esc(j[lang])}</strong></td><td>${j.formation_fee?esc(j.formation_fee):nd()}</td><td>${esc(j['annual_fee_'+lang]||'')}</td><td>${esc(j['min_capital_'+lang]||'')}</td><td>${j.remote==='yes'?'✅':'—'}</td><td>${srcLink(j.source)}</td></tr>`).join('')}</tbody></table></div>`:`<div class="empty">${nd()}</div>`}
    <div class="toolbar" style="margin-top:12px"><button class="btn primary" onclick="go('estructura','e-pasos')">${es?'Ver los pasos y formularios':'See steps and forms'}</button><button class="btn" onclick="go('plan')">${t('t_plan')}</button></div>`}
  const r=document.getElementById('k-res');
  if(r)r.innerHTML=`<div class="grid g2">${KEYS.residency.map(x=>`<div class="card"><h3>${x.flag} ${esc(x[lang])}</h3><p style="margin-top:8px"><span class="tag ok">${es?'Residente':'Resident'}</span></p><p class="muted">${esc(es?x.res_es:x.res_en)}</p><p style="margin-top:8px"><span class="tag blue">${es?'Extranjero':'Foreigner'}</span></p><p class="muted">${esc(es?x.for_es:x.for_en)}</p><p style="margin-top:8px">${srcLink(x.src)}</p></div>`).join('')}</div>`;
  const m=document.getElementById('k-mk');
  if(m)m.innerHTML=`<p class="muted" style="margin-bottom:12px">${es?'Las listas cambian cada día: por eso enlazamos las oficiales de cada plataforma en lugar de copiarlas.':'Lists change every day, so we link each platform\'s official list instead of copying it.'}</p><div class="partners">${KEYS.markets.map(s=>`<a class="pcard" href="${esc(s.url)}" target="_blank" rel="noopener"><img src="${fav(s.url)}" alt=""><div><strong>${esc(s.name)}</strong><div class="small muted">${esc(s[lang])}</div></div></a>`).join('')}</div>
    ${B?.amazon_bestsellers?`<h3 style="margin:18px 0 10px">Amazon ${es?'por país':'by country'}</h3><div class="toolbar">${B.amazon_bestsellers.map(a=>`<a class="btn" href="${esc(a.best)}" target="_blank" rel="noopener">${a.flag} ${esc(a.market)}</a>`).join('')}</div>`:''}`;
  const s=document.getElementById('k-tienda');
  if(s){const ud=(M?.unmet_demand||[]).slice(0,6);
    s.innerHTML=`<div class="grid g2"><div class="card"><h3>${es?'Cómo elegir un producto rentable':'How to pick a profitable product'}</h3><ul style="margin:10px 0 0 18px;color:var(--muted)">${KEYS.store[lang].map(x=>`<li style="margin-bottom:6px">${esc(x)}</li>`).join('')}</ul></div>
    <div class="card"><h3>${es?'Demanda sin cubrir (datos oficiales)':'Unmet demand (official data)'}</h3><p class="small muted">${es?'Países que importan mucho más de lo normal en un grupo de productos: hueco para vender allí.':'Countries importing far more than usual in a product group: a gap to sell into.'}</p>${ud.length?ud.map((x,i)=>`<div class="prow"><span class="n">${i+1}</span><span>${esc(es?x.group_es:x.group_en)} · ${esc(es?x.country_es:x.country_en)}</span><span class="score">${fmt(x.share)}%</span></div>`).join('')+`<p class="small muted" style="margin-top:6px">${esc(M.source||'')} ${ud[0].year?'· '+ud[0].year:''}</p>`:nd()}</div></div>
    <div class="toolbar" style="margin-top:12px"><button class="btn primary" onclick="go('plan')">${es?'Calcula tu margen en el plan de negocio':'Work out your margin in the business plan'}</button><a class="btn" href="https://www.amazon.com/gp/movers-and-shakers" target="_blank" rel="noopener">Amazon Movers & Shakers ↗</a></div>`}
  const l=document.getElementById('k-lujo');
  if(l)l.innerHTML=`<div class="tbl-wrap"><table><thead><tr><th></th><th>${es?'Lujo':'Luxury'}</th><th>${es?'Producto normal':'Regular product'}</th></tr></thead><tbody>${KEYS.luxury.map(x=>`<tr><td><strong>${esc(x[lang])}</strong></td><td>${esc(es?x.l_es:x.l_en)}</td><td>${esc(es?x.n_es:x.n_en)}</td></tr>`).join('')}</tbody></table></div>
    <p class="small muted" style="margin-top:10px">${es?'Marcas y categorías que necesitan permiso en Amazon:':'Brands and categories that need approval on Amazon:'} ${srcLink(KEYS.luxury_src)}</p>`;
}
/* Oferta clara en la portada */
function renderOffer(){const el=document.getElementById('offerBar');if(!el)return;
  el.innerHTML=`<span>✅ ${esc(t('offer_free'))}</span><span>★ ${esc(t('offer_paid'))}</span><a class="btn gold" href="${PAY}" onclick="wantPremium();return false">${esc(t('offer_btn'))}</a>`}
/* Confianza junto al botón de pago y guías de EE. UU. */
const USG=[["us-llc-non-resident","llc-estados-unidos-extranjero","US LLC as a non-resident","LLC en EE. UU. siendo extranjero"],["best-state-to-form-llc","mejor-estado-para-abrir-llc","Best state to form an LLC","Mejor estado para abrir una LLC"],["florida-llc-miami","abrir-llc-florida-miami","Florida LLC (Miami)","LLC en Florida (Miami)"],["what-to-sell-online","que-vender-online","What to sell online","Qué vender online"],["best-countries-to-start-a-business","mejores-paises-para-emprender","Best countries to start a business","Mejores países para emprender"],["luxury-vs-regular-products","productos-lujo-vs-normales","Luxury vs. regular products","Lujo vs. productos normales"],["sell-on-amazon-us-from-abroad","vender-en-amazon-usa-desde-fuera","Sell on Amazon US from abroad","Vender en Amazon EE. UU. desde fuera"],["start-a-b2b-business-from-spain","abrir-negocio-b2b-desde-espana","B2B business from Spain","Negocio B2B desde España"],["wyoming-llc-step-by-step","abrir-llc-wyoming-paso-a-paso","Wyoming LLC step by step","LLC en Wyoming paso a paso"],["new-mexico-llc-step-by-step","abrir-llc-nuevo-mexico-paso-a-paso","New Mexico LLC step by step","LLC en Nuevo México paso a paso"],["wyoming-vs-new-mexico-llc","llc-wyoming-o-nuevo-mexico","Wyoming vs. New Mexico LLC","Wyoming o Nuevo México"],["delaware-llc-step-by-step","abrir-llc-delaware-paso-a-paso","Delaware LLC step by step","LLC en Delaware paso a paso"],["delaware-vs-wyoming-llc","llc-delaware-o-wyoming","Delaware vs. Wyoming LLC","Delaware o Wyoming"],["florida-vs-wyoming-llc","llc-florida-o-wyoming","Florida vs. Wyoming LLC (Miami)","Florida o Wyoming (Miami)"],["texas-llc-step-by-step","abrir-llc-texas-paso-a-paso","Texas LLC step by step","LLC en Texas paso a paso"],["texas-vs-florida-llc","llc-texas-o-florida","Texas vs. Florida LLC","Texas o Florida"],["form-5472-foreign-owned-llc","formulario-5472-llc-extranjero","Form 5472 (foreign owner)","Formulario 5472 (socio extranjero)"]];
/* «¿Qué estado me conviene?»: 4 casos → recomendación con su guía (mismas cifras oficiales que las guías). */
const SQ={es:{t:"🧭 ¿Qué estado me conviene para mi LLC?",p:"Elige tu caso y te digo cuál y por qué, con la guía paso a paso.",
  c:[["Vivo fuera de EE. UU. y vendo online","<b>Nuevo México</b>: 50 US$ de alta y sin informe anual (50 US$ en 5 años). Si prefieres Wyoming: 340 US$ en 5 años.","llc-wyoming-o-nuevo-mexico"],
     ["Voy a vivir o trabajar en Miami","<b>Florida</b>: 125 US$ de alta y 138,75 US$ al año. Con otro estado tendrías que registrarla también en Florida.","llc-florida-o-wyoming"],
     ["Voy a trabajar en Texas","<b>Texas</b>: 300 US$ una vez y nada más al estado mientras factures por debajo de 2.650.000 US$.","abrir-llc-texas-paso-a-paso"],
     ["Voy a buscar inversores","<b>Delaware</b>: el que más conocen los inversores; 110 US$ de alta y 400 US$ cada año.","llc-delaware-o-wyoming"]],
  all:"Ver los 5 estados comparados",hub:"mejor-estado-para-abrir-llc",ask:"Pregúntale a Nico"},
 en:{t:"🧭 Which state is right for my LLC?",p:"Pick your situation and I'll tell you which one and why, with the step-by-step guide.",
  c:[["I live outside the US and sell online","<b>New Mexico</b>: $50 to file and no annual report ($50 over 5 years). If you prefer Wyoming: $340 over 5 years.","wyoming-vs-new-mexico-llc"],
     ["I'll live or work in Miami","<b>Florida</b>: $125 to file and $138.75 a year. With another state you'd also have to register it in Florida.","florida-vs-wyoming-llc"],
     ["I'll operate in Texas","<b>Texas</b>: $300 once and nothing more to the state while revenue stays below $2,650,000.","texas-llc-step-by-step"],
     ["I'll raise investment","<b>Delaware</b>: the state investors know best; $110 to file and $400 every year.","delaware-vs-wyoming-llc"]],
  all:"See all 5 states compared",hub:"best-state-to-form-llc",ask:"Ask Nico"}};
const SQK=["online","miami","texas","inversores"];let SQTOP=-1;
/* El caso más elegido sale primero (datos anónimos y con consentimiento de data/analitica_resumen.json; si no hay, el orden de siempre). */
(function(){try{fetch('data/analitica_resumen.json',{cache:'no-store'}).then(r=>r.ok?r.json():null).then(j=>{const c=j&&j.casos_estado;if(!c)return;
  let best=-1,max=4;SQK.forEach((k,i)=>{if((c[k]||0)>max){max=c[k];best=i}});if(best>=0){SQTOP=best;const h=document.getElementById('usgHome');if(h)h.innerHTML=stateQuiz()+usGuides()}}).catch(()=>{})}catch(e){}})();
function sqOrder(){const o=[0,1,2,3];if(SQTOP>0){o.splice(SQTOP,1);o.unshift(SQTOP)}return o}
function stateQuiz(){const L=SQ[lang==='es'?'es':'en'],d=lang==='es'?'es':'en';
  return `<div class="card" id="stateQuiz" style="margin-top:16px"><h3>${L.t}</h3><p class="muted" style="margin:6px 0 10px">${L.p}</p>
  <div class="toolbar">${sqOrder().map(i=>`<button class="btn" data-ev="estado_${SQK[i]}" onclick="pickState(${i})">${i===SQTOP?'⭐ ':''}${esc(L.c[i][0])}</button>`).join('')}</div>
  ${SQTOP>=0?`<p class="small muted" style="margin-top:6px">⭐ ${lang==='es'?'El caso más elegido esta semana':'Most chosen this week'}</p>`:''}
  <div id="sqOut" style="margin-top:12px"></div>
  <p class="small" style="margin-top:8px"><a href="${d}/${L.hub}.html">${L.all} →</a></p></div>`}
function pickState(i){const L=SQ[lang==='es'?'es':'en'],d=lang==='es'?'es':'en',c=L.c[i],o=document.getElementById('sqOut');
  if(o)o.innerHTML=`<div class="card" style="background:var(--bg)"><p>${c[1]}</p><p style="margin-top:8px"><a class="btn primary" href="${d}/${c[2]}.html">${lang==='es'?'Ver la guía':'See the guide'} →</a></p></div>`}
function usGuides(){const es=lang==='es';return `<div class="card" style="margin-top:16px"><h3>🇺🇸 ${t('usg')}</h3><div class="toolbar" style="margin-top:10px">${USG.map(g=>`<a class="btn" href="${es?'es/'+g[1]:'en/'+g[0]}.html">${esc(es?g[3]:g[2])}</a>`).join('')}<a class="btn" href="${es?'guias/':'en/guides/'}">🌍 ${es?'Guías por país y sector':'Guides by country and sector'}</a></div></div>`}
function renderTrust(){const pro=document.querySelector('#planes .plan.pro');if(pro){let el=document.getElementById('trustLine');if(!el){el=document.createElement('div');el.id='trustLine';el.className='small muted';el.style.marginTop='10px';pro.appendChild(el)}
  el.innerHTML=`<p>${esc(t('trust'))}</p><p style="margin-top:6px"><a href="data/${lang==='en'?'email_preview_en':'email_preview'}.html" target="_blank" rel="noopener">${esc(t('sample'))} ↗</a></p>`}
  ['k-pais','k-tienda'].forEach(id=>{const b=document.getElementById(id);if(b&&!b.querySelector('.usg')){const d=document.createElement('div');d.className='usg';d.innerHTML=usGuides();b.appendChild(d)}});
  const h=document.getElementById('usgHome');if(h)h.innerHTML=stateQuiz()+usGuides();
  const fg=document.getElementById('ftGuides');if(fg){fg.href=lang==='en'?'en/guides/':'guias/';fg.textContent=lang==='en'?'Country guides':'Guías por país'}}
/* Telegram personal en Mi espacio */
function tgCode(){if(!profile)return '';if(!profile.tg){profile.tg=Array.from(crypto.getRandomValues(new Uint8Array(9)),b=>b.toString(16).padStart(2,'0')).join('');save('pn-profile',JSON.stringify(profile))}return profile.tg}
async function connectTelegram(){if(!profile)return go('espacio');const code=tgCode();
  if(!TG_BOT||!TG_API){alertBox(t('tg_soon'));return}
  try{await fetch(TG_API+'/link',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code,email:profile.email,lang:profile.lang||lang})})}catch(e){}
  location.href=`https://t.me/${TG_BOT}?start=${code}`}
function renderTgCard(){const box=document.getElementById('spaceBox');if(!box||!profile)return;let el=document.getElementById('tgCard');
  if(!el){el=document.createElement('div');el.id='tgCard';el.className='card';el.style.marginTop='16px';box.appendChild(el)}
  el.innerHTML=`<h3>✈️ ${t('tg_t')}</h3><p class="muted" style="margin:8px 0">${t('tg_p')}</p>${TG_BOT?'':`<p class="small muted" style="margin-bottom:8px">${t('tg_soon')}</p>`}<button class="btn primary" onclick="connectTelegram()">${t('tg_b')}</button>`}
/* Registro gratis: el correo se guarda en privado en el servidor de Telegram de NichoPro (cuando esté activo). */
const _cp=createProfile;createProfile=function(e){_cp(e);if(TG_API&&profile?.email){try{fetch(TG_API+'/subscribe',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:profile.email,lang:profile.lang||lang})})}catch(x){}}};
const _rs3=renderSpace;renderSpace=function(){_rs3();renderTgCard()};
/* Atención al cliente: respuestas nuevas del asistente */
const _ans=answer;let _aiQ=null;
/* Si el asistente no sabe la respuesta y el servidor de NichoPro está activo, pregunta a la IA (respuestas revisadas y limitadas a NichoPro). */
const _say3=say;say=function(html,who){if(who!=='u'&&_aiQ&&TG_API&&html===t('bot_dk')){const q=_aiQ;_aiQ=null;const es=lang==='es';
  fetch(TG_API+'/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({q:String(q).slice(0,500),lang})}).then(x=>x.ok?x.json():null)
  .then(j=>{if(j&&j.answer)_say3(esc(j.answer).replace(/\n/g,'<br>')+`<div class="small muted" style="margin-top:6px">${es?'Respuesta automática · ¿Necesitas a una persona? ':'Automatic answer · Need a person? '}<a href="mailto:${SUPPORT}">${SUPPORT}</a></div>`);else _say3(html)}).catch(()=>_say3(html));return}
  if(who!=='u')_aiQ=null;return _say3(html,who)};
answer=function(text){const q=norm(text),es=lang==='es';let r=null;
  const mail=`<a href="mailto:${SUPPORT}">${SUPPORT}</a>`;
  if(/que estado|which state|mejor estado|best state|wyoming|delaware|nuevo mexico|new mexico|texas|florida/.test(q)){const L=SQ[es?'es':'en'],d=es?'es':'en';
    r=(es?'Depende de tu caso:':'It depends on your situation:')+'<br>'+L.c.map(c=>`• ${esc(c[0])}: ${c[1]} <a href="${d}/${c[2]}.html">${es?'Guía':'Guide'} →</a>`).join('<br>')+`<br><a href="${d}/${L.hub}.html">${L.all} →</a>`}
  else if(/como empiezo|por donde empiezo|how do i start|where do i start|get started|empezar/.test(q))r=es?`En 3 pasos:<br>1️⃣ Crea tu <a href="#" onclick="go('espacio');return false">espacio gratis</a> (solo nombre y correo).<br>2️⃣ Mira el <a href="#" onclick="go('mercado');return false">ranking de hoy</a> y guarda tus países favoritos.<br>3️⃣ Genera tu <a href="#" onclick="go('plan');return false">plan de negocio</a>. Si quieres el informe cada mañana, pásate a Premium cuando quieras.`:`In 3 steps:<br>1️⃣ Create your <a href="#" onclick="go('espacio');return false">free space</a> (just name and email).<br>2️⃣ Check <a href="#" onclick="go('mercado');return false">today's ranking</a> and save your favourite countries.<br>3️⃣ Generate your <a href="#" onclick="go('plan');return false">business plan</a>. If you want the report every morning, go Premium anytime.`;
  else if(/que plan|which plan|plan me conviene|plan suits|gratis o premium|free or premium|merece la pena|worth it/.test(q))r=(es?'Depende de lo que busques:':'It depends on what you need:')+`<div class="toolbar" style="margin-top:8px"><button class="btn" onclick="answer('${es?'Solo estoy mirando':'Just exploring'}')">${es?'Solo estoy mirando':'Just exploring'}</button><button class="btn gold" onclick="answer('${es?'Quiero el informe cada día':'I want the daily report'}')">${es?'Quiero el informe cada día':'I want the daily report'}</button></div>`;
  else if(/solo estoy mirando|just exploring/.test(q))r=es?`Entonces el plan <b>Gratis</b> es para ti: ranking, guías, plan de negocio y noticias sin pagar nada. <a href="#" onclick="go('espacio');return false">Crear mi espacio gratis →</a>`:`Then the <b>Free</b> plan is for you: rankings, guides, business plan and news at no cost. <a href="#" onclick="go('espacio');return false">Create my free space →</a>`;
  else if(/informe cada dia|daily report/.test(q))r=(es?`<b>Premium</b> te envía cada mañana tu informe personal por correo y Telegram. ${esc(t('trust'))}<br><a href="data/email_preview.html" target="_blank" rel="noopener">Ver un ejemplo</a> · `:`<b>Premium</b> sends your personal report every morning by email and Telegram. ${esc(t('trust'))}<br><a href="data/email_preview_en.html" target="_blank" rel="noopener">See a sample</a> · `)+`<a href="${PAY}" onclick="wantPremium();return false">${esc(t('offer_btn'))} →</a>`;
  else if(/privacidad|privacy|mis datos|my data|cookies/.test(q))r=es?`Solo guardamos tu nombre y correo para tu espacio; no vendemos datos. Todo está en el <a href="legal.html?lang=es">aviso legal y privacidad</a>.`:`We only keep your name and email for your space; we never sell data. Details in our <a href="legal.html?lang=en">legal notice and privacy policy</a>.`;
  else if(/cancel|baja|darme de baja|unsubscribe/.test(q))r=es?`Puedes cancelar Premium cuando quieras desde el enlace del recibo de Stripe que te llega por correo («Gestionar suscripción»). Si no lo encuentras, escríbenos a ${mail} y lo hacemos por ti.`:`You can cancel Premium anytime from the link in your Stripe receipt email ("Manage subscription"). If you can't find it, write to ${mail} and we'll do it for you.`;
  else if(/reembols|devolu|refund|money back/.test(q))r=es?`Escríbenos a ${mail} con el correo con el que pagaste y lo revisamos personalmente.`:`Write to ${mail} with the email you paid with and we'll review it personally.`;
  else if(/factura|invoice|recibo|receipt/.test(q))r=es?`Stripe te envía el recibo por correo en cada pago. Si necesitas factura con tus datos de empresa, pídela a ${mail}.`:`Stripe emails you a receipt for every payment. If you need an invoice with your company details, ask ${mail}.`;
  else if(/extranjer|foreign|no resid|non.?resid|residen|nie|itin|ein/.test(q))r=(es?'Lo que necesitas según dónde abras la empresa:':'What you need depending on where you open the company:')+'<br>'+KEYS.residency.map(x=>`${x.flag} <b>${esc(x[lang])}</b>: ${esc(es?x.for_es:x.for_en)}`).join('<br>')+`<br><a href="#" onclick="go('claves','k-res');return false">${es?'Ver guía':'See guide'} →</a>`;
  else if(/donde abr|where.*(open|start|set up|incorporat)|mejor pais para (mi|la) empresa|best country.*compan|abrir.*empresa|open.*company/.test(q))r=KEYS.profiles.map(x=>`• ${esc(x[lang])} → <b>${esc((G?.jurisdictions||[]).find(j=>j.id===x.pick)?.[lang]||x.pick)}</b>`).join('<br>')+`<br><a href="#" onclick="go('claves','k-pais');return false">${es?'Ver comparativa':'See comparison'} →</a>`;
  else if(/lujo|luxury|premium brand|marca de lujo/.test(q))r=(es?'Lujo: precio alto y estable, margen alto por unidad y confianza impecable. Normal: precio competitivo y volumen.':'Luxury: high, stable price, high margin per unit and flawless trust. Regular: competitive price and volume.')+`<br><a href="#" onclick="go('claves','k-lujo');return false">${es?'Ver comparativa':'See comparison'} →</a>`;
  else if(/aliexpress|walmart|ebay|temu|tiktok shop|mas vend|best.?sell|se vende mas|sells? most|amazon/.test(q))r=KEYS.markets.map(s=>`• <a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.name)}</a> — ${esc(s[lang])}`).join('<br>');
  else if(/rentable|profitable|tienda online|online store|dropship/.test(q))r=KEYS.store[lang].map(x=>'• '+esc(x)).join('<br>')+`<br><a href="#" onclick="go('claves','k-tienda');return false">${es?'Ver guía':'See guide'} →</a>`;
  else if(/telegram/.test(q))r=es?'Con tu espacio gratis puedes conectar tu Telegram personal y recibir tu informe cada mañana en privado.':'With your free space you can connect your personal Telegram and get your report privately every morning.';
  else if(/contact|hablar con|human|soporte|support|atencion al cliente|customer service/.test(q))r=es?`Escríbenos a ${mail}: respondemos personalmente.`:`Write to ${mail}: a person will reply.`;
  if(!r){_aiQ=text;return _ans(text)}
  say(esc(text),'u');setTimeout(()=>say(r),250)};
Object.assign(T.es,{st_t:"De la idea a abrir tu negocio en 4 pasos",st1t:"Elige dónde y en qué sector",st1p:"Compara países y sectores con nuestro Índice de Viabilidad, calculado con datos oficiales.",st1b:"Ver el ranking",
st2t:"Haz tu plan de negocio gratis",st2p:"Tu idea y tus números en un formulario: viabilidad, mejores países, estructura legal y plan de acción.",st2b:"Crear mi plan gratis",
st3t:"Crea tu empresa",st3p:"LLC en EE. UU., S.L. en España, LTD en Reino Unido u OÜ en Estonia: pasos y formularios oficiales.",st3b:"Ver los pasos",
st4t:"Elige qué vender y empieza",st4p:"Productos más demandados por país, cómo vender en Amazon y calculadora de beneficio.",st4b:"Ver productos"});
Object.assign(T.en,{st_t:"From idea to open for business in 4 steps",st1t:"Choose where and in which sector",st1p:"Compare countries and sectors with our Viability Index, built on official data.",st1b:"See the ranking",
st2t:"Build your business plan for free",st2p:"Your idea and your numbers in one form: viability, best countries, legal structure and action plan.",st2b:"Create my free plan",
st3t:"Set up your company",st3p:"US LLC, Spanish S.L., UK LTD or Estonian OÜ: steps and official forms.",st3b:"See the steps",
st4t:"Pick what to sell and start",st4p:"Most-demanded products by country, how to sell on Amazon and a profit calculator.",st4b:"See products"});
SECTIONS.push('claves');
const _ra3=renderAll;renderAll=function(){_ra3();renderKeys();renderOffer();renderTrust()};
applyLang();
