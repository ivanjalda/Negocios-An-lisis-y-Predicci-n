Object.assign(T.es,{t_plan:"Plan de negocio",t_prod:"Productos y Amazon",t_serv:"Servicios",t_setup:"Crear empresa",
m_zonas:"Zonas más rentables",e_pasos:"Paso a paso",partners_t:"Nuestras webs y tiendas",partners_p:"Más herramientas de Community16",visit:"Visitar",
feat:"Noticia destacada",zone:"Zona",countries_n:"Países",best_country:"Mejor país",top_sector:"Sector más fuerte",
pl_title:"Crea tu plan de negocio",pl_lead:"Rellena el formulario y te preparamos un plan con datos oficiales: viabilidad, mejores países, estructura legal, números y pasos a seguir.",
f_idea:"Tu idea de negocio",f_idea_ph:"Ej.: tienda online de accesorios para mascotas",f_sector:"Tipo de negocio",f_country:"País donde quieres operar",f_res:"¿Resides en ese país?",f_res_y:"Sí, resido allí",f_res_n:"No, vivo en otro país",
f_channel:"Canal",f_online:"Online",f_local:"Local",f_both:"Online y local",f_budget:"Inversión inicial (€)",f_price:"Precio de venta (€)",f_cost:"Coste por venta (€)",f_fixed:"Gastos fijos al mes (€)",f_units:"Ventas al mes (unidades)",
f_go:"Generar mi plan",f_print:"Imprimir o guardar en PDF",f_save:"Guardar en Mi espacio",saved:"Plan guardado en Mi espacio",
p_sum:"1. Resumen",p_alt:"2. Mejores países para este negocio",p_dem:"3. Qué demanda ese país",p_legal:"4. Estructura legal recomendada",p_num:"5. Tus números",p_act:"6. Plan de acción",
margin:"Margen por venta",gross:"Beneficio bruto al mes",net:"Beneficio neto al mes",be:"Punto de equilibrio",units:"ventas al mes",payback:"Recuperas la inversión en",months:"meses",
prod_buy:"Productos que más compra",serv_buy:"Servicios que más compra",see_steps:"Ver pasos y formularios",
legal_es:"Sociedad Limitada (S.L.) en España",legal_uk:"LTD en Reino Unido",legal_ee:"OÜ en Estonia",legal_us:"LLC en Estados Unidos",
legal_other:"Constituye la empresa en el registro mercantil oficial de ese país, o vende allí con una LLC de EE. UU. o una OÜ de Estonia si operas solo online.",
nonres_note:"Como no resides allí, necesitarás identificación fiscal de extranjero y, en muchos casos, un representante o agente local.",
act30:"Días 1–30",act60:"Días 31–60",act90:"Días 61–90",
pr_dem:"Más demandados por país",pr_amz:"Más vendidos en Amazon",pr_how:"Cómo publicar en Amazon",pr_src:"Dónde conseguir productos",pr_mk:"Otros marketplaces",
amz_lead:"Listas oficiales de Amazon, actualizadas por Amazon cada hora: los más vendidos y los que más suben hoy.",best:"Más vendidos",movers:"Los que más suben",sell:"Vender aquí",
sv_dem:"Servicios más demandados",sv_how:"Cómo venderlos",sv_pl:"Dónde ofrecerlos",sv_lead:"Peso de cada tipo de servicio en lo que compra cada país al exterior (datos oficiales del Banco Mundial).",
steps_lead:"Elige dónde crear tu empresa y sigue los pasos con los formularios y enlaces oficiales.",form:"Formulario",for:"Para",
my_plans:"Mis planes de negocio",open_plan:"Abrir",no_plans:"Aún no has guardado planes."});
Object.assign(T.en,{t_plan:"Business plan",t_prod:"Products & Amazon",t_serv:"Services",t_setup:"Start a company",
m_zonas:"Most profitable regions",e_pasos:"Step by step",partners_t:"Our websites and stores",partners_p:"More tools from Community16",visit:"Visit",
feat:"Featured story",zone:"Region",countries_n:"Countries",best_country:"Best country",top_sector:"Strongest sector",
pl_title:"Build your business plan",pl_lead:"Fill in the form and we'll prepare a plan with official data: viability, best countries, legal structure, numbers and next steps.",
f_idea:"Your business idea",f_idea_ph:"E.g. online store for pet accessories",f_sector:"Business type",f_country:"Country where you want to operate",f_res:"Do you live in that country?",f_res_y:"Yes, I live there",f_res_n:"No, I live elsewhere",
f_channel:"Channel",f_online:"Online",f_local:"Local",f_both:"Online and local",f_budget:"Initial investment (€)",f_price:"Sale price (€)",f_cost:"Cost per sale (€)",f_fixed:"Fixed costs per month (€)",f_units:"Sales per month (units)",
f_go:"Generate my plan",f_print:"Print or save as PDF",f_save:"Save to My space",saved:"Plan saved to My space",
p_sum:"1. Summary",p_alt:"2. Best countries for this business",p_dem:"3. What that country demands",p_legal:"4. Recommended legal structure",p_num:"5. Your numbers",p_act:"6. Action plan",
margin:"Margin per sale",gross:"Gross profit per month",net:"Net profit per month",be:"Break-even",units:"sales per month",payback:"You recover the investment in",months:"months",
prod_buy:"Products it buys most",serv_buy:"Services it buys most",see_steps:"See steps and forms",
legal_es:"Limited company (S.L.) in Spain",legal_uk:"UK LTD",legal_ee:"Estonian OÜ",legal_us:"US LLC",
legal_other:"Register the company at that country's official business registry, or sell there with a US LLC or an Estonian OÜ if you only operate online.",
nonres_note:"As you don't live there, you'll need a foreigner tax ID and, in many cases, a local representative or agent.",
act30:"Days 1–30",act60:"Days 31–60",act90:"Days 61–90",
pr_dem:"Most demanded by country",pr_amz:"Amazon best sellers",pr_how:"How to sell on Amazon",pr_src:"Where to source products",pr_mk:"Other marketplaces",
amz_lead:"Official Amazon lists, updated by Amazon every hour: best sellers and today's biggest movers.",best:"Best sellers",movers:"Movers & Shakers",sell:"Sell here",
sv_dem:"Most demanded services",sv_how:"How to sell them",sv_pl:"Where to offer them",sv_lead:"Share of each service type in what each country buys from abroad (official World Bank data).",
steps_lead:"Choose where to set up your company and follow the steps with official forms and links.",form:"Form",for:"For",
my_plans:"My business plans",open_plan:"Open",no_plans:"No saved plans yet."});
SECTIONS.push('plan','productos','servicios');
let B=null,P=null,TR=null,plans=JSON.parse(load('pn-plans','[]')||'[]');
(function(){const st=document.createElement('style');st.textContent=`
.jchip{background:var(--panel);border:1px solid var(--line);color:var(--muted);border-radius:999px;padding:7px 14px;font-size:13px;cursor:pointer}
.jchip.on{background:color-mix(in srgb,var(--accent) 14%,var(--panel));color:var(--text);border-color:var(--accent)}
.nimg{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:10px;background:var(--panel2)}
.feat{display:grid;grid-template-columns:1.2fr 1fr;gap:18px;align-items:center;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:16px}
.feat img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:12px}
.partners{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}
.pcard{display:flex;gap:12px;align-items:center;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px;color:var(--text);transition:border-color .2s,transform .2s}
.pcard:hover{border-color:var(--accent);transform:translateY(-2px);text-decoration:none}
.pcard img{width:36px;height:36px;border-radius:8px;background:#fff;padding:3px}
#partners-band{border-top:1px solid var(--line);padding:26px 0;background:var(--bg)}
.fgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.fgrid label{display:flex;flex-direction:column;gap:6px;font-size:13px;color:var(--muted)}
.fgrid .wide{grid-column:1/-1}
.step{display:grid;grid-template-columns:38px 1fr auto;gap:12px;align-items:start;padding:14px 0;border-bottom:1px solid var(--line)}
.step:last-child{border-bottom:none}
.step .n{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:color-mix(in srgb,var(--accent) 18%,var(--panel));color:var(--accent);font-weight:800;font-family:var(--mono)}
.plan-out .card{margin-bottom:14px}
.kpi{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}
@media (max-width:900px){.feat{grid-template-columns:1fr}.fgrid{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.fgrid{grid-template-columns:1fr}.step{grid-template-columns:32px 1fr}.step .btn{grid-column:2}}
@media print{.clocks,header,nav.main,footer,#partners-band,#botBtn,#bot,.noprint{display:none!important}.section{display:none!important}#plan{display:block!important}body{background:#fff;color:#000}.card{break-inside:avoid}}
`;document.head.appendChild(st)})();
const fav=u=>{try{return 'https://www.google.com/s2/favicons?sz=64&domain='+new URL(u).hostname}catch(e){return ''}};
function newsCards(list){if(!N)return `<div class="empty"><p class="muted">${t('loading')}</p></div>`;if(!list.length)return `<div class="empty">${nd()}</div>`;
  return list.map(x=>`<article class="nitem">${x.image?`<a href="${esc(x.url)}" target="_blank" rel="noopener"><img class="nimg" loading="lazy" src="${esc(x.image)}" alt="" onerror="this.remove()"></a>`:''}<span class="tag blue" style="align-self:flex-start">${esc(t(CATN[x.cat]||'n0'))}</span><a href="${esc(x.url)}" target="_blank" rel="noopener">${esc(x.title)}</a><div class="meta"><span>${esc(x.source)}</span><span>${esc(x.date||'')}</span></div></article>`).join('')}
