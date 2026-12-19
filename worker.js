const ALLOWED_ORIGIN = "https://khazaneh68-afk.github.io";
const MODEL = "openai/gpt-oss-20b";

function headers(origin) {
  return {
    "Access-Control-Allow-Origin": origin === ALLOWED_ORIGIN ? ALLOWED_ORIGIN : "null",
    "Access-Control-Allow-Methods": "POST, GET, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Vary": "Origin",
    "Content-Type": "application/json; charset=utf-8"
  };
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const cors = headers(origin);

    if (request.method === "OPTIONS") {
      if (origin !== ALLOWED_ORIGIN) return new Response("Forbidden", { status: 403 });
      return new Response(null, { status: 204, headers: cors });
    }

    const url = new URL(request.url);
    if (request.method === "GET" && url.pathname === "/") {
      return Response.json({ name: "DAVID PRIME Gateway", status: "online" }, { headers: cors });
    }

    if (origin !== ALLOWED_ORIGIN) {
      return Response.json({ error: "Origin not allowed." }, { status: 403, headers: cors });
    }
    if (request.method !== "POST" || url.pathname !== "/chat") {
      return Response.json({ error: "Not found." }, { status: 404, headers: cors });
    }
    if (!env.GROQ_API_KEY) {
      return Response.json({ error: "Server is missing GROQ_API_KEY secret." }, { status: 503, headers: cors });
    }

    let body;
    try {
      const raw = await request.text();
      if (raw.length > 24000) {
        return Response.json({ error: "Message payload is too large." }, { status: 413, headers: cors });
      }
      body = JSON.parse(raw);
    } catch {
      return Response.json({ error: "Invalid JSON body." }, { status: 400, headers: cors });
    }

    if (!Array.isArray(body.messages) || body.messages.length < 1 || body.messages.length > 14) {
      return Response.json({ error: "Expected 1–14 chat messages." }, { status: 400, headers: cors });
    }

    if (body.messages.some((item) =>
      !item || !["system", "user", "assistant"].includes(item.role) || typeof item.content !== "string"
    )) {
      return Response.json({ error: "Invalid message format." }, { status: 400, headers: cors });
    }
    const messages = body.messages.map((item) => ({
      role: item.role,
      content: item.content.slice(0, 10000)
    }));

    try {
      const upstream = await fetch("https://api.groq.com/openai/v1/chat/completions", {
        method: "POST",
        headers: {
          "Authorization": "Bearer " + env.GROQ_API_KEY,
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          model: MODEL,
          messages,
          max_tokens: 1200,
          temperature: 0.6
        })
      });
      const result = await upstream.json();
      if (!upstream.ok) {
        return Response.json(
          { error: result?.error?.message || "Model provider returned an error." },
          { status: upstream.status, headers: cors }
        );
      }
      const reply = result?.choices?.[0]?.message?.content;
      if (typeof reply !== "string" || !reply.trim()) {
        return Response.json({ error: "Model returned an empty response." }, { status: 502, headers: cors });
      }
      return Response.json({ reply }, { headers: cors });
    } catch (error) {
      return Response.json({ error: "Gateway error: " + error.message }, { status: 502, headers: cors });
    }
  }
};