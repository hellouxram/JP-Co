# JP & Co. — Website (plain HTML)

This is the website for **JP & Co.** (Technology Company), live at https://www.jpandcotech.com. It is plain HTML, CSS and a small JavaScript file, with no framework and no build step. Every page is a complete HTML file, so search engines read all of the content straight from the page.

> The original React + TypeScript + Tailwind source is kept on the **`react-source`** branch of this repository. It is no longer used to build the live site.

## Structure

```
site/                      ← everything in here is published
├─ index.html              Home
├─ services/index.html     Services hub
├─ services/<slug>/        One page per service (AI automation, product design, SaaS engineering, product strategy)
├─ approach/index.html     Approach
├─ about/index.html        About
├─ contact/index.html      Contact (enquiry form)
├─ privacy/index.html      Privacy Policy (linked from every footer and the contact form)
├─ 404.html                Not-found page (noindex)
├─ css/site.css            All styles (compiled from the Tailwind design system)
├─ js/site.js              Menu, scroll reveal, hero motion, contact form, footer year
├─ fonts/                  Self-hosted Inter + Playfair Display (no third-party requests)
├─ assets/brand/           Logo lockup + monogram (WebP + PNG)
├─ og-image-1200x630.png, favicon-32.png, apple-touch-icon.png
├─ robots.txt, sitemap.xml, CNAME
brand-source/              Original approved banner, email signature, reference crop (not published)
docs/ASSETS.md             How the logo files were derived
.github/workflows/deploy.yml   Publishes /site to GitHub Pages on every push to main
```

## Editing content

Open the page's `index.html` and edit the text directly. Keep these in mind:

- **Header and footer are repeated in every page.** If you change navigation, contact details or the footer, make the same edit in all six HTML files. Find-and-replace across the `site/` folder is the easiest way to do this.
- **Each page's `<head>` has its own SEO tags:** `<title>`, `<meta name="description">`, Open Graph/Twitter tags and `<link rel="canonical">`. Update them when a page's topic changes.
- **Styling uses the existing utility classes** in `css/site.css`, such as `text-jp-navy`, `bg-jp-ivory`, `py-section` and `text-h2`. Only classes already used somewhere on the site exist in the stylesheet. To add new visual styles, add plain CSS at the end of `site.css`.
- **Keep internal links ending in `/`** (for example `/services/`). This avoids a redirect on GitHub Pages.
- **After adding or removing a page,** update `sitemap.xml`.

Brand colours (light): background `#F7F3EF`, surface `#FFFFFF`, navy/foreground `#071A2D`, text secondary `#5B6470`, gold `#D09830`, gold highlight `#F8D888`, gold soft `#E8D0B0`, gold text `#95651A`, border `#E5DED5`. Dark surfaces: background `#031323`, surface `#081E35`, text secondary `#B9C7D6`, border `#243C56`. Tokens live at the end of `site/css/site.css`. On light backgrounds use gold text `#95651A`, not `#D09830`, for contrast.

## SEO, AEO and GEO

- **Titles and descriptions:** each page's `<head>` has a keyword-led `<title>` (under 65 characters) and description (under 160). Keep the Open Graph and Twitter copies in step.
- **Structured data:** each page has one `<script type="application/ld+json">` block: Organization (with Hyderabad address), WebSite, Person (founder), Service ×4, FAQPage (Home and Services), HowTo (Approach), AboutPage, ContactPage and BreadcrumbList. If you edit an FAQ answer or service text on a page, make the same edit in that page's JSON-LD.
- **Answer-first content:** FAQ sections on Home and Services and the "At a glance" fact sheet on About give search engines and AI assistants complete answers they can quote. Only state facts you can stand behind.
- **AI crawlers:** `robots.txt` names the main AI crawlers as allowed, and `llms.txt` is a plain-markdown summary of the company for AI assistants. Update `llms.txt` when services, FAQs or contact details change.
- **Location:** the site states the city only (Hyderabad, Telangana, India) in the footer, About, Contact, the FAQ and the JSON-LD.

## Contact form

The form is connected to **Formspree** (form ID `xqpqoabj`, endpoint `https://formspree.io/f/xqpqoabj`), which emails each enquiry to ram@jpandcotech.com. Manage submissions, spam settings and allowed domains in the Formspree dashboard. To switch services, change `data-endpoint` and `action` on the `<form>` in `site/contact/index.html`.

With no endpoint set, the form isn't connected to a sending service. It checks the fields, then opens the visitor's email app with the message addressed to ram@jpandcotech.com.

To connect it to Formspree (or any service that accepts a JSON POST):

1. Create a form at formspree.io and copy its endpoint, for example `https://formspree.io/f/abcd1234`.
2. In `site/contact/index.html`, find `<form data-contact-form="" data-endpoint=""` and paste the endpoint between the quotes of `data-endpoint`.
3. Commit and push. `site.js` then switches the button to "Send Enquiry" and removes the "not connected" notice. It shows a success message only after the service confirms delivery.

## Deploying

Every push to `main` publishes the `site/` folder through GitHub Actions (`.github/workflows/deploy.yml`). The custom domain `www.jpandcotech.com` is set in **Settings → Pages**. The `site/CNAME` file is only there in case you switch Pages to "Deploy from a branch".

To check pages on your computer before pushing, run a local web server from the `site` folder. A server is needed because the pages use absolute paths like `/css/site.css`:

```bash
cd site
python3 -m http.server 8080   # then open http://localhost:8080
```

## SEO checklist

- [x] Complete HTML on every page: one `<h1>`, a logical heading order, descriptive links
- [x] A unique title and description on every page, plus Open Graph and Twitter cards
- [x] Canonical URLs, `sitemap.xml`, `robots.txt`, Organization and WebSite structured data
- [x] Fast pages: no framework JavaScript, self-hosted fonts, WebP logo
- [ ] Verify the domain in Google Search Console, submit `sitemap.xml` and request indexing
- [ ] Turn on **Enforce HTTPS** in Settings → Pages
- [ ] Link to the site from LinkedIn, email signatures and directories
