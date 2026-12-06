/**
 * NichoPro · Telegram personal por usuario (Cloudflare Worker, plan gratuito).
 *
 * Qué hace:
 *  - POST /link  {code,email,lang}  (lo llama la web desde «Mi espacio»): guarda el código 24 h.
 *  - POST /tg    (webhook del bot): /start <código> une el chat del usuario con su correo.
 *                /plan muestra su plan · /stop deja de enviar · cualquier otro texto = atención al cliente:
 *                se le responde y se reenvía al Telegram del dueño (OWNER_CHAT).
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

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (req.method === "OPTIONS") return new Response(null, { headers: CORS });
    if (req.method === "POST" && url.pathname === "/link") {
      const b = await req.json().catch(() => ({}));
      if (!/^[a-f0-9]{18}$/.test(b.code || "") || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(b.email || "")) return new Response("bad", { status: 400, headers: CORS });
      await env.USERS.put(`pend:${b.code}`, JSON.stringify({ email: b.email.toLowerCase(), lang: b.lang === "en" ? "en" : "es" }), { expirationTtl: 86400 });
      return new Response("ok", { headers: CORS });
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
