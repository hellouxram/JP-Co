# JP & Co. Technologies — Hero Wave Brand System
Version 5.0 · 30 November 2026 · Vanilla HTML/CSS/JavaScript implementation master

## 1. Source of truth
**Technical constraint:** Use semantic HTML5, plain CSS3, and vanilla JavaScript only. No React, Next.js, TypeScript, Tailwind, npm, bundlers, or animation frameworks. Adapt the existing site in place; do not migrate it or replace existing functional navigation. Deploy as static files (including GitHub Pages-compatible relative paths).
Use the attached `assets/JP_Co_Hero_Wave_Poster.png` as the exact hero illustration, and `assets/JP_Co_Smooth_Hero_Wave_1080p.mp4` as the motion version. Do not regenerate the art, draw replacement SVG waves, use a GIF spritesheet, or replace it with generic stock gradients. The original artwork has a quiet midnight-blue field, fine curved blue/silver filaments, a luminous gold crossing ridge and a rising sweep toward the right edge. It contains no text or logo. Preserve that composition and its original colors. The older LinkedIn banners are supporting references only.

Public brand: JP & Co. Technologies; wordmark: JP & Co.; tagline: Built on vision. Driven by innovation. Founder-led technology services spanning AI & automation, product design, SaaS and software engineering, with proprietary B2B SaaS as a future direction. Voice: precise, purposeful, warm and quietly confident. Do not imitate another company’s visual identity or claim unverified clients, achievements, team size, registration or live domain/email status.

Founder: Lakshmi Narayana (Ram) — CEO & Founder. Email: ram@jpandcotech.com; phone: +91 95733 19095; website: www.jpandcotech.com. Use `mailto:ram@jpandcotech.com` and `tel:+919573319095`. Verify domain, mailbox, company name and legal details before launch.

## 2. Palette and design tokens
The hero midnight values are sampled/rounded from the supplied poster. Highlight colors are proposed design tokens inspired by the artwork, not exact flat colors of the gradient. Preserve existing brand navy and champagne gold. A darker gold replaces v3's light accent for small text (about 5.2:1 against ivory).

| Token | Light | Dark |
|---|---|---|
| Page | #FFFFFF | #041229 |
| Surface | #F8F5EB | #0B1F3B |
| Raised | #FFFFFF | #132B49 |
| Text | #0B1F3B | #F8F5EB |
| Muted text | #5B6470 | #B8C3D0 |
| Border (decorative) | #D9DDE3 | #2C4159 |
| Control border | #788391 | #71859D |
| Accent text | #876022 | #D4B483 |
| Brand gold (decorative) | #D4B483 | #D4B483 |
| Primary CTA | #0B1F3B | #D4B483 |
| CTA text | #FFFFFF | #041229 |
| Focus | #765319 | #F3D79B |

Hero-only accents: midnight #001530, deep blue #011736, luminous blue #397DBA, silver blue #ADC5DE, warm highlight #EDB564, glow core #FFF1D1. Do not use glow colors for body text. Test contrast on actual rendered artwork and UI states (WCAG AA 4.5:1 normal text, 3:1 large text and applicable UI boundaries). Avoid gold text on ivory except the darker accent token.

```css
:root, [data-theme="light"] {
  color-scheme: light;
  --bg:#FFFFFF; --surface:#F8F5EB; --raised:#FFFFFF;
  --text:#0B1F3B; --muted:#5B6470; --border:#D9DDE3;
  --control-border:#788391; --accent:#876022; --gold:#D4B483;
  --cta:#0B1F3B; --cta-text:#FFFFFF; --focus:#765319;
}
[data-theme="dark"] {
  color-scheme: dark;
  --bg:#041229; --surface:#0B1F3B; --raised:#132B49;
  --text:#F8F5EB; --muted:#B8C3D0; --border:#2C4159;
  --control-border:#71859D; --accent:#D4B483; --gold:#D4B483;
  --cta:#D4B483; --cta-text:#041229; --focus:#F3D79B;
}
:root { --hero-bg:#001530; --hero-text:#F8F5EB; --hero-muted:#D3DFEA; }
```

## 3. Typography and logo
- Playfair Display 500–600 for editorial H1/H2; Inter 400–600 for UI and copy. Use licensed font sources, preferably self-hosted, with fallback fonts and font-display: swap. Do not retype the logo as a substitute for the artwork.
- Hero H1 clamp(2.75rem, 5.6vw, 5.5rem), line-height 1.08–1.15; body 16–18px, line-height 1.6. Section headings clamp(2rem, 3.8vw, 3.5rem). Eyebrow 12px, uppercase, modest tracking.
- Gold intertwined JP monogram + divider + editorial JP & Co. wordmark; ivory on dark, navy on light. Compact monogram only for favicon/avatar; no outer circle, extra tagline or descriptor at small sizes. Clear space at least 0.5× monogram height where feasible. Do not stretch, filter or distort.
- Supplied logo PNGs are raster references with possible baked-in backgrounds. The light wordmark reference is an alternate sans-serif wordmark, not an exact recolor of the dark serif lockup. Keep the serif master direction across both themes; use the compact navy monogram on light until matching light SVG/transparent masters are approved. Do not automatically invert the logo or place a dark rectangular image on white without intentional treatment.

