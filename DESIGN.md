# Axelsio Studio — Website design direction

Source of truth: `Axelsio Brand Guideline.pdf` (V1.0, 2026). This file translates it into
web rules. Where this file and the PDF disagree, the PDF wins.

Expression mode: **Balanced · Website** (E.05) — visible grid, one notch per page,
full voice, lime ≤ 15 % of any view, largest type = Display, motion up to Slow (320 ms).

## Principles, applied
| # | Principle | On this site |
|---|---|---|
| P.01 | Show the grid | Hairline column rules in dark sections; every block snaps to the 12/8/4 grid; mono section IDs (`01 — THE STUDIO`). |
| P.02 | One signal per view | One lime element per viewport. Hero: “good design.” Statement: one word. Contact: the notched panel. Nav CTA is Paper, not lime. |
| P.03 | Name it or remove it | Every figure is labelled `FIG.xx`; every section has an ID. No unlabelled decoration. |
| P.04 | Density is a feature | Rows and dividers instead of cards; space is used for emphasis only. |
| P.05 | Snap, don't float | `ease-snap` only; no shadows at rest, no parallax, no float loops. |
| P.06 | Legible before expressive | AA everywhere, AAA body on light; lime text only on Ink. Overrides all. |

## Colour (F.04, R.01)
Global: Ink `#0C0D0E` · Signal Lime `#C6E829` · Paper `#F1F1EC` · Moss `#4A5C00` · Concrete `#DEDED7` · Border `#C9C9C1`.
Semantic (light / dark): background.primary `#F1F1EC`/`#0C0D0E` · background.secondary `#FAFAF7`/`#151617` ·
text.primary `#0C0D0E`/`#F1F1EC` · text.secondary `#45483F`/`#C9C9C1` · border.default `#C9C9C1`/`#2E302B` ·
action.primary `#0C0D0E`/`#C6E829` · action.signal `#4A5C00`/`#C6E829` · feedback.error `#C4321F`/`#FF7A66` · focus.ring `#0C0D0E`/`#C6E829`.
Distribution: ~82 % neutrals, ~12 % ink, lime as signal. Never lime text on Paper (1.25:1).

## Type (F.05)
Archivo 400–900 speaks; IBM Plex Mono 400/500 labels, counts and every numeral (tabular).
Headlines 800–900, tracking −0.02 to −0.05 em. Body 16/26, max 72 ch. Sentence case;
UPPERCASE only in Label style.

| Token | Mobile | Tablet | Desktop+ |
|---|---|---|---|
| display-hero | 52 | 88 | 128 (152 at 1440+) |
| display | 48 | 72 | 96 |
| h1 | 36 | 52 | 64 |
| h2 | 32 | 38 | 44 |
| h3 | 24 | 26 | 30 |
| body | 16 | 16 | 16 |
| label | 11 | 11 | 11 |

**Update (refinement).** The homepage hero now uses `display` (96) so the headline and the real work
share the first screen. `display-hero` remains for the 404 page.

**Decision — display-hero.** E.05 caps the Website mode at Display (96). At 96 px the
homepage hero read small against a full-height ink field, and the guideline's own website mockup
(E.06) sets its hero headline at roughly 120–140 px when scaled to 1440 wide. `display-hero` is used
in exactly two places: the homepage hero and the brand statement (plus the 404 page). Every other
heading follows the table. Drop the token to 96 if the brand lead wants the strict reading.

## Grid & spacing (F.06, E.04)
Mobile 0–599: 4 col · 20 margin · 16 gutter · sections 48.
Tablet 600–1023: 8 col · 32 · 24 · sections 64.
Desktop 1024–1439: 12 col · 48 · 24 · sections 96.
Large 1440+: 12 col · 1344 max content · sections 128.
Spacing scale: 4 8 12 16 24 32 48 64 96 128.

## Shape (F.07)
Sharp (0) — sections, panels, images, project tiles. Soft (2) — buttons, inputs, checkboxes.
Rounded (4) — menus, tooltips, toasts. Pill — status tags only. The Notch (24 px diagonal cut,
bottom-right) — once per page.

## Components (E.01, E.02)
Buttons 36/44/52 high, padding 12/20/24, radius 2. Primary: Ink fill (Paper fill on dark),
hover `#2A2D2B`, press scale .98. Secondary: 1 px Ink border, hover fill `#E6E6E0`. Tertiary: underline, hover Moss.
Signal: lime on Ink, max one per view. Loading: label becomes “Sending…”, 3 px progress rule, width locked.
Fields: h48, label above, helper below, 2 px Ink on focus, validate on blur.
Project tile: radius 0, 1 px border → Ink on hover, arrow moves 4 px, whole tile is one link.
Focus: 2 px visible ring, never removed. Targets ≥ 44 px.

## Motion (F.11)
instant 80 · fast 120 · standard 200 · slow 320 (website ceiling) · expressive 560 (not used here).
Easing `cubic-bezier(0.2, 0, 0, 1)`. Entrances: 8 px rise + fade at slow, once. All motion off
under `prefers-reduced-motion`.

## Imagery (F.08–F.10)
Lucide-style line icons, 1.5 px stroke, 24 grid. Illustration = constructed diagrams on the grid:
rectangles, hairlines, one lime element, labelled FIG.xx. Photography = real work only, flat light,
hard grid crops; no stock, no angled mockups. Project media are the studio's real work, from the
artifact. Sets of phone screens are placed side by side on Ink, unaltered. Every figure in a case
study is labelled `FIG.<project>.<n>`. The homepage hero shows four pieces of real work, one per
kind of work, as a captioned skyline under the headline.