CATN.amazon='pr_amz';
function renderFeatured(){const el=document.getElementById('featured');if(!el||!N)return;const pics=(N.items||[]).filter(x=>x.lang===lang&&x.image);if(!pics.length){el.innerHTML='';return}
  const x=pics[new Date().getHours()%Math.min(pics.length,12)];
  el.innerHTML=`<div class="feat"><a href="${esc(x.url)}" target="_blank" rel="noopener"><img src="${esc(x.image)}" alt="" onerror="this.remove()"></a><div><span class="tag gold">${t('feat')}</span><h2 style="margin:10px 0"><a href="${esc(x.url)}" target="_blank" rel="noopener" style="color:var(--text)">${esc(x.title)}</a></h2><p class="muted">${esc(x.source)} · ${esc(x.date||'')}</p></div></div>`}
function renderPartners(){const html=P?`<div class="partners">${P.sites.map(s=>`<a class="pcard" href="${esc(s.url)}" target="_blank" rel="noopener"><img src="${fav(s.url)}" alt=""><div><strong>${esc(s.name)}</strong><div class="small muted">${esc(s[lang])}</div></div></a>`).join('')}</div>`:'';
  ['partnersHome','partnersBand'].forEach(id=>{const e=document.getElementById(id);if(e)e.innerHTML=html})}