## 4. Hero composition — exact art
- Recommended default: cinematic dark hero in both site themes; light theme resumes immediately below. This preserves the exact wave artwork. Optional future full-light hero requires a separate approved text-free ivory wave asset; do not invert or recolor the supplied poster. Use an ivory static surface if a pure light hero is requested before such artwork exists. The light social banner is NOT a website background.
- Desktop: full bleed, min-height clamp(560px, 78svh, 850px). Place text left aligned within a 1200–1280px container. Keep it within the left ~50–55% of the hero; wave and glow stay lower/right. Desktop artwork `object-fit: cover; object-position: center bottom` (adjust after visual QA). Never stretch. On narrow mobile screens favor static poster, focal position ~65% bottom, allow a subtle navy scrim if contrast fails; keep content above the brightest wave. Avoid cutting off foreground text. Do not crop source to a fixed desktop screenshot.
- Hero eyebrow: AI · PRODUCT DESIGN · ENGINEERING
- H1: Technology built with purpose.
- Body: We design intelligent products, streamline complex workflows, and build software that helps businesses move forward.
- Primary CTA: Discuss a Project → ./contact.html; secondary: Explore Services → ./services.html.
- Keep all text/links real HTML above the decorative artwork. Use an absolutely positioned poster layer and optional video layer, with a separate content layer. No additional particles, neon grids, heavy blur, invented logos or extra glow.

## 5. Motion system and accessibility
Video source: 1920 × 1080, H.264 MP4, 30 fps, 12 seconds, 2,026,340 bytes (~2.03 MB decimal); no audio stream. Poster: 1920 × 1080 PNG. Use the exact asset as a progressive enhancement; no GIF or independent ribbon morph animation. Preserve slow wave rhythm, no playback rate change. Confirm the loop seam on actual target browsers.

Implementation pattern (native HTML and JavaScript): render the static poster first with decorative alt=""; only attach a video source when user allows motion, desktop layout is appropriate, and data-saving is not requested where supported. Use muted, loop, playsinline, poster, preload="none", aria-hidden="true" and call play() only after eligibility checks. If autoplay fails or video errors, keep poster visible. Pause when hero is offscreen or document hidden; honor explicit pause independently of visibility. Include a visible keyboard-operable Pause/Play background animation button with accessible label/state. Do not play video for prefers-reduced-motion: reduce or when the user pauses (static poster stays). Handle preference changes; no animated entrance for reduced-motion users. Respect data saver where available, avoid eagerly downloading video before eligibility. Ensure no layout shift; poster and video share dimensions and positioning.

```html
<section class="hero" aria-labelledby="hero-title">
  <img class="hero-media" src="./assets/JP_Co_Hero_Wave_Poster.png"
       alt="" width="1920" height="1080" fetchpriority="high">
  <video id="hero-video" class="hero-media" aria-hidden="true" hidden
         muted loop playsinline preload="none"
         poster="./assets/JP_Co_Hero_Wave_Poster.png"
         data-src="./assets/JP_Co_Smooth_Hero_Wave_1080p.mp4"></video>
  <div class="hero-content">
    <p>AI · PRODUCT DESIGN · ENGINEERING</p>
    <h1 id="hero-title">Technology built with purpose.</h1>
    <p>We design intelligent products, streamline complex workflows, and build software that helps businesses move forward.</p>
    <a href="./contact.html">Discuss a Project</a>
    <a href="./services.html">Explore Services</a>
  </div>
  <button id="motion-toggle" type="button" hidden>Pause background animation</button>
</section>
```
```css
.hero { position:relative; isolation:isolate; overflow:hidden;
  min-height:clamp(560px,78svh,850px); background:var(--hero-bg);
  color:var(--hero-text); display:grid; align-items:center; }
.hero-media { position:absolute; inset:0; width:100%; height:100%;
  object-fit:cover; object-position:center bottom; pointer-events:none; z-index:-1; }
.hero-media[hidden] { display:none; }
.hero-content { width:min(100% - 40px,1280px); margin-inline:auto; }
.hero-content > * { max-width: 55%; }
#motion-toggle { position:absolute; right:1rem; bottom:1rem; min-height:44px; }
@media (max-width: 767px) {
  .hero-media { object-position:65% bottom; }
  .hero-content > * { max-width:100%; }
}
@media (prefers-reduced-motion: reduce) { .hero video { display:none; } }
```
JavaScript requirements (in `main.js`, loaded with `defer`): use `matchMedia` for reduced motion and desktop width; check `navigator.connection?.saveData` where available; use `IntersectionObserver` and `visibilitychange` to pause offscreen/hidden video. Set `video.src = video.dataset.src` only after eligibility, set `video.muted = true`, and use `video.play().catch(...)` to restore the poster on rejection. Reveal video on `playing`, hide on error or explicit pause. Track user pause separately from visibility and preferences; update button text to Play/Pause background animation. Show the motion control only when motion is available. Listen for preference changes. Do not add independent animated waves or modify the original MP4. These snippets establish layout, not a complete site; implement and test the lifecycle above.

