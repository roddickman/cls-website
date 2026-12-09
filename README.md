# Cotswolds Lock & Safe website

- `site/` is the website Netlify publishes (built by `src/gen.py`).
- `netlify/functions/submission-created.mjs` emails each quote-form enquiry
  through Resend, in the site's branding, with Reply-To set to the customer.
- `netlify.toml` tells Netlify where both live. There is no build step.

Netlify environment variables: `RESEND_API_KEY`, `NOTIFY_TO`, and later
`MAIL_FROM` once the domain is verified in Resend.

To make Netlify pick up changed environment variables (set under Keys and secrets),, push any commit to
`main` (or redeploy from Netlify), then publish the new version if it waits..
