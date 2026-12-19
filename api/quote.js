// Vercel serverless function: receives the quote form and emails it through Resend.
// Environment variables (Vercel > Project > Settings > Environment Variables):
//   RESEND_API_KEY  required  API key from resend.com
//   MAIL_TO         optional  recipient (default info@acordeiro.ch)
//   MAIL_FROM       optional  sender on a domain verified in Resend,
//                             e.g. "GC Cordeiro <site@acordeiro.ch>"
//                             (default onboarding@resend.dev, which only delivers
//                             to the Resend account owner's own address)

const FIELDS = [
  ["name", "Nom / Name / Nombre", 120],
  ["contact", "Téléphone ou courriel / Phone or email", 160],
  ["service", "Service", 80],
  ["city", "Ville / City / Ciudad", 120],
  ["date", "Date", 40],
  ["msg", "Détails / Details / Detalles", 4000],
];
const LANG = { fr: "Français", en: "English", es: "Español" };

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

module.exports = async (req, res) => {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return res.status(405).json({ ok: false });
  }
  let body = req.body || {};
  if (typeof body === "string") {
    try { body = JSON.parse(body); } catch { body = {}; }
  }

  // Honeypot: bots fill the hidden "company" field; answer OK and drop it.
  if (body.company) return res.status(200).json({ ok: true });

  const data = {};
  for (const [k, , max] of FIELDS) data[k] = String(body[k] || "").trim().slice(0, max);
  if (!data.name || !data.contact || !data.service) return res.status(400).json({ ok: false, error: "missing" });

  const key = process.env.RESEND_API_KEY;
  if (!key) return res.status(500).json({ ok: false, error: "config" });

  const lang = LANG[body.lang] || "";
  const rows = FIELDS.filter(([k]) => data[k])
    .map(([k, label]) => `<tr><td style="padding:8px 14px 8px 0;color:#7C8A8E;vertical-align:top;white-space:nowrap">${esc(label)}</td><td style="padding:8px 0;color:#272529">${esc(data[k]).replace(/\n/g, "<br>")}</td></tr>`)
    .join("");
  const html = `<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5">
<h2 style="margin:0 0 12px;color:#253B97">Nouvelle demande de soumission</h2>
<table style="border-collapse:collapse">${rows}</table>
${lang ? `<p style="color:#7C8A8E;font-size:13px;margin-top:16px">Langue du site : ${lang}</p>` : ""}
</div>`;
  const text = FIELDS.filter(([k]) => data[k]).map(([k, label]) => `${label}: ${data[k]}`).join("\n");

  const replyTo = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.contact) ? data.contact : undefined;

  try {
    const r = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        from: process.env.MAIL_FROM || "GC Cordeiro <onboarding@resend.dev>",
        to: [process.env.MAIL_TO || "info@acordeiro.ch"],
        subject: `Soumission : ${data.service} – ${data.name}`,
        html,
        text,
        ...(replyTo ? { reply_to: replyTo } : {}),
      }),
    });
    if (!r.ok) {
      console.error("Resend error", r.status, await r.text());
      return res.status(502).json({ ok: false, error: "send" });
    }
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error(e);
    return res.status(502).json({ ok: false, error: "send" });
  }
};
