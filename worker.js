// DAVID PRIME — provider-neutral OpenAI-compatible gateway
// Configure these as Cloudflare Worker secrets/variables:
// AI_BASE_URL  e.g. https://api.example.com/v1
// AI_API_KEY   secret; never place it in the browser or repository
// AI_MODEL     provider model identifier
// Optional: AI_MAX_TOKENS (default 1200)

const ALLOWED_ORIGIN = "https://khazaneh68-afk.github.io";
const MAX_BODY_BYTES = 24000;
const MAX_MESSAGES = 14;

function corsHeaders(origin) {
  return {
    "Access-Control-Allow-Origin": origin === ALLOWED_ORIGIN ? ALLOWED_ORIGIN : "null",
    "Access-Control-Allow-Methods": "POST, GET, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Vary": "Origin"
  };
}

function json(data, status, cors) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { ...cors, "Content-Type": "application/json; charset=utf-8" }
  });
}

function validBaseUrl(value) {
  try {
    const u = new URL(value);
    return u.protocol === "https:" && !u.username && !u.password;
  } catch {
    return false;
  }
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const cors = corsHeaders(origin);
    const url = new URL(request.url);

    if (request.method === "OPTIONS") {
      if (origin !== ALLOWED_ORIGIN) return new Response("Forbidden", { status: 403 });
      return new Response(null, { status: 204, headers: cors });
    }

    if (request.method === "GET" && url.pathname === "/") {
      return json({ name: "DAVID PRIME Gateway", status: "online", providerConfigured: Boolean(env.AI_BASE_URL && env.AI_API_KEY && env.AI_MODEL) }, 200, cors);
    }

    if (origin !== ALLOWED_ORIGIN) return json({ error: "Origin not allowed." }, 403, cors);
    if (request.method !== "POST" || url.pathname !== "/chat") return json({ error: "Not found." }, 404, cors);

    if (!env.AI_BASE_URL || !env.AI_API_KEY || !env.AI_MODEL) {
      return json({ error: "Gateway is not configured. Set AI_BASE_URL, AI_API_KEY, and AI_MODEL on the server." }, 503, cors);
    }
    if (!validBaseUrl(env.AI_BASE_URL)) {
      return json({ error: "AI_BASE_URL must be a valid HTTPS URL." }, 500, cors);
    }

    let body;
    try {
      const raw = await request.text();
      if (new TextEncoder().encode(raw).byteLength > MAX_BODY_BYTES) {
        return json({ error: "Message payload is too large." }, 413, cors);
      }
      body = JSON.parse(raw);
    } catch {
      return json({ error: "Invalid JSON body." }, 400, cors);
    }

    if (!Array.isArray(body.messages) || body.messages.length < 1 || body.messages.length > MAX_MESSAGES) {
      return json({ error: "Expected 1–14 chat messages." }, 400, cors);
    }
    if (body.messages.some(item =>
      !item || !["system", "user", "assistant"].includes(item.role) ||
      typeof item.content !== "string"
    )) {
      return json({ error: "Invalid message format." }, 400, cors);
    }

    const messages = body.messages.map(item => ({
      role: item.role,
      content: item.content.slice(0, 10000)
    }));

    const base = env.AI_BASE_URL.replace(/\/+$/, "");
    const endpoint = base.endsWith("/chat/completions")
      ? base
      : base + "/chat/completions";

    try {
      const upstream = await fetch(endpoint, {
        method: "POST",
        headers: {
          "Authorization": "Bearer " + env.AI_API_KEY,
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          model: env.AI_MODEL,
          messages,
          max_tokens: Number(env.AI_MAX_TOKENS) > 0 ? Math.min(Number(env.AI_MAX_TOKENS), 4000) : 1200,
          temperature: 0.6
        })
      });

      const result = await upstream.json().catch(() => ({}));
      if (!upstream.ok) {
        return json({ error: result?.error?.message || "Configured model server returned an error.", providerStatus: upstream.status }, upstream.status >= 400 && upstream.status < 600 ? upstream.status : 502, cors);
      }

      const reply = result?.choices?.[0]?.message?.content;
      if (typeof reply !== "string" || !reply.trim()) {
        return json({ error: "Model server returned an empty or unsupported response." }, 502, cors);
      }
      return json({ reply }, 200, cors);
    } catch {
      return json({ error: "Could not reach the configured model server." }, 502, cors);
    }
  }
};
