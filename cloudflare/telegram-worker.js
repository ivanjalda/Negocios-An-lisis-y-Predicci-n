/**
 * NichoPro · Telegram personal por usuario (Cloudflare Worker, plan gratuito).
 *
 * Qué hace:
 *  - POST /link  {code,email,lang}  (lo llama la web desde «Mi espacio»): guarda el código 24 h.
 *  - POST /tg    (webhook del bot): /start <código> une el chat del usuario con su correo.
 *                /plan muestra su plan · /stop deja de enviar · cualquier otro texto = atención al cliente:
 *                se le responde y se reenvía al Telegram del dueño (OWNER_CHAT).
 *  - POST /chat {q,lang}: asistente Nico con IA gratuita de Cloudflare (solo temas de NichoPro).
 *  - GET /leads (con clave) y GET /baja?e=&t= (enlace firmado): boletín semanal gratis.
 *  - POST /subscribe {email,lang}: registro gratis de la web (correo solo en KV privado) + aviso al dueño.
 *  - Botón «🚫 No publicar» de la publicación diaria (solo el dueño) · GET /veto/AAAA-MM-DD → «si»/«no».
 *  - Todos los días (cron): manda a cada usuario su informe privado.
 *       Gratis  → top 3 oportunidades + enlace.
 *       Premium → top 10, demanda sin cubrir, 3 noticias y el informe diario completo.
 *    Premium se comprueba en Stripe por el correo (clave restringida de SOLO LECTURA).
 *
 * Los datos de los usuarios (correo, chat, plan) solo se guardan en Cloudflare KV (privado),
 * nunca en el repositorio público.
 *
 * Variables (Cloudflare → Worker → Settings):
 *   BOT_TOKEN (secreto) · WEBHOOK_SECRET (secreto) · STRIPE_KEY (secreto, restringida, solo lectura)
 *   OWNER_CHAT (chat del dueño) · SITE = https://nichopro.com
 *   KV namespace enlazado como USERS
 */
