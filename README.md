# SR Biotek — research peptides & NAD+/NMN

Static B2B catalogue for **https://srbiotek.org**, built for GitHub + Cloudflare Workers.

- 40 molecules, 87 aggregated pack sizes
- Pure HTML5 + one CSS file + one vanilla JS file (no framework, no build step at deploy time)
- Product, FAQ, Breadcrumb, Organization and WebSite JSON-LD
- `sitemap.xml`, `robots.txt` (AI crawlers allowed), `llms.txt` and `llms-full.txt`
- Inquiry cart with saved selections, USD pricing and prefilled WhatsApp / email inquiry — no backend

> **Research use only.** All products are for laboratory research and formulation evaluation. Not for human or veterinary use.

## Production deployment

**Production domain:** https://srbiotek.org

The site is served by the Cloudflare Worker `srbiotek` with `public/` as the static-assets directory. `workers_dev` and `preview_urls` are disabled in `wrangler.toml`, so deployments do not expose a temporary `*.workers.dev` address. `www.srbiotek.org` is handled by a separate 301 redirect Worker.

The account-level `workers.dev` subdomain is shared with other Workers (`jidi`, `weike`). Do not disable the account subdomain to remove this site's hostname; the `srbiotek` Worker's `workers_dev` route is already disabled and its host returns 404.

Deploy with:

```powershell
npx wrangler deploy
```

## Repository layout


```text
green/                        # GitHub repository root
├── public/                     # Cloudflare Workers assets directory
│   ├── index.html
│   ├── products/
│   │   ├── index.html
│   │   └── [40 product pages].html
│   ├── synthesis-stability.html
│   ├── about.html
│   ├── contact.html
│   ├── privacy.html
│   ├── terms.html
│   ├── 404.html
│   ├── sitemap.xml
│   ├── robots.txt
│   ├── llms.txt
│   ├── llms-full.txt
│   ├── manifest.webmanifest
│   ├── _headers
│   ├── _redirects
│   └── assets/
│       ├── css/style.css
│       ├── js/main.js
│       └── img/                # favicon, logo, 39 OG images
├── src/
│   ├── data.py                 # product single source of truth
│   ├── ui.py                   # shared HTML components + SVG vial
│   ├── build.py                # home, catalogue, product, synthesis pages
│   ├── pages.py                # about, contact, policies, 404, sitemap, llms
│   ├── images.py               # favicons, logo, OG/product cards (Pillow)
│   ├── validate.py             # SEO/link/schema checks
│   └── audit.py                # launch audit
├── PRODUCT-SELECTION.md        # filtering + SKU aggregation decisions
├── requirements.txt
└── README.md
```

## Rebuild locally

Requires Python 3.11+ with Pillow and lxml.

```powershell
pip install -r requirements.txt
python src/pages.py      # regenerate all HTML + sitemap + robots + llms
python src/images.py     # regenerate favicons/logo/OG images
python src/validate.py   # structural SEO checks
python src/audit.py      # launch audit
```

Preview:

```powershell
python -m http.server 8080 --directory public
# open http://127.0.0.1:8080/
```

Cloudflare Pages serves clean URLs (`/products/ghk-cu` from `ghk-cu.html`). The plain Python server does not, so open `/products/ghk-cu.html` directly during local review, or use `npx wrangler pages dev public`.

## Deploy to Cloudflare Pages

1. Push this folder to a GitHub repository (do **not** commit the `public/_preview*.html` debug files — they are deleted).
2. Cloudflare dashboard → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
3. Select the repository and configure:
   - **Project name:** `srbiotek`
   - **Production branch:** `main`
   - **Framework preset:** `None`
   - **Build command:** leave empty
   - **Build output directory:** `public`
4. Deploy. The `*.pages.dev` preview is only for QA; it is never used in canonical tags, sitemaps or schema.
5. Every push to `main` redeploys automatically. Pull requests get preview URLs.

## Bind `srbiotek.org`

> `srbiotek.org` is a new domain. Add it to Cloudflare (or delegate its nameservers) before creating the Pages custom domain. If you are migrating from another host, back up the existing site and lower the TTL first.

1. Add the domain to Cloudflare (or use the existing Cloudflare zone).
2. In the Pages project → **Custom domains** → **Set up a domain**:
   - `srbiotek.org` (apex)
   - `www.srbiotek.org`
3. If the zone is on Cloudflare, Pages creates/verifies the required CNAME automatically. If DNS is external:
   - `CNAME @ → <project>.pages.dev`
   - `CNAME www → <project>.pages.dev`
   - Use CNAME flattening at the apex, or move the nameservers to Cloudflare.
4. Create or verify the `A`/`CNAME` records for `@` and `www`; remove any conflicting records only after the Pages domain shows **Active**.
5. SSL/TLS → **Full (strict)**; enable **Always Use HTTPS**.
6. Add a Redirect Rule: `www.srbiotek.org/*` → `https://srbiotek.org/$1` (301).
7. Purge Cloudflare cache and verify `https://srbiotek.org/`, `/products/ghk-cu`, `/sitemap.xml`, `/robots.txt`, `/llms.txt`.

`_redirects` keeps simple aliases for legacy paths:

```text
/about-us  → /about   301
/contact-us → /contact 301
```

Add more legacy paths there if the old site has indexed blog or product URLs.

## Search & AI discovery checklist

1. **Google Search Console** — add a Domain property for `srbiotek.org`, verify by DNS TXT, submit `https://srbiotek.org/sitemap.xml`.
2. **Bing Webmaster Tools** — add the site (or import from GSC), submit the sitemap, enable IndexNow.
3. **Yandex Webmaster** — optional, submit the sitemap if you sell into that market.
4. **Rich Results Test** — check the home page and 3 product pages for Product + FAQ validity. Product pages now expose an `AggregateOffer` with USD low/high prices, so price-related rich results can be validated.
5. **Schema Markup Validator** — confirm `Organization`, `WebSite`, `Product`, `FAQPage`, `BreadcrumbList`, `TechArticle`.
6. **PageSpeed Insights** — mobile and desktop; the site ships no web fonts, no analytics and no frameworks.
7. **AI crawlers** — `robots.txt` explicitly allows `GPTBot`, `OAI-SearchBot`, `ChatGPT-User`, `ClaudeBot`, `Claude-Web`, `anthropic-ai`, `PerplexityBot`, `Google-Extended`, `Applebot-Extended`, `CCBot` and `cohere-ai`. `llms.txt` gives a curated index; `llms-full.txt` gives the full product reference.
8. **Request indexing** for the home page, catalogue, synthesis page and the 10 highest-value product pages (GHK-Cu, BPC-157, TB-500, GLOW, KLOW, Snap-8, Matrixyl, Epithalon, NAD+, NMN).
9. **Post-launch QA** — click every WhatsApp and email CTA on mobile, submit the RFQ form with a real mailbox, and verify the `/about-us` and `/contact-us` 301 aliases.

## Product data & pricing

`src/data.py` is the single source of truth. Public USD prices are listed for standard pack sizes and are rendered on product pages, product cards, the buy bar and the inquiry cart. The source workbook, its low/high bands and supplier names are **not** included in the repository. The final quotation confirms pack size, freight and any optional testing.

See `PRODUCT-SELECTION.md` for the filtering rules, duplicate aggregation (GLOW/KLOW/BPC-TB blends/glutathione), the Pancragen 116-vial typo, and the NMN addition (NMN is not in the source workbook; its listed prices are indicative).
