// Netlify runs this automatically after every verified (non-spam) form
// submission, because the file is named "submission-created".
// It sends a branded notification email through Resend.
//
// Netlify environment variables it uses:
//   RESEND_API_KEY  (required) the API key from resend.com
//   NOTIFY_TO       (required) where enquiries are sent; comma-separate several
//   MAIL_FROM       (optional) the sender, e.g.
//                   "Cotswolds Lock & Safe <enquiries@cotswoldslockandsafe.co.uk>"
//                   Leave it unset to use Resend's test sender until the
//                   domain is verified in Resend.
//
// The form itself does not depend on this: the submission is already saved in
// Netlify before this runs, so a problem here never loses an enquiry.

import { buildEnquiryEmail, isEmail } from "../email/template.mjs";
import { LOGO_PNG_BASE64 } from "../email/logo.mjs";

const TEST_FROM = "Cotswolds Lock & Safe <onboarding@resend.dev>";

export default async (req) => {
  let payload;
  try {
    ({ payload } = await req.json());
  } catch {
    console.error("Could not read the form submission");
    return new Response("Bad request", { status: 400 });
  }

  const data = payload?.data || {};
  const formName = payload?.form_name || data["form-name"];
  if (formName !== "quote") return new Response("Ignored: not the quote form");
  if (data.company) return new Response("Ignored: honeypot filled");

  const apiKey = process.env.RESEND_API_KEY;
  const to = (process.env.NOTIFY_TO || "").split(",").map((s) => s.trim()).filter(Boolean);
  if (!apiKey || to.length === 0) {
    console.error("RESEND_API_KEY or NOTIFY_TO is not set in Netlify environment variables");
    return new Response("Not configured", { status: 500 });
  }

  const email = buildEnquiryEmail({
    name: data.name,
    email: data.email,
    postcode: data.postcode,
    message: data.message,
    referrer: data.referrer,
    createdAt: payload?.created_at,
  });

  const body = {
    from: process.env.MAIL_FROM || TEST_FROM,
    to,
    subject: email.subject,
    html: email.html,
    text: email.text,
    attachments: [{
      content: LOGO_PNG_BASE64,
      filename: "logo.png",
      content_type: "image/png",
      content_id: "cls-logo",
    }],
  };
  const customer = String(data.email || "").trim();
  if (isEmail(customer)) body.reply_to = customer;

  const res = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Content-Type": "application/json",
      // Stops a duplicate email if Netlify retries the same submission.
      "Idempotency-Key": `netlify-submission-${payload?.id || Date.now()}`,
    },
    body: JSON.stringify(body),
  });

  const out = await res.text();
  if (!res.ok) {
    console.error(`Resend refused the email (${res.status}): ${out}`);
    return new Response("Email failed", { status: 502 });
  }
  console.log(`Enquiry email sent: ${out}`);
  return new Response("Sent");
};