function renderZones(){const el=document.getElementById('m-zonas');if(!el)return;if(!M?.regions){el.innerHTML=`<div class="empty">${nd()}</div>`;return}
  const sn=k=>{const s=M.sectors.find(x=>x.key===k);return s?s[lang]:'—'};
  el.innerHTML=`<div class="grid g3">${M.regions.map((r,i)=>`<div class="card"><div class="small muted">#${i+1} · ${t('zone')}</div><h3>${esc(r[lang])}</h3><div class="score" style="font-size:30px;color:var(--accent)">${fmt(r.index)}</div>
  <p>${t('best_country')}: <strong style="color:var(--text)">${esc(lang==='es'?r.best_es:r.best_en)}</strong> (${fmt(r.best_index)})</p><p>${t('top_sector')}: <strong style="color:var(--text)">${esc(sn(r.top_sector))}</strong></p><p class="small">${t('countries_n')}: ${r.countries}</p>
  ${M.sectors.map(s=>`<div style="display:grid;grid-template-columns:1fr 1.2fr;gap:8px;align-items:center;font-size:13px;margin-top:4px">${esc(s[lang])}${bar(r.sectors[s.key])}</div>`).join('')}</div>`).join('')}</div>`}
function stepsHtml(list){return list.map((s,i)=>`<div class="step"><span class="n">${i+1}</span><div><strong>${esc(s[lang])}</strong>${s['d_'+lang]?`<p class="muted" style="margin-top:4px">${esc(s['d_'+lang])}</p>`:''}${s.form&&s.form!=='—'?`<p class="small">${t('form')}: <span class="tag blue">${esc(s.form)}</span></p>`:''}</div>${s.url?`<a class="btn" href="${esc(s.url)}" target="_blank" rel="noopener">${t('official')} ↗</a>`:'<span></span>'}</div>`).join('')}
function renderSetupSteps(){const el=document.getElementById('e-pasos');if(!el||!B)return;const cur=window._jur||B.company_setup[0].id;
  const j=B.company_setup.find(x=>x.id===cur)||B.company_setup[0];
  el.innerHTML=`<p class="muted" style="margin-bottom:12px">${t('steps_lead')}</p><div class="subtabs">${B.company_setup.map(x=>`<button class="jchip ${x.id===j.id?'on':''}" onclick="window._jur='${x.id}';renderSetupSteps()">${x.flag} ${esc(x[lang])}</button>`).join('')}</div>
  <div class="card"><h3>${j.flag} ${esc(j[lang])}</h3><p><span class="tag ok">${t('for')}: ${esc(j['for_'+lang])}</span></p>${stepsHtml(j.steps)}</div>`}
