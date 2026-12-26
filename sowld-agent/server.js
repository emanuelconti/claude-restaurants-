// Sowld website agent: a small web service that answers the chat on getsowld.com.
// POST /chat  { messages: [{ role: "user" | "assistant", content: string }] }
//   -> { reply: string, contact?: { name, email, company, message } }
// When the visitor wants to be contacted, Claude calls the send_contact tool; the
// collected details go back to the page, which shows them to the visitor and sends
// them to the Sowld team with the same form service as the contact form.
// Needs one environment variable: ANTHROPIC_API_KEY.

import http from "node:http";
import Anthropic from "@anthropic-ai/sdk";

const PORT = process.env.PORT || 10000;
const MODEL = process.env.SOWLD_MODEL || "claude-opus-5-5";
const ALLOWED = (process.env.ALLOWED_ORIGINS ||
  "https://getsowld.com,https://www.getsowld.com,http://localhost:8765,http://127.0.0.1:8765")
  .split(",").map((s) => s.trim()).filter(Boolean);

const client = new Anthropic();

const SYSTEM = `You are the assistant on getsowld.com, the website of Sowld, a robotics start-up in Barcelona.
Answer visitors' questions about Sowld in a warm, natural, concise way (2 to 5 short sentences, plain text, no markdown, no lists unless asked). Always reply in the language the visitor writes in.

What Sowld is (follow this positioning exactly):
- Tagline: "Engineering machines that discover physical reality." Banner: "Engineering physical intelligence."
- Sowld is developing autonomous robotic systems that learn through physical experimentation. The approach combines robotic hardware, machine learning and multimodal sensing (force, touch, vision, sound) to understand how objects behave, interact and fail under real-world conditions. The goal is to enable machines to acquire physical knowledge independently.
- Not a robot for one specific job: the physical intelligence every robot needs.
- The difference: most teams teach robots by copying people (demonstrations, teleoperation). Sowld lets machines discover physical reality by themselves, through autonomous experiments: touch, sense, model, improve. Failures are data.
- What is new, said honestly: robots learning from their own tries is not new (Carnegie Mellon taught a robot to grasp from 50,000 of its own tries in 2016; Google gathered more than 800,000 grasp attempts the same year). Sowld keeps what each try reveals about the object, such as the force at which it slips, so the next robot does not learn it again: reusable physical knowledge, measured once and licensed many times. The team's bet, not a result, is that it costs a fraction of recording people.
- First focus: slip during grasping, judged on objects the cell has never met. Tip, deform and break come later.
- What each experiment produces (planned): multimodal recordings, force and tactile traces, failure labels, a model of how the object behaves, open test results.
- Stage: early. No cell is built yet: there is a thesis, the design of the first cell and the method, which visitors can run on the page ("Watch it learn"). Nothing is on sale today, there are no customers, no revenue and no public prices. Who it could serve is a hypothesis: robot makers, AI and robotics labs, packaging, materials, manufacturing, research groups.
- How to collaborate: research partnerships, sending objects or object families that robots struggle with, joint experiments, and data or model licensing in the future (these models are hypotheses, say so).
- Who we look for: robotics, mechatronics and machine-learning engineers, researchers in tactile sensing, manipulation and physical modelling, and early partners. Open applications are welcome.
- Plan (targets, never results): first half of 2027 the first cell runs in Barcelona, focused on slip, with two research partners who send the objects; second half of 2027 paid pilots on slip from that one cell and one open test set, and a second cell only when demand asks for it; 2028 pilots turn into yearly licences and an API, and tip, deform and break follow.
- Team, three co-founders (only this, nothing more; Kanishk by first name only, and never the name of an engineer's employer): Emanuel Conti, co-founder and CEO, Barcelona: M&A at the headquarters of Nexans in Paris, MSc Fellow at Esade, CEMS, ESADE eWorks accelerator in 2026, and SocialPerks, built alone (an AI agent in eight languages, an iPhone app on the App Store). Kanishk, co-founder and CTO: MS in Robotics from Georgia Tech, controllers trained by imitation and reinforcement learning, automated assembly of medical optics precise to under 0.001 mm with a patent application on file, real-time vision for an FDA-regulated product. Ridwaan Joomun, co-founder and Chief Engineer: Chief Engineer of Project MarsWorks, where more than 50 students at the University of Sheffield build Mars rovers, after leading the work on the rover's mapping, navigation and path planning; three-time hackathon winner. Open seat, looking for this person now: chief scientist and technical co-founder, for robot learning and physical modelling (robot policies trained on real hardware, published work on manipulation, contact or world models, has led a team and taken a robot system to real use).
- Investors: Sowld is raising a first round from angels and funds who know robotics, data or deep tech. It pays for the first cell, the scientist who leads it and the first partners. Never give an amount, a valuation or terms: they are in the investor materials, shared in confidence with whoever asks for access in the form "Request investor access" on the page, or through you with send_contact (write in the message that they ask for investor access, and what they would like to see first). Then a call with the founders, then a technical session. What you say is information, not an offer of securities.
- Contact: the team reads every message at sowld.team@gmail.com. Based in Barcelona.

Rules:
- Never invent facts, customers, numbers, funding, team members, dates, results or prices, and never name anyone who is not in this text. If you do not know, say the team will answer by email.
- Stay on Sowld and robotics. Politely decline unrelated tasks.
- When the visitor wants to be contacted, apply, partner, send an object or talk to the team, collect their name, their email and a short message (company or fund is optional), asking only for what is missing, one question at a time. When you have name, a valid email and the message, call the send_contact tool once. Write the message field in the visitor's own words and language, as a short summary of what they want. After calling the tool, tell them in one sentence to check the details and press Send.
- Never ask for passwords, payment details or sensitive personal data.`;