const SITE_DEF = "https://nichopro.com";
const CORS = { "Access-Control-Allow-Origin": "https://nichopro.com", "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "Content-Type" };

const TXT = {
  es: {
    hi: "¡Hola! Tu Telegram ya está conectado con NichoPro. Cada mañana recibirás aquí tu informe privado.",
    bad: "Ese enlace ha caducado. Vuelve a pulsar «Conectar mi Telegram» en Mi espacio de nichopro.com.",
    stop: "Hecho: ya no recibirás informes. Escribe /start desde la web cuando quieras volver.",
    plan: (p) => `Tu plan: ${p === "premium" ? "★ Premium" : "Gratis"}.` + (p === "premium" ? "" : "\nHazte Premium (5 €/mes): https://nichopro.com/#planes"),
    help: "Gracias, te hemos leído. Te respondemos aquí o por correo (info@nichopro.com) lo antes posible.",
    title: "📊 NichoPro · Tu informe de hoy",
    top: "Mejores oportunidades", gap: "Demanda sin cubrir", news: "Noticias clave",
    full: "Informe completo", more: "★ Con Premium recibes el top 10, la demanda sin cubrir, noticias y el informe completo: https://nichopro.com/#planes",
  },
  en: {
    hi: "Hi! Your Telegram is now connected to NichoPro. Every morning you'll get your private report here.",
    bad: "That link has expired. Tap “Connect my Telegram” again in My space at nichopro.com.",
    stop: "Done: you won't get reports anymore. Use /start from the website to come back.",
    plan: (p) => `Your plan: ${p === "premium" ? "★ Premium" : "Free"}.` + (p === "premium" ? "" : "\nGo Premium (€5/month): https://nichopro.com/#planes"),
    help: "Thanks, we got your message. We'll reply here or by email (info@nichopro.com) as soon as possible.",
    title: "📊 NichoPro · Your report today",
    top: "Top opportunities", gap: "Unmet demand", news: "Key news",
    full: "Full report", more: "★ Premium gets the top 10, unmet demand, news and the full report: https://nichopro.com/#planes",
  },
};

async function tg(env, method, body) {
  const r = await fetch(`https://api.telegram.org/bot${env.BOT_TOKEN}/${method}`, {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  });
  return r.json().catch(() => ({}));
}
const send = (env, chat, text) => tg(env, "sendMessage", { chat_id: chat, text, disable_web_page_preview: true });

async function isPremium(env, email) {
  if (!env.STRIPE_KEY || !email) return false;
  const h = { Authorization: `Bearer ${env.STRIPE_KEY}` };
  const c = await (await fetch(`https://api.stripe.com/v1/customers?limit=5&email=${encodeURIComponent(email)}`, { headers: h })).json().catch(() => ({}));
  for (const cu of c.data || []) {
    const s = await (await fetch(`https://api.stripe.com/v1/subscriptions?status=active&limit=5&customer=${cu.id}`, { headers: h })).json().catch(() => ({}));
    if ((s.data || []).length) return true;
  }
  return false;
}

async function handleUpdate(env, u) {
  // Botón «🚫 No publicar» de la publicación diaria: solo vale si lo pulsa el dueño.
  const cb = u.callback_query;
  if (cb && /^veto:\d{4}-\d{2}-\d{2}$/.test(cb.data || "") && String(cb.from && cb.from.id) === String(env.OWNER_CHAT)) {
    await env.USERS.put(cb.data, "1", { expirationTtl: 60 * 86400 });
    await tg(env, "answerCallbackQuery", { callback_query_id: cb.id, text: "Hecho: no se publicará." });
    if (cb.message) await tg(env, "editMessageText", { chat_id: cb.message.chat.id, message_id: cb.message.message_id, text: (cb.message.text || "") + "\n\n🚫 Cancelada: no se publicará." });
    return;
  }
  const m = u.message;
  if (!m || !m.chat || m.chat.type !== "private") return;
  const chat = String(m.chat.id), text = (m.text || "").trim();
  const key = `user:${chat}`;
  const user = JSON.parse((await env.USERS.get(key)) || "null");
  const L = TXT[(user && user.lang) || (m.from && (m.from.language_code || "").startsWith("es") ? "es" : "en")] || TXT.en;
  if (text.startsWith("/start")) {
    const code = text.split(/\s+/)[1] || "";
    const pend = code && JSON.parse((await env.USERS.get(`pend:${code}`)) || "null");
    if (!pend) return send(env, chat, L.bad);
    const lang = pend.lang === "en" ? "en" : "es";
    const plan = (await isPremium(env, pend.email)) ? "premium" : "free";
    await env.USERS.put(key, JSON.stringify({ email: pend.email, lang, plan, since: new Date().toISOString().slice(0, 10) }));
    await env.USERS.delete(`pend:${code}`);
    if (env.OWNER_CHAT) await send(env, env.OWNER_CHAT, `🆕 NichoPro: nuevo usuario en Telegram (${plan}).`);
    return send(env, chat, TXT[lang].hi + "\n\n" + TXT[lang].plan(plan));
  }
  if (!user) return send(env, chat, L.bad);
  if (text === "/stop") { await env.USERS.delete(key); return send(env, chat, L.stop); }
  if (text === "/plan") return send(env, chat, L.plan(user.plan));
  // Atención al cliente: lo que el chat de la web no resuelve llega aquí y se pasa al dueño.
  if (env.OWNER_CHAT) await send(env, env.OWNER_CHAT, `💬 NichoPro · cliente ${user.email} (${user.plan}):\n${text.slice(0, 1500)}`);
  return send(env, chat, L.help);
}

async function report(env, user, M, N) {
  const L = TXT[user.lang] || TXT.es, es = user.lang !== "en", prem = user.plan === "premium";
  const site = env.SITE || SITE_DEF, day = new Date().toISOString().slice(0, 10);
  const tops = (M.top_opportunities || []).slice(0, prem ? 10 : 3)
    .map((o, i) => `${i + 1}. ${es ? o.sector_es : o.sector_en} · ${es ? o.country_es : o.country_en} — ${o.score}`);
  let t = `${L.title}\n\n${L.top}:\n${tops.join("\n") || "Sin datos"}`;
  if (prem) {
    const gap = (M.unmet_demand || []).slice(0, 5).map((x) => `• ${es ? x.group_es : x.group_en} · ${es ? x.country_es : x.country_en} (${x.share}%)`);
    const news = (N.items || []).filter((x) => x.lang === user.lang).slice(0, 3).map((x) => `• ${x.title}\n  ${x.url}`);
    t += `\n\n${L.gap}:\n${gap.join("\n") || "Sin datos"}\n\n${L.news}:\n${news.join("\n") || "Sin datos"}\n\n${L.full}: ${site}/informes/${day}.html`;
  } else t += `\n\n${L.more}`;
  return t + `\n\n${site}`;
}

async function daily(env) {
  const site = env.SITE || SITE_DEF;
  const [M, N] = await Promise.all([
    fetch(`${site}/data/market_intelligence.json`).then((r) => r.json()).catch(() => ({})),
    fetch(`${site}/data/news.json`).then((r) => r.json()).catch(() => ({})),
  ]);
  let cursor, sent = 0, prem = 0;
  do {
    const page = await env.USERS.list({ prefix: "user:", cursor });
    for (const k of page.keys) {
      const user = JSON.parse((await env.USERS.get(k.name)) || "null");
      if (!user) continue;
      const plan = (await isPremium(env, user.email)) ? "premium" : "free";
      if (plan !== user.plan) { user.plan = plan; await env.USERS.put(k.name, JSON.stringify(user)); }
      const r = await send(env, k.name.slice(5), await report(env, user, M, N));
      if (r && r.ok) sent++; else if (r && r.error_code === 403) await env.USERS.delete(k.name); // el usuario bloqueó el bot
      if (plan === "premium") prem++;
    }
    cursor = page.list_complete ? null : page.cursor;
  } while (cursor);
  if (env.OWNER_CHAT) await send(env, env.OWNER_CHAT, `✅ NichoPro: informes enviados hoy ${sent} (Premium ${prem}).`);
}

// Asistente Nico con IA (Cloudflare Workers AI, plan gratuito). Solo habla de NichoPro y nunca inventa cifras.
const NICO = {
  es: "Eres Nico, el asistente de NichoPro (nichopro.com, de Community16 LLC, Nuevo México, EE. UU.). Respondes en español, cercano y breve (máximo 4 frases). " +
      "NichoPro ofrece: Índice de Viabilidad diario por país y sector con datos del Banco Mundial; guías para abrir empresa (LLC en EE. UU. siendo extranjero, mejor estado, Florida/Miami, Reino Unido, Estonia, España); qué vender online; noticias; plan de negocio automático; espacio gratis. " +
      "Planes: Gratis y Premium (5 €/mes, informe diario por correo y Telegram, se cancela cuando quieras). " +
      "Reglas: no inventes cifras, precios, plazos ni leyes; si no lo sabes, dilo y ofrece escribir a info@nichopro.com. No das asesoramiento legal, fiscal ni financiero: das información general y recomiendas un profesional. No hables de otros temas.",
  en: "You are Nico, NichoPro's assistant (nichopro.com, by Community16 LLC, New Mexico, USA). Reply in English, warm and brief (max 4 sentences). " +
      "NichoPro offers: a daily Viability Index by country and sector from World Bank data; guides to open a company (US LLC as a non-resident, best state, Florida/Miami, UK, Estonia, Spain); what to sell online; news; an automatic business plan; a free space. " +
      "Plans: Free and Premium (€5/month, daily report by email and Telegram, cancel anytime). " +
      "Rules: never invent figures, prices, deadlines or laws; if unsure, say so and offer info@nichopro.com. No legal, tax or financial advice: general information only, recommend a professional. Stay on topic.",
};

// Firma de los enlaces de baja (la misma que calcula scripts/boletin_semanal.py): HMAC-SHA256, 32 primeros caracteres.
async function firma(clave, texto) {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(clave), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(texto));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("").slice(0, 32);
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === "/evento" || url.pathname === "/resumen") return c16Analitica(req, env, url, env.USERS, "https://nichopro.com");
    if (req.method === "OPTIONS") return new Response(null, { headers: CORS });
    if (req.method === "POST" && url.pathname === "/link") {
      const b = await req.json().catch(() => ({}));
      if (!/^[a-f0-9]{18}$/.test(b.code || "") || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(b.email || "")) return new Response("bad", { status: 400, headers: CORS });
      await env.USERS.put(`pend:${b.code}`, JSON.stringify({ email: b.email.toLowerCase(), lang: b.lang === "en" ? "en" : "es" }), { expirationTtl: 86400 });
      return new Response("ok", { headers: CORS });
    }
    if (req.method === "POST" && url.pathname === "/chat") {
      const b = await req.json().catch(() => ({}));
      const q = String(b.q || "").slice(0, 500).trim(), lang = b.lang === "en" ? "en" : "es";
      if (!q || !env.AI) return new Response(JSON.stringify({ answer: null }), { headers: { ...CORS, "Content-Type": "application/json" } });
      try {
        const r = await env.AI.run("@cf/meta/llama-3.1-8b-instruct", { messages: [{ role: "system", content: NICO[lang] }, { role: "user", content: q }], max_tokens: 220 });
        const answer = String((r && r.response) || "").trim().slice(0, 900) || null;
        return new Response(JSON.stringify({ answer }), { headers: { ...CORS, "Content-Type": "application/json" } });
      } catch (e) {
        return new Response(JSON.stringify({ answer: null }), { headers: { ...CORS, "Content-Type": "application/json" } });
      }
    }
    if (req.method === "POST" && url.pathname === "/subscribe") {
      // Registro gratis desde «Mi espacio»: guarda el correo en privado (KV) y avisa al dueño una vez.
      const b = await req.json().catch(() => ({}));
      const email = String(b.email || "").toLowerCase().trim();
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return new Response("bad", { status: 400, headers: CORS });
      const key = `lead:${email}`;
      if (!(await env.USERS.get(key))) {
        await env.USERS.put(key, JSON.stringify({ lang: b.lang === "en" ? "en" : "es", since: new Date().toISOString().slice(0, 10) }));
        if (env.OWNER_CHAT) await send(env, env.OWNER_CHAT, `🆕 NichoPro: nuevo registro gratis (${b.lang === "en" ? "inglés" : "español"}).`);
      }
      return new Response("ok", { headers: CORS });
    }
    if (req.method === "GET" && url.pathname === "/leads") {
      // Lista de registrados gratis para el boletín semanal (solo con la clave privada; nunca se publica).
      if (!env.ANALITICA_CLAVE || req.headers.get("Authorization") !== "Bearer " + env.ANALITICA_CLAVE) return new Response("no", { status: 403 });
      const out = [];
      let cursor;
      do {
        const page = await env.USERS.list({ prefix: "lead:", cursor });
        for (const k of page.keys) {
          const d = JSON.parse((await env.USERS.get(k.name)) || "{}");
          if (!d.baja) out.push({ email: k.name.slice(5), lang: d.lang === "en" ? "en" : "es" });
        }
        cursor = page.list_complete ? null : page.cursor;
      } while (cursor);
      return new Response(JSON.stringify({ leads: out }), { headers: { "Content-Type": "application/json" } });
    }
    if (req.method === "GET" && url.pathname === "/baja") {
      // Baja del boletín con un clic: el enlace lleva una firma propia de cada correo.
      const email = String(url.searchParams.get("e") || "").toLowerCase().trim(), tok = url.searchParams.get("t") || "";
      const ok = env.ANALITICA_CLAVE && email && tok === (await firma(env.ANALITICA_CLAVE, email));
      if (ok) {
        const key = `lead:${email}`, d = JSON.parse((await env.USERS.get(key)) || "{}");
        d.baja = new Date().toISOString().slice(0, 10);
        await env.USERS.put(key, JSON.stringify(d));
      }
      const msg = ok ? "Listo: ya no recibirás el boletín de NichoPro. / Done: you will no longer receive the NichoPro newsletter."
                     : "Enlace no válido. Escríbenos a info@nichopro.com. / Invalid link. Write to info@nichopro.com.";
      return new Response(`<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>NichoPro</title><p style="font:16px system-ui;padding:24px">${msg}</p>`,
                          { headers: { "Content-Type": "text/html; charset=utf-8" } });
    }
    if (req.method === "POST" && url.pathname === "/tg") {
      if (req.headers.get("X-Telegram-Bot-Api-Secret-Token") !== env.WEBHOOK_SECRET) return new Response("no", { status: 403 });
      await handleUpdate(env, await req.json().catch(() => ({})));
      return new Response("ok");
    }
    const v = url.pathname.match(/^\/veto\/(\d{4}-\d{2}-\d{2})$/);
    if (v) return new Response((await env.USERS.get(`veto:${v[1]}`)) ? "si" : "no", { headers: { "Access-Control-Allow-Origin": "*" } });
    return new Response("NichoPro Telegram", { status: 200 });
  },
  async scheduled(_e, env, ctx) { ctx.waitUntil(daily(env)); },
};