function renderProducts(){const box=document.getElementById('productos');if(!box)return;
  const dem=document.getElementById('pr-dem');if(dem&&M){const cs=M.countries.filter(c=>c.imports.length).sort((a,b)=>(a.rank||999)-(b.rank||999));
    dem.innerHTML=`<p class="muted" style="margin-bottom:12px">${t('prod_lead')}</p><div class="grid g3">${cs.map(c=>`<div class="card"><div style="display:flex;justify-content:space-between"><h3>${esc(cname(c))}</h3>${starBtn('c:'+c.iso)}</div>${c.imports.map(p=>`<div style="font-size:13px;margin-top:6px">${esc(p[lang])}${bar(p.share)}</div>`).join('')}<p class="small" style="margin-top:6px">${t('source')}: World Bank · ${c.imports[0].year}</p></div>`).join('')}</div>`}
  if(!B)return;
  document.getElementById('pr-amz').innerHTML=`<p class="muted" style="margin-bottom:12px">${t('amz_lead')}</p><div class="grid g3">${B.amazon_bestsellers.map(a=>`<div class="card"><h3>${a.flag} ${esc(a.market)}</h3><div class="toolbar" style="margin-top:10px"><a class="btn primary" href="${esc(a.best)}" target="_blank" rel="noopener">${t('best')} ↗</a><a class="btn" href="${esc(a.movers)}" target="_blank" rel="noopener">${t('movers')} ↗</a><a class="btn" href="${esc(a.sell)}" target="_blank" rel="noopener">${t('sell')} ↗</a></div></div>`).join('')}</div>`;
  document.getElementById('pr-how').innerHTML=`<div class="card">${stepsHtml(B.amazon_steps)}</div><div class="toolbar" style="margin-top:12px">${B.amazon_bestsellers.slice(0,4).map(a=>`<a class="btn" href="${esc(a.sell)}" target="_blank" rel="noopener">${a.flag} ${t('sell')}: ${esc(a.market)} ↗</a>`).join('')}</div>`;
  document.getElementById('pr-src').innerHTML=`<div class="partners">${B.sourcing.map(s=>`<a class="pcard" href="${esc(s.url)}" target="_blank" rel="noopener"><img src="${fav(s.url)}" alt=""><div><strong>${esc(s.name)}</strong><div class="small muted">${esc(s['type_'+lang])}</div></div></a>`).join('')}</div>`;
  document.getElementById('pr-mk').innerHTML=`<div class="partners">${B.marketplaces.map(s=>`<a class="pcard" href="${esc(s.url)}" target="_blank" rel="noopener"><img src="${fav(s.url)}" alt=""><div><strong>${esc(s.name)}</strong><div class="small muted">${esc(s[lang])}</div></div></a>`).join('')}</div>`}
