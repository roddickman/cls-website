// Builds the branded "new enquiry" email the business receives when
// someone fills in the quote form on the website.

const BRAND = "#f8a11b";   // site orange
const INK = "#151515";     // site near-black
const SOFT = "#555555";
const LINE = "#e2e1dc";
const BG = "#f6f6f4";
const PHONE = "07403 390493";

const esc = (s) => String(s ?? "")
  .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
  .replace(/"/g, "&quot;").replace(/'/g, "&#39;");

const clean = (s, max = 5000) => String(s ?? "").replace(/\r\n?/g, "\n").trim().slice(0, max);

// Very small check so we never put rubbish into the Reply-To header.
export const isEmail = (s) => /^[^\s@<>(),;:"]+@[^\s@<>(),;:"]+\.[^\s@<>(),;:"]+$/.test(s || "");

function whenText(iso) {
  const d = iso ? new Date(iso) : new Date();
  if (isNaN(d)) return "";
  return new Intl.DateTimeFormat("en-GB", {
    timeZone: "Europe/London", weekday: "short", day: "numeric", month: "short",
    year: "numeric", hour: "2-digit", minute: "2-digit",
  }).format(d);
}

function pagePath(ref) {
  if (!ref) return "";
  try {
    const u = new URL(ref);
    return u.pathname === "/" ? "Home page" : u.pathname;
  } catch { return ""; }
}

/**
 * fields: { name, email, postcode, message, referrer, createdAt }
 * returns { subject, html, text }
 */
export function buildEnquiryEmail(fields) {
  const name = clean(fields.name, 120) || "Website visitor";
  const first = name.split(/\s+/)[0];
  const email = clean(fields.email, 200);
  const postcode = clean(fields.postcode, 20).toUpperCase();
  const message = clean(fields.message);
  const when = whenText(fields.createdAt);
  const page = pagePath(fields.referrer);

  const subject = `New enquiry from ${name}${postcode ? ` (${postcode})` : ""}`.replace(/[\r\n]+/g, " ");

  const mapUrl = postcode ? `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(postcode)}` : "";
  const replyUrl = isEmail(email)
    ? `mailto:${email}?subject=${encodeURIComponent("Re: your enquiry to Cotswolds Lock & Safe")}`
    : "";

  const row = (label, valueHtml) => `
        <tr>
          <td style="padding:12px 0;border-bottom:1px solid ${LINE};width:110px;vertical-align:top;font-size:13px;font-weight:700;color:${SOFT};text-transform:uppercase;letter-spacing:.06em;">${label}</td>
          <td style="padding:12px 0;border-bottom:1px solid ${LINE};vertical-align:top;font-size:16px;color:${INK};">${valueHtml}</td>
        </tr>`;

  const btn = (href, label, primary) => href ? `
              <td style="padding:0 8px 8px 0;">
                <a href="${esc(href)}" style="display:inline-block;padding:12px 20px;border-radius:8px;font-size:15px;font-weight:700;text-decoration:none;${primary ? `background:${BRAND};color:${INK};` : `background:#ffffff;color:${INK};border:2px solid ${INK};`}">${esc(label)}</a>
              </td>` : "";

  const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<title>${esc(subject)}</title>
</head>
<body style="margin:0;padding:0;background:${BG};font-family:Arial,Helvetica,sans-serif;color:${INK};">
  <div style="display:none;max-height:0;overflow:hidden;">${esc(message.slice(0, 120))}</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:${BG};">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#ffffff;border-radius:12px;overflow:hidden;border:1px solid ${LINE};">
        <tr><td style="height:6px;background:${BRAND};line-height:6px;font-size:0;">&nbsp;</td></tr>
        <tr><td style="padding:24px 28px 8px;">
          <img src="cid:cls-logo" width="240" height="35" alt="Cotswolds Lock &amp; Safe" style="display:block;border:0;width:240px;height:auto;font-size:20px;font-weight:700;color:${INK};">
        </td></tr>
        <tr><td style="padding:16px 28px 4px;">
          <p style="margin:0 0 4px;font-size:13px;font-weight:700;color:${BRAND};text-transform:uppercase;letter-spacing:.08em;">New website enquiry</p>
          <h1 style="margin:0;font-size:24px;line-height:1.25;color:${INK};">${esc(name)} has asked for a quote</h1>
          ${when ? `<p style="margin:6px 0 0;font-size:14px;color:${SOFT};">${esc(when)}</p>` : ""}
        </td></tr>
        <tr><td style="padding:12px 28px 0;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0">${
            row("Name", esc(name))}${
            row("Email", isEmail(email) ? `<a href="mailto:${esc(email)}" style="color:${INK};">${esc(email)}</a>` : esc(email))}${
            row("Postcode", mapUrl ? `<a href="${esc(mapUrl)}" style="color:${INK};">${esc(postcode)}</a>` : "")}
          </table>
        </td></tr>
        <tr><td style="padding:20px 28px 0;">
          <p style="margin:0 0 8px;font-size:13px;font-weight:700;color:${SOFT};text-transform:uppercase;letter-spacing:.06em;">Message</p>
          <div style="background:${BG};border-left:4px solid ${BRAND};border-radius:6px;padding:14px 16px;font-size:16px;line-height:1.5;color:${INK};white-space:pre-wrap;">${esc(message) || "<em>No message</em>"}</div>
        </td></tr>
        <tr><td style="padding:22px 28px 6px;">
          <table role="presentation" cellpadding="0" cellspacing="0"><tr>${
            btn(replyUrl, `Reply to ${first}`, true)}${
            btn(mapUrl, "Show on map", false)}
          </tr></table>
          <p style="margin:6px 0 0;font-size:13px;color:${SOFT};">Or just press Reply: it goes straight to ${esc(first)}.</p>
        </td></tr>
        <tr><td style="padding:22px 28px;border-top:1px solid ${LINE};background:${INK};color:#cfcfcf;font-size:13px;line-height:1.5;">
          <strong style="color:#ffffff;">Cotswolds Lock &amp; Safe</strong> &middot; ${PHONE}<br>
          Sent from the quote form on cotswoldslockandsafe.co.uk${page ? ` (${esc(page)})` : ""}.
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>`;

  const text = [
    `New website enquiry${when ? ` (${when})` : ""}`,
    "",
    `Name: ${name}`,
    `Email: ${email}`,
    `Postcode: ${postcode}`,
    "",
    "Message:",
    message || "(no message)",
    "",
    "Press Reply to answer the customer directly.",
    "",
    `Cotswolds Lock & Safe, ${PHONE}`,
    `Sent from the quote form on cotswoldslockandsafe.co.uk${page ? ` (${page})` : ""}.`,
  ].join("\n");

  return { subject, html, text };
}
