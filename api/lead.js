// Emails a chat transcript and/or a visitor's contact details to the YourFinB inbox via Resend.
const TO = process.env.CHAT_TO_EMAIL || "info@yourfinb.com";
const FROM = process.env.CHAT_FROM_EMAIL || "YourFinB Website Chat <chat@yourfinb.com>";
const ALLOWED_ORIGINS = [/^https:\/\/(www\.)?yourfinb\.com$/, /^https:\/\/yourfinb-[a-z0-9-]+\.vercel\.app$/, /^http:\/\/localhost(:\d+)?$/];
const EMAIL_RE = /^[^\s@]{1,64}@[^\s@]{1,255}\.[^\s@]{2,}$/;

const clip = (v, n) => String(v == null ? "" : v).replace(/[\r\n]+/g, " ").slice(0, n).trim();

export default async function handler(req, res) {
  const origin = req.headers.origin || "";
  if (origin && !ALLOWED_ORIGINS.some((r) => r.test(origin))) return res.status(403).json({ ok: false });
  if (req.method !== "POST") return res.status(405).json({ ok: false });
  if (!process.env.RESEND_API_KEY) { console.error("lead: RESEND_API_KEY not set"); return res.status(500).json({ ok: false }); }

  const body = typeof req.body === "string" ? JSON.parse(req.body || "{}") : (req.body || {});
  if (body.website) return res.status(200).json({ ok: true }); // honeypot field filled in by a bot

  const name = clip(body.name, 100), email = clip(body.email, 200), company = clip(body.company, 150);
  const note = String(body.note || "").slice(0, 2000).trim();
  const page = clip(body.page, 300);
  const kind = ["lead", "start"].includes(body.kind) ? body.kind : "transcript";
  if (kind === "lead" && !EMAIL_RE.test(email)) return res.status(400).json({ ok: false, error: "email" });

  const transcript = (Array.isArray(body.messages) ? body.messages : []).slice(-40)
    .map((m) => `${m && m.role === "assistant" ? "Assistant" : "Visitor"}: ${String((m && m.content) || "").slice(0, 2000)}`)
    .join("\n\n");
  if (kind === "transcript" && !transcript) return res.status(200).json({ ok: true });

  const lines = [];
  if (kind === "lead") {
    lines.push("A website visitor left their details in the chat.", "", `Name: ${name || "-"}`, `Email: ${email}`, `Company: ${company || "-"}`);
    if (note) lines.push(`Message: ${note}`);
  } else if (kind === "start") {
    lines.push("A visitor has just started a chat on the website. The full conversation will follow by email when they leave or share their details.");
  } else {
    lines.push("A website chat conversation ended (the visitor did not leave contact details).");
  }
  lines.push(`Page: ${page || "-"}`, `Time (UTC): ${new Date().toISOString()}`, "", "--- Conversation ---", "", transcript || "(no messages)");

  const firstQ = clip(((Array.isArray(body.messages) ? body.messages : []).find((m) => m && m.role !== "assistant") || {}).content, 70);
  const subject = kind === "lead"
    ? `New chat lead: ${name || email}${company ? " (" + company + ")" : ""}`
    : kind === "start" ? `New chat started: "${firstQ}"` : "Website chat conversation";

  const send = (from) => fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify({ from, to: [TO], subject, text: lines.join("\n"), ...(kind === "lead" ? { reply_to: email } : {}) }),
  });
  try {
    let r = await send(FROM);
    // Until yourfinb.com is verified in Resend, send from Resend's shared test address
    // (allowed only to the email the Resend account was created with: sign up with info@yourfinb.com).
    if (!r.ok && (r.status === 403 || r.status === 422) && !FROM.includes("resend.dev")) {
      console.error("lead: sender domain not verified yet, using Resend test sender", r.status, await r.text());
      r = await send("YourFinB Website Chat <onboarding@resend.dev>");
    }
    if (!r.ok) { console.error("lead: Resend error", r.status, await r.text()); return res.status(502).json({ ok: false }); }
    return res.status(200).json({ ok: true });
  } catch (err) {
    console.error("lead: send failed", err);
    return res.status(502).json({ ok: false });
  }
}