function renderServices(){const dem=document.getElementById('sv-dem');if(dem&&M){const cs=M.countries.filter(c=>c.services&&c.services.length).sort((a,b)=>(a.rank||999)-(b.rank||999));
    dem.innerHTML=`<p class="muted" style="margin-bottom:12px">${t('sv_lead')}</p>${cs.length?`<div class="grid g3">${cs.map(c=>`<div class="card"><h3>${esc(cname(c))}</h3>${c.services.map(p=>`<div style="font-size:13px;margin-top:6px">${esc(p[lang])}${bar(p.share)}</div>`).join('')}<p class="small" style="margin-top:6px">${t('source')}: World Bank · ${c.services[0].year}</p></div>`).join('')}</div>`:`<div class="empty">${nd()}<p class="muted">${lang==='es'?'El motor añadirá estos datos en su próxima actualización.':'The engine will add this data in its next update.'}</p></div>`}`}
  if(!B)return;
  document.getElementById('sv-how').innerHTML=`<div class="card">${stepsHtml(B.service_steps)}</div>`;
  document.getElementById('sv-pl').innerHTML=`<div class="partners">${B.service_platforms.map(s=>`<a class="pcard" href="${esc(s.url)}" target="_blank" rel="noopener"><img src="${fav(s.url)}" alt=""><div><strong>${esc(s.name)}</strong><div class="small muted">${esc(s[lang])}</div></div></a>`).join('')}</div>`}
function renderPlanForm(){const el=document.getElementById('planForm');if(!el||!M)return;const v=window._plan||{};
  const cOpts=M.countries.slice().sort((a,b)=>cname(a).localeCompare(cname(b))).map(c=>`<option value="${c.iso}" ${c.iso===(v.country||'ESP')?'selected':''}>${esc(cname(c))}</option>`).join('');
  const sOpts=M.sectors.map(s=>`<option value="${s.key}" ${s.key===v.sector?'selected':''}>${esc(s[lang])}</option>`).join('');
  const num=(id,lab,val)=>`<label>${t(lab)}<input id="${id}" type="number" min="0" step="any" value="${val}"></label>`;
  el.innerHTML=`<div class="card noprint"><form class="fgrid" onsubmit="makePlan(event)">
  <label class="wide">${t('f_idea')}<input id="fIdea" placeholder="${t('f_idea_ph')}" value="${esc(v.idea||'')}"></label>
  <label>${t('f_sector')}<select id="fSector">${sOpts}</select></label><label>${t('f_country')}<select id="fCountry">${cOpts}</select></label>
  <label>${t('f_res')}<select id="fRes"><option value="y">${t('f_res_y')}</option><option value="n" ${v.res==='n'?'selected':''}>${t('f_res_n')}</option></select></label>
  <label>${t('f_channel')}<select id="fChan"><option value="online">${t('f_online')}</option><option value="local" ${v.chan==='local'?'selected':''}>${t('f_local')}</option><option value="both" ${v.chan==='both'?'selected':''}>${t('f_both')}</option></select></label>
  ${num('fBudget','f_budget',v.budget??3000)}${num('fPrice','f_price',v.price??30)}${num('fCost','f_cost',v.cost??12)}${num('fFixed','f_fixed',v.fixed??400)}${num('fUnits','f_units',v.units??100)}
  <div class="wide"><button class="btn primary" style="padding:12px 20px">${t('f_go')}</button></div></form></div><div id="planOut" class="plan-out" style="margin-top:16px"></div>`;
  if(window._plan)drawPlan(window._plan)}
function makePlan(e){e.preventDefault();const g=id=>document.getElementById(id).value;
  window._plan={idea:g('fIdea').trim(),sector:g('fSector'),country:g('fCountry'),res:g('fRes'),chan:g('fChan'),budget:+g('fBudget')||0,price:+g('fPrice')||0,cost:+g('fCost')||0,fixed:+g('fFixed')||0,units:+g('fUnits')||0};
  drawPlan(window._plan);document.getElementById('planOut').scrollIntoView({behavior:'smooth'})}
function legalFor(p){const map={ESP:'es-sl',GBR:'uk-ltd',EST:'ee-ou',USA:'us-llc'};let id=map[p.country];
  if(!id&&p.chan==='online')id=p.res==='n'?'us-llc':null;const names={'es-sl':'legal_es','uk-ltd':'legal_uk','ee-ou':'legal_ee','us-llc':'legal_us'};return {id,name:id?t(names[id]):null}}
