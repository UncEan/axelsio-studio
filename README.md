# Axelsio Studio — website

Static, multi-page site built from the Axelsio Brand Guidelines V1.0 (Website / Balanced mode).
Design rules: [DESIGN.md](DESIGN.md).

## Run and build

Needs Python 3.9+ only. There are no npm packages or other dependencies.

```bash
cd site
python3 build.py            # writes site/dist/
python3 build.py --serve    # builds, then serves http://localhost:4173
```

## Hosting (GitHub Pages)

Every push to `main` rebuilds and redeploys the site through `.github/workflows/pages.yml`:
GitHub runs `python build.py`, then publishes `site/dist/`. Nothing in `dist/` is committed.

- The workflow passes the Pages address to the build as `SITE_URL` and `BASE_PATH`, so links,
  images, canonical URLs, the sitemap and the 404 page all work under `https://<user>.github.io/<repo>/`.
- Locally both are empty, so `python3 build.py --serve` still serves from the root.
- To test a sub-folder build locally: `SITE_URL=https://example.github.io/repo BASE_PATH=/repo python3 build.py`.
- Live at **https://axelsiostudio.my** (custom domain set under Settings → Pages, HTTPS enforced).
  `www.axelsiostudio.my` and the old `uncean.github.io/axelsio-studio/` address redirect there.
- DNS (Namecheap → Advanced DNS): four A records on `@` (185.199.108–111.153), four AAAA records on `@`
  (2606:50c0:8000–8003::153) and `www` CNAME → `uncean.github.io.`. Don't remove them, or the site goes offline.

### Updating the site
1. Edit content in `site/content/*.json` (or ask Claude to), then check it with `python3 build.py --serve`.
2. Commit and push to `main`. The Actions tab shows the deploy; the site updates in about a minute.

The original brand PDFs, `Ai File/` and `Claude Design projects/` are kept out of the repository by `.gitignore`.

## Where things live

| Path | What | Edit? |
|---|---|---|
| `site/tokens.json` | All design tokens — global, responsive, semantic (light/dark), component | Yes |
| `site/content/site.json` | Studio name, URL, contact details, socials, form endpoint, form options | Yes |
| `site/content/services.json` | Four services in plain language, based on the studio's own services list | Yes |
| `site/content/projects.json` | 10 real projects (7 client projects, 3 labelled concepts) | Yes |
| `site/content/images.json` | **Generated** by `tools/work_images.py`: sizes of each work image | No |
| `site/content/articles.json` | Insights articles (**samples — replace or delete**) | Yes |
| `site/build.py` | Templates, components, page assembly, token → CSS generator | Developers |
| `site/src/css/site.css` | Component styles; uses tokens only | Developers |
| `site/src/css/experience.css` | The full-screen, scene-based layer: dark/light scene switching, full-screen menu, hero lens, marquee, project wall, showcase cards, footer panel. Tokens only | Developers |
| `site/src/js/main.js` | Full-screen menu (focus trap, Escape), scene theme switching, hero before/after lens, scroll-linked marquee/drift/zoom/manifesto, reveals, work filters, enquiry form | Developers |
| `site/src/static/` | Logo, favicon, OG image, work images (`assets/work/`), copied as-is | Replace assets |
| `site/dist/assets/css/axelsio.css` | **Generated** from tokens.json — never hand-edit | No |
| `site/tools/` | Logo/OG extraction from the guideline PDF; `work_images.py` resizes project images; `artifact_images.py` adds the Red Ink, old Ancora deck and Combover images; `curated_images.py` crops the three focused components (Wira Sakti patch, Ancora Prima spec table, Red Ink identity system) from their artifacts without enlarging them; `surau_images.py` builds the Surau Ilham images and marquee logo from the client's Logo Pack SVGs (both need Pillow) | Reference |

## Before launch — what's still needed