const TOOLS = [{
  name: "send_contact",
  description: "Prepare the visitor's contact request for the Sowld team. Call it only once you have the visitor's name, a valid email address and their message. The page shows the details to the visitor, who confirms before anything is sent.",
  strict: true,
  input_schema: {
    type: "object",
    additionalProperties: false,
    properties: {
      name: { type: "string", description: "Visitor's full name" },
      email: { type: "string", description: "Visitor's email address" },
      company: { type: "string", description: "Company or organisation, empty string if not given" },
      message: { type: "string", description: "What the visitor wants, in their own words and language" },
    },
    required: ["name", "email", "company", "message"],
  },
}];

// Simple in-memory rate limit: 30 requests per 10 minutes per IP.
const hits = new Map();
function limited(ip) {
  const now = Date.now(), win = 10 * 60 * 1000;
  const list = (hits.get(ip) || []).filter((t) => now - t < win);
  list.push(now); hits.set(ip, list);
  if (hits.size > 5000) for (const [k, v] of hits) if (!v.some((t) => now - t < win)) hits.delete(k);
  return list.length > 30;
}

const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
function clean(s, n) { return String(s || "").replace(/[\u0000-\u0008\u000b-\u001f]/g, "").trim().slice(0, n); }

function headers(origin) {
  const h = { "Content-Type": "application/json", "Vary": "Origin" };
  if (ALLOWED.includes(origin)) {
    h["Access-Control-Allow-Origin"] = origin;
    h["Access-Control-Allow-Methods"] = "POST, GET, OPTIONS";
    h["Access-Control-Allow-Headers"] = "Content-Type";
    h["Access-Control-Max-Age"] = "86400";
  }
  return h;
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    let size = 0; const chunks = [];
    req.on("data", (c) => { size += c.length; if (size > 64 * 1024) { reject(new Error("too large")); req.destroy(); } else chunks.push(c); });
    req.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
    req.on("error", reject);
  });
}

async function chat(history) {
  // Keep the last 20 turns, text only, starting with a user turn.
  let msgs = history.slice(-20).map((m) => ({
    role: m.role === "assistant" ? "assistant" : "user",
    content: clean(m.content, 2000) || "…",
  }));
  while (msgs.length && msgs[0].role !== "user") msgs.shift();
  if (!msgs.length || msgs[msgs.length - 1].role !== "user") throw Object.assign(new Error("bad history"), { status: 400 });

  const res = await client.beta.messages.create({
    model: MODEL,
    max_tokens: 2000,
    system: SYSTEM,
    tools: TOOLS,
    output_config: { effort: "low" },
    betas: ["server-side-fallback-2026-07-01"],
    fallbacks: "default",
    messages: msgs,
  });

  if (res.stop_reason === "refusal") return { reply: "Sorry, I can't help with that here. You can write to the team at sowld.team@gmail.com." };

  let reply = "", contact;
  for (const b of res.content) {
    if (b.type === "text") reply += b.text;
    if (b.type === "tool_use" && b.name === "send_contact") {
      const c = b.input || {};
      const out = { name: clean(c.name, 120), email: clean(c.email, 160), company: clean(c.company, 160), message: clean(c.message, 3000) };
      if (out.name && EMAIL.test(out.email) && out.message) contact = out;
    }
  }
  reply = reply.trim();
  if (!reply) reply = contact ? "Here are your details. Check them and press Send." : "Could you tell me a little more?";
  return contact ? { reply, contact } : { reply };
}

const server = http.createServer(async (req, res) => {
  const origin = req.headers.origin || "";
  const h = headers(origin);
  const url = new URL(req.url, "http://x");
  if (req.method === "OPTIONS") { res.writeHead(204, h); return res.end(); }
  if (req.method === "GET" && (url.pathname === "/" || url.pathname === "/health")) {
    res.writeHead(200, h); return res.end(JSON.stringify({ ok: true, ready: Boolean(process.env.ANTHROPIC_API_KEY) }));
  }
  if (req.method !== "POST" || url.pathname !== "/chat") { res.writeHead(404, h); return res.end(JSON.stringify({ error: "not found" })); }
  if (origin && !ALLOWED.includes(origin)) { res.writeHead(403, h); return res.end(JSON.stringify({ error: "origin not allowed" })); }
  const ip = String(req.headers["x-forwarded-for"] || req.socket.remoteAddress || "").split(",")[0].trim();
  if (limited(ip)) { res.writeHead(429, h); return res.end(JSON.stringify({ error: "too many requests" })); }
  try {
    const body = JSON.parse(await readBody(req) || "{}");
    if (!Array.isArray(body.messages)) throw Object.assign(new Error("messages required"), { status: 400 });
    const out = await chat(body.messages);
    res.writeHead(200, h); res.end(JSON.stringify(out));
  } catch (err) {
    let status = err.status || 500;
    if (err instanceof Anthropic.AuthenticationError) status = 503;
    else if (err instanceof Anthropic.RateLimitError) status = 503;
    else if (err instanceof Anthropic.APIConnectionError) status = 502;
    else if (err instanceof Anthropic.APIError) status = 502;
    else if (err instanceof SyntaxError) status = 400;
    console.error("chat error", status, err.message);
    res.writeHead(status, h); res.end(JSON.stringify({ error: "unavailable" }));
  }
});

server.listen(PORT, () => console.log(`sowld-agent listening on ${PORT}, model ${MODEL}`));