function drawPlan(p){const c=M.countries.find(x=>x.iso===p.country),s=M.sectors.find(x=>x.key===p.sector);if(!c||!s)return;
  const v=c.sectors[p.sector];const best=M.countries.filter(x=>x.sectors[p.sector]!=null).sort((a,b)=>b.sectors[p.sector]-a.sectors[p.sector]);const pos=best.findIndex(x=>x.iso===c.iso)+1;
  const m=p.price-p.cost,gross=m*p.units,net=gross-p.fixed,be=m>0?Math.ceil(p.fixed/m):null,pay=net>0?Math.ceil(p.budget/net):null;
  const lg=legalFor(p);const money=x=>fmt(x,0)+' €';const es=lang==='es';
  const online=p.chan!=='local',local=p.chan!=='online';
  const a30=[es?'Valida la idea: habla con 10 clientes y revisa la competencia':'Validate the idea: talk to 10 customers and check competitors',lg.id?(es?'Empieza a constituir la empresa (pasos abajo)':'Start forming the company (steps below)'):(es?'Constituye la empresa en el registro oficial del país':'Form the company at the country\'s official registry'),online?(es?'Elige proveedor y pide muestras':'Choose a supplier and order samples'):(es?'Busca local y permisos municipales':'Find premises and local permits')];
  const a60=[online?(es?'Abre tu tienda o cuenta de vendedor (Amazon, Shopify…)':'Open your store or seller account (Amazon, Shopify…)'):(es?'Acondiciona el local y contrata proveedores':'Fit out the premises and sign suppliers'),es?'Abre cuenta bancaria y pasarela de pago':'Open a bank account and payment gateway',es?'Prepara fotos, textos y precios':'Prepare photos, copy and prices'];
  const a90=[es?'Lanza con publicidad y redes sociales':'Launch with ads and social media',local?(es?'Date de alta en Google Business Profile':'Set up Google Business Profile'):(es?'Publica también en Google Shopping':'List on Google Shopping too'),es?`Objetivo: superar ${be??'—'} ventas al mes (punto de equilibrio)`:`Goal: exceed ${be??'—'} sales per month (break-even)`];
  const li=a=>`<ul style="margin-left:18px;color:var(--muted)">${a.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`;
  const legalCard=lg.id&&B?(()=>{const j=B.company_setup.find(x=>x.id===lg.id);return `<p><strong style="color:var(--text)">${esc(lg.name)}</strong></p>${p.res==='n'?`<p class="muted">${t('nonres_note')}</p>`:''}${stepsHtml(j.steps)}`})():`<p class="muted">${t('legal_other')}</p>${p.res==='n'?`<p class="muted">${t('nonres_note')}</p>`:''}<button class="btn noprint" onclick="go('estructura','e-pasos')">${t('see_steps')}</button>`;
  document.getElementById('planOut').innerHTML=`
  <div class="card"><div class="kicker">${esc(p.idea||s[lang])}</div><h2>${t('p_sum')}</h2><div class="kpi" style="margin-top:10px">
   <div class="stat"><div class="v" style="color:var(--accent)">${fmt(v)}</div><div class="l">${esc(s[lang])} · ${esc(cname(c))}</div></div>
   <div class="stat"><div class="v">${pos?pos+' / '+best.length:'—'}</div><div class="l">${t('rank')}</div></div>
   <div class="stat"><div class="v">${riskTag(c.risk)}</div><div class="l">${t('risk')}</div></div>
   <div class="stat"><div class="v">${esc(lang==='es'?c.region_es||'':c.region_en||'')}</div><div class="l">${t('zone')}</div></div></div></div>
  <div class="card"><h2>${t('p_alt')}</h2>${best.slice(0,5).map((x,i)=>`<div class="prow"><span class="n">${i+1}</span><span>${esc(cname(x))}</span><span class="score">${fmt(x.sectors[p.sector])}</span></div>`).join('')}</div>
  <div class="card"><h2>${t('p_dem')}</h2><div class="grid g2"><div><h3>${t('prod_buy')}</h3>${c.imports.map(x=>`<div style="font-size:13px;margin-top:6px">${esc(x[lang])}${bar(x.share)}</div>`).join('')||nd()}</div><div><h3>${t('serv_buy')}</h3>${(c.services||[]).map(x=>`<div style="font-size:13px;margin-top:6px">${esc(x[lang])}${bar(x.share)}</div>`).join('')||nd()}</div></div></div>
  <div class="card"><h2>${t('p_legal')}</h2>${legalCard}</div>
  <div class="card"><h2>${t('p_num')}</h2><div class="kpi"><div class="stat"><div class="v">${money(m)}</div><div class="l">${t('margin')}</div></div><div class="stat"><div class="v">${money(gross)}</div><div class="l">${t('gross')}</div></div>
   <div class="stat"><div class="v" style="color:${net>=0?'var(--accent)':'var(--bad)'}">${money(net)}</div><div class="l">${t('net')}</div></div><div class="stat"><div class="v">${be??'—'}</div><div class="l">${t('be')} (${t('units')})</div></div><div class="stat"><div class="v">${pay??'—'}</div><div class="l">${t('payback')} (${t('months')})</div></div></div></div>
  <div class="card"><h2>${t('p_act')}</h2><div class="grid g3"><div><h3>${t('act30')}</h3>${li(a30)}</div><div><h3>${t('act60')}</h3>${li(a60)}</div><div><h3>${t('act90')}</h3>${li(a90)}</div></div></div>
  <div class="toolbar noprint"><button class="btn primary" onclick="window.print()">${t('f_print')}</button><button class="btn" onclick="savePlan()">${t('f_save')}</button><button class="btn gold" onclick="go('planes')">★ Premium</button></div>`}