## Voice (F.12, R.03)
A senior engineer who is also a good writer, talking to a Malaysian business owner: friendly, plain
English, no jargon (“design engineering”, “digital transformation”) and no marketing filler. Short
headlines, one idea per sentence. Lead with the visitor's problem (“Your business has grown, but your
logo hasn't.”). Case studies follow What they needed / What we did / What we delivered.
Specific over superlative. Buttons are verb + object, or the friendly “Let's talk”.
Dates `30 Oct 2026`, time `14:30 MYT`, currency `RM 4,800.00`, true minus `−`. “Axelsio” in running
text, never “AXELSIO” in a sentence. No exclamation marks.

## Logo (F.03)
Vectors extracted unchanged from the guideline PDF into `site/assets/brand/`.
Reversed · Paper (lime symbol + Paper wordmark) on Ink; Monochrome · Ink on light.
Clear space = symbol height. Symbol alone ≤ 24 px. Missing: master files, stacked lockup,
≤ 24 px micro mark.

## Experience layer (2026 rework)

The site's browsing experience is modelled on a full-screen, image-led personal-brand site: full-bleed scenes, a menu-only header, a large two-tone headline, scroll-linked type and a tall footer sign-off. Only the structure and interactions were carried over. Logo, type, colour, tokens and grid stay pure Axelsio. Styles live in `site/src/css/experience.css`.

**Deliberate deviations from the guideline, all switched off under `prefers-reduced-motion`:**

- **Scroll-linked motion (P.05 "Snap, don't float"):** marquee rows, a slight drift on the project wall (desktop only), a band image zoom and a word-by-word manifesto reveal. Each one is tied directly to scroll position and never runs on its own loop. Hover and state changes still use snap easing at 320 ms or less.
- **Section backgrounds (no scroll-driven colour shifts):** each section paints its own solid Paper, Ink or Lime background. Each page follows one planned flow: a dark intro, then light content, then the dark footer. The homepage adds a single Lime call to action before the footer. Two light sections in a row are split by a hairline, not by a colour change. The frame around the footer panel takes the colour of the last section, so the Notch opens onto it.
- **Lime mode (`data-theme="signal"`):** the third semantic token mode, generated from `tokens.json`. On Lime, all text, rules and focus rings are Ink. Buttons are Ink with Paper text. Use it once per page at most.
- **Contrast:** light sections use Ink text, #45483F secondary text and #C9C9C1 borders. Dark sections use Paper text, #C9C9C1 secondary text, #2E302B borders and Lime highlights. Lime text never sits on Paper (the light-mode signal colour is Moss). Text never sits on photos: captions sit on solid chips or beside the image. Audited 17 Nov 2026 across 667 text elements on 7 page types (home, work index, case study, services, about, insights, contact) with no AA failures. Lowest ratios: Paper 4.85:1, Ink 11.7:1, Lime 13.9:1. The manifesto's not-yet-read words sit at 50% opacity, about 4.8:1.
- **Two-tone titles:** page and section titles pair a black-weight line with a lighter lime (on dark) or moss (on light) line. Lime is used only on Ink.
- **Display-hero size:** used for the hero, page heads, the next-project band and the footer sign-off.
- **The Notch:** moved to the footer panel, once per page.
- **Navigation:** menu-only at every size (logo, "Let's talk", menu button). The full-screen menu shows numbered page links plus project covers on desktop.

**Reference elements translated, not copied:** the helmet reveal became the hero before/after lens (old vs new Wira Sakti cover). Partner logos became a row of client names. The topographic lines became the visible grid. The social carousel was left out because the studio has no confirmed social links yet.

**Images (responsive rules):** every work image ships 800w and 1600w versions with `sizes`. It is never stretched: crops use `object-fit: cover` with a set focal point, and artwork that must be seen whole uses `contain`.
- **Hero:** on mobile the cover runs edge to edge at 4:5, cropped from the top. On tablet it's a centred, framed cover. On desktop it's the floating lens.
- **Project cards:** square plates on tablet and desktop. On mobile, a 4:5 plate for portrait covers and a 16:10 plate for landscape ads, so the work fills the card.
- **Case-study covers:** shown whole at their own ratio, capped by viewport height, and edge to edge on mobile.
- **Calls to action:** the lime CTA and the footer sign-off are type only, with no photo.

## Work page and case studies (structure)
- **Work page** is grouped into areas set in `content/projects.json` → `areas`: Brand identity & guidelines, Company profiles & print, Concepts. Each project has one `area`; `also` cross-lists it in another area as a text link. A sticky row of area links sits under the intro (horizontal scroll on mobile).
- **Each project row** shows the cover at its own proportions (contained on a plate), the type, a one-line intro, and "Inside" links that jump straight to topics on the case study.
- **Case studies** are built from `sections`: each is a numbered topic (heading, one short paragraph, large captioned images in their own proportions). `{"id": ..., "compare": true}` places the Before/After block at that point. An "On this page" list links every topic; the page ends with a link back to the project's area, back to top, and the next project.
- Topics come only from what the project material shows. Projects with no image for a topic get a text-only topic (for example, Cinema booking's user flow) rather than an invented visual.

### Focused figures and diagrams
- A topic can lead with one `feature` figure: a single component cut from the source artwork (never a whole page), centred on 10 of 12 columns (portraits on 6) and never shown wider than its source pixels.
- A topic can carry a `diagram` instead of an image when the content is a structure, such as the Kleptocrap journey map. It is written as HTML lists in Axelsio type and colours, so it reflows from four columns to one and reads with a screen reader.
- Captions say what the component is and where it came from. Concept work says "concept" in the caption.
