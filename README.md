# Gergő Taksás — website

A minimalist, static-first personal brand website served by Cloudflare Workers Static Assets. The public pages are plain HTML and CSS. A small Python Worker handles `/api/*` routes as the site grows.

## Stack
- HTML + CSS for the public site (no frontend framework or client-side JavaScript)
- Python Worker for future API routes
- Cloudflare Workers Static Assets for hosting
- Pywrangler / Wrangler for local development and deployment
- GitHub for source control

## Requirements
- Git
- Node.js (required by the Cloudflare toolchain)
- `uv` (https://docs.astral.sh/uv/)

## Local development

```bash
uv sync
uv run pywrangler dev
```

Open the local URL printed by the command (usually http://localhost:8787).

Optional static-only preview using Python's standard library:

```bash
python tools/serve.py
```

Then open http://localhost:8000.

## Deploy to Cloudflare Workers

Authenticate and deploy:

```bash
uv run pywrangler login
uv run pywrangler deploy
```

## Connect gergotaksas.com

After the first successful deployment:

1. Cloudflare Dashboard → Workers & Pages → `gergotaksas`.
2. Settings → Domains & Routes → Add → Custom Domain.
3. Enter `gergotaksas.com` and confirm.
4. Add `www.gergotaksas.com` as a second Custom Domain if you want the www hostname too, then choose one hostname as canonical and redirect the other.

Cloudflare Custom Domains create the necessary DNS record and certificate automatically. Before adding the root domain, remove conflicting GitHub Pages A records for `@` if they still exist. Before adding `www`, remove a conflicting `www` CNAME pointing to GitHub Pages. **Do not remove MX, TXT, SPF, DKIM, DMARC, or email-routing records.**

## GitHub

The intended repository is `gtaksas/gergotaksas`. In a new local folder:

```bash
git init
git add .
git commit -m "Build Gergő Taksás website"
git branch -M main
git remote add origin git@github.com:gtaksas/gergotaksas.git
git push -u origin main
```

If `origin` already exists, use `git remote set-url origin git@github.com:gtaksas/gergotaksas.git` instead of `git remote add`.

For subsequent updates:

```bash
git add .
git commit -m "Describe the update"
git push
uv run pywrangler deploy
```

## Routes
- `/` — central homepage
- `/art/` — Art contact placeholder
- `/books/` — Books contact placeholder
- `/capital/` — Capital contact placeholder
- `/api/health` — Python Worker health endpoint

## Future stages
1. Replace the Art placeholder with the featured painting, gallery, acquisition details and payment options.
2. Replace the Books placeholder with the book page, individual checkout and bulk-order pricing.
3. Add Stripe Checkout using server-side Worker endpoints. Keep Stripe secret keys in Cloudflare secrets, never in browser code or Git.
4. Build Capital information separately. Actual investment onboarding, custody or fund-management activity must wait for the required legal structure, authorisations and compliance controls.