function savePlan(){if(!window._plan)return;const p=Object.assign({date:new Date().toISOString().slice(0,10)},window._plan);plans.unshift(p);plans=plans.slice(0,20);save('pn-plans',JSON.stringify(plans));alertBox(t('saved'))}
function alertBox(msg){const d=document.createElement('div');d.className='owner-banner';d.style.cssText='position:fixed;left:50%;bottom:90px;transform:translateX(-50%);z-index:60;box-shadow:var(--shadow)';d.textContent=msg;document.body.appendChild(d);setTimeout(()=>d.remove(),3000)}
function openPlan(i){window._plan=plans[i];go('plan');renderPlanForm()}
function renderMyPlans(){const box=document.getElementById('spaceBox');if(!box||!M)return;let el=document.getElementById('myPlans');if(!el){el=document.createElement('div');el.id='myPlans';el.className='card';el.style.marginTop='16px';box.appendChild(el)}
  el.innerHTML=`<h3>${t('my_plans')}</h3>${plans.length?plans.map((p,i)=>{const c=M.countries.find(x=>x.iso===p.country),s=M.sectors.find(x=>x.key===p.sector);return `<div class="prow"><span class="n">${i+1}</span><span>${esc(p.idea||(s?s[lang]:''))} · ${esc(c?cname(c):p.country)} <span class="small muted">${esc(p.date)}</span></span><button class="btn" onclick="openPlan(${i})">${t('open_plan')}</button></div>`}).join(''):`<p class="muted">${t('no_plans')}</p>`}`}
const _rs=renderSpace;renderSpace=function(){_rs();renderMyPlans()};
function renderHomeNews(){const el=document.getElementById('homeNews');if(!el||!N)return;const it=(N.items||[]).filter(x=>x.lang===lang);el.innerHTML=newsCards([...it.filter(x=>x.image),...it.filter(x=>!x.image)].slice(0,6))}
function renderExtra(){renderFeatured();renderHomeNews();renderPartners();renderZones();renderSetupSteps();renderProducts();renderServices();renderPlanForm()}
const _ra=renderAll;renderAll=function(){_ra();renderExtra()};
(async()=>{[B,P,TR]=await Promise.all([getJSON('data/business_guide.json'),getJSON('data/partners.json'),getJSON('data/trends.json')]);renderExtra()})();
setInterval(renderFeatured,600000);
setInterval(async()=>{const n=await getJSON('data/news.json');if(n&&n.updated!==N?.updated){N=n;renderNews();renderHome();renderFeatured()}},900000);
applyLang();
