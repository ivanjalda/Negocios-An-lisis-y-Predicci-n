/* NichoPro · Nico, asistente ligero para las guías (en/, es/, guias/, informes/). ES/EN.
   Responde lo esencial, lleva al espacio gratis o a Premium y pasa a info@nichopro.com lo que no sabe. */
(function () {
  var es = (document.documentElement.lang || "en").slice(0, 2) === "es";
  var root = new Array(Math.max(0, location.pathname.split("/").length - 2) + 1).join("../");
  var L = es ? "es" : "en";
  var PAY = "https://buy.stripe.com/7sYbJ2cnqcKU1Ma7mu1gZ2K?locale=" + L;
  var T = es ? {
    n: "Nico · asistente de NichoPro", hi: "¡Hola! Soy Nico 👋 ¿Te ayudo con esta guía o a elegir país, empresa o plan?",
    q: ["¿Cómo empiezo?", "¿Qué estado me conviene?", "¿Qué plan me conviene?", "Soy extranjero, ¿qué necesito?", "Hablar con una persona"],
    ph: "Escribe tu pregunta…", send: "Enviar"
  } : {
    n: "Nico · NichoPro assistant", hi: "Hi! I'm Nico 👋 Can I help with this guide or with choosing a country, company or plan?",
    q: ["How do I start?", "Which state suits me?", "Which plan suits me?", "I'm a foreigner, what do I need?", "Talk to a person"],
    ph: "Type your question…", send: "Send"
  };
  var A = function (q) {
    q = q.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
    if (/empiezo|empezar|start/.test(q)) return es
      ? '1️⃣ Crea tu <a href="' + root + '?lang=es#espacio">espacio gratis</a>. 2️⃣ Mira el <a href="' + root + '?lang=es#mercado">ranking de hoy</a>. 3️⃣ Genera tu <a href="' + root + '?lang=es#plan">plan de negocio</a>.'
      : '1️⃣ Create your <a href="' + root + '?lang=en#espacio">free space</a>. 2️⃣ Check <a href="' + root + '?lang=en#mercado">today\'s ranking</a>. 3️⃣ Generate your <a href="' + root + '?lang=en#plan">business plan</a>.';
    if (/plan|premium|precio|price|pagar|pay/.test(q)) return es
      ? '<b>Gratis</b>: ranking, guías y plan de negocio. <b>Premium</b> (5 €/mes): tu informe personal cada mañana por correo y Telegram; pago seguro con Stripe y cancelas cuando quieras. <a href="' + root + 'data/email_preview.html" target="_blank" rel="noopener">Ver ejemplo</a> · <a href="' + PAY + '">Hazte Premium</a>'
      : '<b>Free</b>: rankings, guides and business plan. <b>Premium</b> (€5/month): your personal report every morning by email and Telegram; secure Stripe payment, cancel anytime. <a href="' + root + 'data/email_preview_en.html" target="_blank" rel="noopener">See a sample</a> · <a href="' + PAY + '">Go Premium</a>';
    if (/extranjer|foreign|non.?resid|ein|itin|ssn/.test(q)) return es
      ? 'Para una LLC en EE. UU. sin vivir allí: agente registrado en el estado, alta en línea y EIN (sin SSN, formulario SS-4 por teléfono, fax o correo). <a href="' + root + 'es/llc-estados-unidos-extranjero.html">Guía completa</a>'
      : 'For a US LLC without living there: a registered agent in the state, online filing and an EIN (no SSN: Form SS-4 by phone, fax or mail). <a href="' + root + 'en/us-llc-non-resident.html">Full guide</a>';
    if (/que estado|which state|mejor estado|best state|wyoming|delaware|nuevo mexico|new mexico|texas/.test(q)) return es
      ? 'Vives fuera y vendes online → <b>Nuevo México</b> o Wyoming · Miami → <b>Florida</b> · Texas → <b>Texas</b> · inversores → <b>Delaware</b>. <a href="' + root + 'es/mejor-estado-para-abrir-llc.html">Los 5 estados comparados</a>'
      : 'Live abroad and sell online → <b>New Mexico</b> or Wyoming · Miami → <b>Florida</b> · Texas → <b>Texas</b> · investors → <b>Delaware</b>. <a href="' + root + 'en/best-state-to-form-llc.html">All 5 states compared</a>';
    if (/florida|miami/.test(q)) return '<a href="' + root + (es ? 'es/abrir-llc-florida-miami.html">Guía de LLC en Florida (Miami)' : 'en/florida-llc-miami.html">Florida LLC (Miami) guide') + "</a>";
    if (/vender|sell|producto|product|amazon/.test(q)) return '<a href="' + root + (es ? 'es/que-vender-online.html">Qué vender online' : 'en/what-to-sell-online.html">What to sell online') + "</a> · " + '<a href="' + root + (es ? 'es/vender-en-amazon-usa-desde-fuera.html">Vender en Amazon' : 'en/sell-on-amazon-us-from-abroad.html">Sell on Amazon') + "</a>";
    return es ? 'Te responde una persona en <a href="mailto:info@nichopro.com">info@nichopro.com</a>. También puedes ver todas las <a href="' + root + '?lang=es#claves">guías clave</a>.'
      : 'A person will reply at <a href="mailto:info@nichopro.com">info@nichopro.com</a>. You can also browse all <a href="' + root + '?lang=en#claves">key guides</a>.';
  };
  var css = "#nico-b{position:fixed;right:18px;bottom:18px;z-index:60;width:58px;height:58px;border-radius:50%;border:none;cursor:pointer;background:#2fd4a7;color:#04120d;font-size:26px;box-shadow:0 8px 24px rgba(0,0,0,.35)}" +
    "#nico{position:fixed;right:18px;bottom:88px;z-index:60;width:min(360px,calc(100vw - 36px));max-height:70vh;display:none;flex-direction:column;background:#111821;color:#e6edf3;border:1px solid #223041;border-radius:16px;overflow:hidden;font:14px/1.5 system-ui,sans-serif}" +
    "#nico.on{display:flex}#nico .h{display:flex;gap:10px;align-items:center;padding:12px;border-bottom:1px solid #223041}#nico .h img{width:30px;height:30px;border-radius:8px}" +
    "#nico .m{flex:1;overflow:auto;padding:12px;display:flex;flex-direction:column;gap:8px}#nico .x{padding:8px 10px;border-radius:12px;background:#0b0f14}#nico .u{align-self:flex-end;background:#1b2a38}" +
    "#nico .q{display:flex;flex-wrap:wrap;gap:6px;padding:0 12px 8px}#nico .q button{background:#0b0f14;color:#e6edf3;border:1px solid #223041;border-radius:999px;padding:5px 10px;cursor:pointer;font-size:12px}" +
    "#nico form{display:flex;gap:6px;padding:10px;border-top:1px solid #223041}#nico input{flex:1;background:#0b0f14;color:#e6edf3;border:1px solid #223041;border-radius:10px;padding:8px}#nico form button{background:#2fd4a7;border:none;border-radius:10px;padding:8px 12px;font-weight:700;cursor:pointer}#nico a{color:#4da3ff}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  var b = document.createElement("button"); b.id = "nico-b"; b.setAttribute("aria-label", T.n); b.textContent = "💬";
  var w = document.createElement("div"); w.id = "nico"; w.setAttribute("role", "dialog"); w.setAttribute("aria-label", T.n);
  w.innerHTML = '<div class="h"><img src="' + root + 'assets/logo.svg" alt=""><strong>' + T.n + '</strong></div><div class="m" aria-live="polite"></div><div class="q"></div><form><input aria-label="' + T.ph + '" placeholder="' + T.ph + '"><button>' + T.send + "</button></form>";
  document.body.appendChild(b); document.body.appendChild(w);
  var m = w.querySelector(".m");
  var say = function (h, u) { var d = document.createElement("div"); d.className = "x" + (u ? " u" : ""); if (u) d.textContent = h; else d.innerHTML = h; m.appendChild(d); m.scrollTop = m.scrollHeight; };
  var ask = function (q) { if (!q.trim()) return; say(q, true); setTimeout(function () { say(A(q)); }, 200); };
  T.q.forEach(function (q) { var x = document.createElement("button"); x.type = "button"; x.textContent = q; x.onclick = function () { ask(q); }; w.querySelector(".q").appendChild(x); });
  w.querySelector("form").onsubmit = function (e) { e.preventDefault(); var i = w.querySelector("input"); ask(i.value); i.value = ""; };
  b.onclick = function () { w.classList.toggle("on"); if (!m.children.length) say(T.hi); };
})();