**Client logos (homepage marquee).** The project has no master logo files, so `site/tools/client_logos.py` cuts each logo out of the client's own brand slides (flat background removed, colours and proportions untouched, nothing redrawn), saving them to `site/src/static/assets/clients/<slug>.png`. To swap in a master file, drop the client's SVG or transparent PNG there under the same name, update its size in `site/content/clients.json`, and rebuild.
- **Surau Ilham Residence 3** uses its real Logo Pack (`SIR3_Logo_Horizontal_FullColour_LightBG.svg`), rendered by `site/tools/surau_images.py`. Its case-study images are the real logo files placed on the backgrounds the client's own Logo Pack guide pairs them with, plus the brand pattern copied from the letterhead template. The stationery, poster and guideline pages are not shown yet: they need exporting from the artifact as images. The potluck poster is left out because it carries two committee members' names and WhatsApp QR codes.
- **Celoreng Digital** is not in the marquee. It now appears only as related work on the Wira Sakti page, and nothing in the project confirms the two are connected.
- **Renu Tenaga (335×54 px):** the cut-out is small and looks soft on high-density screens. Ask for a vector file.
- **Wira Sakti, Ancora Prima, Binaco, ST Advance Solutions (Sankyu Tech):** the cut-outs are clean, but vector masters are still better.
- **Permission:** confirm each client is happy for their logo to appear on the site.

**Business information (nothing was invented; empty fields stay hidden):**
- Contact email, phone, studio address → `content/site.json › contact`
- Social profile links → `content/site.json › social` as `[{ "label": "LinkedIn", "href": "…" }]`
- Company registration number → `registrationNo`
- Confirm the production domain (`https://axelsio.studio` is taken from guideline mockups)
- Confirm the four services. “Websites” comes from the brief; no website project is in the portfolio yet
- Confirm or remove the budget ranges on the form (`budgetOptions`: drafted, not supplied)

**Content:**
- Projects come from the “Axelsio Socmed Posting” artifact. Please check:
  - Years and industries are blank where the artifact didn't state them (most projects). Add them if you want them shown.
  - Sankyu Tech's industry is unknown.
  - **Kleptocrap:** shown as Before (original Final Year Project screens) and After (proposed Red Ink redesign and rebrand, from the Kleptocrap artifact). The artifact lists role, timeline and team as "to confirm", so they're left out. The name Red Ink is a proposal and hasn't been trademark-checked. The original table screen uses placeholder player photos.
  - **Ancora Prima:** the Before/After block uses pages from the earlier brand reference deck (old-version artifact) and the new mark pages already on the site. The leadership page in the new artifact shows real people and is not used.
  - **The Combover:** labelled Concept. Its shopfront, sign, products and website are mock-ups from the artifact. Nothing in the artifact says it's a client.
  - **Smart Spend** has been removed from the site; its images are out of `src/static/assets/work/`.
  - Confirm clients are happy to be shown and named.
- To add a project: drop images into the artifact folder (or any folder), add an entry to `SETS` in
  `tools/work_images.py`, run `python tools/work_images.py <folder>`, then add the project to `content/projects.json`.
- Real articles to replace the 3 samples (set `"sample": false`).
- Privacy policy: fill in the bracketed parts and have it reviewed (PDPA 2010).

**Brand assets:**
- Master logo files (SVG/AI). The logos in `src/static/assets/brand/` were extracted unchanged from the
  vector artwork inside the guideline PDF, which is correct but not a substitute for the masters.
- Stacked lockup and the ≤ 24 px micro mark (guideline F.03) — not available as files.

## Activating the enquiry form

Until an endpoint is configured, the form validates but tells the visitor plainly that **nothing was
sent**, and keeps their answers. To go live, set `content/site.json › form.endpoint` to any URL that
accepts a JSON `POST` and returns `2xx`, then rebuild:

- **Formspree / Basin / Getform**: create a form, paste its endpoint URL.
- **Netlify / Vercel / Cloudflare function**: receive JSON
  `{ name, email, company, service, budget, timeline, message }` and forward it by email or to a CRM.

If you also set `contact.email`, the "not connected" and error states offer a pre-filled email as a fallback.
Spam: the form has a honeypot field. Add server-side rate limiting or a captcha at the endpoint if needed.

## Known limitations

- Sample article pages are `noindex` and left out of `sitemap.xml` until they're marked real.
- No CMS: content is edited in JSON and rebuilt. Netlify CMS / Decap or a headless CMS can be added
  on top of `content/` later.
- Google Fonts are loaded from Google's CDN. Self-host them if you need to avoid third-party requests.
- No site-wide dark mode. Dark sections use the guideline's `[data-theme="dark"]` semantic tokens.