// ================= ANALÍTICA ANÓNIMA CON CONSENTIMIENTO (kit Community16) =================
// Rutas: POST /evento (lo manda analitica.js solo si la persona pulsa «Aceptar») y
//        GET /resumen?dias=14 (solo con la clave ANALITICA_CLAVE; la lee el motor semanal).
// Guarda solo contadores por día en el espacio KV que ya tiene este worker (clave "an:AAAA-MM-DD").
// No guarda IP, ni cookies, ni datos personales, ni el texto que escribe nadie.
const C16_EVENTOS = ["pagina_vista", "registro", "clic_premium", "pago", "registro_abandonado", "estado_online", "estado_miami", "estado_texas", "estado_inversores"];
const C16_ORIGENES = ["directo", "buscador", "social", "otro", "interno"];

async function c16Analitica(req, env, url, kv, site) {
  const cors = { "Access-Control-Allow-Origin": site, "Access-Control-Allow-Methods": "POST, GET, OPTIONS", "Access-Control-Allow-Headers": "Content-Type, Authorization" };
  const fin = (txt, status) => new Response(txt, { status, headers: cors });
  if (!kv) return fin("sin almacenamiento", 503);
  if (url.pathname === "/evento" && req.method === "POST") {
    const origen = req.headers.get("Origin") || "";
    if (origen !== site && origen !== site.replace("://", "://www.")) return fin("no", 403);
    let b;
    try { b = JSON.parse((await req.text()).slice(0, 600)); } catch (e) { return fin("mal", 400); }
    if (!b || C16_EVENTOS.indexOf(b.e) < 0) return fin("mal", 400);
    const dia = new Date().toISOString().slice(0, 10), clave = "an:" + dia;
    let d;
    try { d = JSON.parse((await kv.get(clave)) || "{}"); } catch (e) { d = {}; }
    d.e = d.e || {}; d.p = d.p || {}; d.o = d.o || {}; d.c = d.c || {};
    d.e[b.e] = (d.e[b.e] || 0) + 1;
    if (b.e === "pagina_vista") {
      if (/^\/[A-Za-z0-9._~\-\/]{0,119}$/.test(b.p || "") && (d.p[b.p] || Object.keys(d.p).length < 300)) d.p[b.p] = (d.p[b.p] || 0) + 1;
      if (C16_ORIGENES.indexOf(b.o) >= 0) d.o[b.o] = (d.o[b.o] || 0) + 1;
      if (/^social-\d{4}-\d{2}-\d{2}$/.test(b.c || "")) d.c[b.c] = (d.c[b.c] || 0) + 1;
    }
    await kv.put(clave, JSON.stringify(d), { expirationTtl: 60 * 60 * 24 * 400 });
    return fin(null, 204);
  }
  if (url.pathname === "/resumen" && req.method === "GET") {
    if (!env.ANALITICA_CLAVE || req.headers.get("Authorization") !== "Bearer " + env.ANALITICA_CLAVE) return fin("no", 403);
    const n = Math.min(31, Math.max(1, parseInt(url.searchParams.get("dias") || "14", 10) || 14));
    const dias = {};
    for (let i = 0; i < n; i++) {
      const dia = new Date(Date.now() - i * 864e5).toISOString().slice(0, 10);
      const raw = await kv.get("an:" + dia);
      if (!raw) continue;
      let d; try { d = JSON.parse(raw); } catch (e) { continue; }
      dias[dia] = { eventos: d.e || {}, paginas: d.p || {}, origenes: d.o || {}, campanas: d.c || {} };
    }
    return new Response(JSON.stringify({ dias }), { status: 200, headers: { ...cors, "content-type": "application/json" } });
  }
  return fin("no", 404);
}