## 6. Page and component system
- Home, Services, Approach, About, Contact. Header: restrained logo, navigation, light/dark toggle. Footer: deep navy in both themes; business contact details and verified links only.
- Light site: white/ivory surfaces, navy typography, fine borders and minimal gold accents; dark site: midnight/navy surfaces, ivory copy and gold highlights. Use the same grid and content hierarchy in both.
- Max width 1200–1280px; 12-column desktop layout; 24–48px gutters desktop, 16–20px mobile. Section spacing 80–112px desktop, 56–72px mobile. Cards radius 12px; thin borders; restrained shadows; buttons height at least 44px, clear focus-visible states. No rounded hero frame.
- Services: AI & Workflow Automation; Product Design & UX; SaaS & Software Engineering; Product Strategy. Approach: Discover → Design → Build → Improve. Closing CTA: Have a complex problem worth solving? Let’s build the right solution.
- Theme defaults to system preference, stores explicit user choice, applies before first paint using a small inline script in the HTML head; accessible toggle. Theme all UI states, menus, forms and navigation. Use visible labels, inline errors, keyboard access, semantic headings and skip link. Do not invent testimonials, clients, awards, metrics, office addresses or working form delivery. Contact form only functional after verified endpoint and privacy handling.

## 7. Asset routing
Place the `assets/` directory beside `index.html` without changing names. Use relative URLs (`./assets/...`) so static subdirectory hosting works. For CSS files in a nested folder, resolve asset paths relative to the CSS file.
- JP_Co_Hero_Wave_Poster.png — master dark hero image, loading poster, mobile and reduced-motion fallback.
- JP_Co_Smooth_Hero_Wave_1080p.mp4 — optional dark hero motion layer.
- logo_dark_lockup_reference.png — dark horizontal mark reference; inspect padding/background before deployment.
- logo_gold_jp_icon_reference.png — compact monogram reference; inspect raster background.
- logo_light_wordmark_reference.png — alternate light wordmark concept only; not the primary serif master.
- banner_dark_1512x256.png and banner_light_1512x256.png — social cover/composition references; never as hero content or navigation logo.
- email_signature_reference.png — signature only; use live HTML contact details on the site.
- brand_palette.png — legacy swatch reference; current v5 token table overrides it where different.

## 8. Static project structure and theme initialization
Adapt filenames to the existing project; do not unnecessarily restructure working pages.
```
index.html
services.html
approach.html
about.html
contact.html
styles.css
main.js
assets/  (exact files supplied)
```
Place this small script in each page head before the stylesheet, with appropriate CSP handling if deployed:
```html
<script>
  try {
    const choice = localStorage.getItem('jp-theme');
    const system = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    document.documentElement.dataset.theme = ['light','dark'].includes(choice) ? choice : system;
  } catch (_) {
    document.documentElement.dataset.theme = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
</script>
```
Implement an accessible native button to toggle the theme, update its accessible label/state, persist explicit choice when storage is available, and follow system changes only if no explicit choice exists. Keep the hero dark in either theme. Use a real button for mobile navigation with aria-expanded and aria-controls. For contact, link to the supplied mailto/tel until a verified form endpoint exists; never simulate delivery. Preview using a local static server (for example `python -m http.server 8000`), then verify deployment from the intended base path.

## 9. Claude deliverables and acceptance
Deliver static HTML5 pages, one shared stylesheet (styles.css), and vanilla JavaScript (main.js). Use semantic HTML sections, shared CSS classes and small JS functions for Header, ThemeToggle, HeroMedia, MotionControl, ServiceCard, ProcessSteps, ContactForm and Footer. Keep content and navigation usable without JavaScript. No build step or dependency installation. Provide source, README, local preview instructions and launch checklist. Add metadata, favicon, sitemap and robots with verified production URL only. Check mobile/tablet/desktop, both themes, reduced motion, pause/resume, video error/autoplay block, keyboard focus, contrast over every frame, no horizontal overflow and acceptable load performance. Verify actual contact links/domain and legal/brand clearance. Do not redraw the master hero artwork or replace the gold monogram with an invented mark.

**Instruction to Claude:** Treat this v5 brief as the primary source of truth. Use the exact included poster and video for the hero, preserve the wave geometry and existing identity, implement the cinematic hero in both themes by default, and deliver a fully responsive, accessible website. Where raster logos are unsuitable for production, flag them for approved master artwork rather than inventing replacements.
