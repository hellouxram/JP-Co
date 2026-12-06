# Open items

Last updated 7 December 2026. The site is live at https://www.jpandcotech.com. Tick items off as you go.

## 1. Company and legal
- [ ] Registration as **JP & Co. Technologies LLP** is in progress. Once it's done, add the LLP name, LLPIN and registered office to `/privacy/`, `/terms/` and the footer. Until then, use only the brand name "JP & Co. Technologies" and don't add a legal suffix.
- [ ] Have a lawyer review the Privacy Policy and Terms. India's DPDP Act 2023 is likely to apply.
- [ ] Get trademark clearance for "JP & Co." and the JP monogram.
- [ ] Keep every claim on the site verifiable. Don't add testimonials, metrics or client logos until each one is confirmed. Client apps must stay labelled as client-owned, not JP & Co. products.

## 2. Domain and email
- [ ] Turn on **Enforce HTTPS** in Settings → Pages if it isn't on already. Decide whether the apex domain redirects to `www`.
- [ ] Check that SPF, DKIM and DMARC are set up for **info@jpandcotech.com**, the only contact address on the site. The site shows no phone number and no personal email.

## 3. Contact form (Google Apps Script)
- [ ] Send a real test enquiry from desktop and mobile. Confirm it reaches info@jpandcotech.com and that Reply goes to the visitor.
- [ ] Temporarily break the endpoint and confirm the error state appears instead of "received".
- [ ] Watch for spam. The honeypot is the only filter right now, so add rate limiting or a CAPTCHA if spam shows up.

## 4. Brand assets
- [ ] Commission vector masters (SVG/PDF) of the JP monogram and the JP & Co. lockup. The current files are background-removed rasters (see `docs/ASSETS.md`).
- [ ] Re-export the favicons, app icons and `og-image-1200x630.png` from the vector masters once they exist.
- [ ] Confirm usage rights for all imagery, including the wave artwork.

## 5. Content
- [ ] Replace the SVG illustrations on the client app cards with real screenshots or app-store links.
- [ ] Record two demo automation videos for the packages page.

## 6. Listings and search
- [ ] Create a Google Business Profile as "JP & Co. Technologies".
- [ ] Create listings on Clutch, Crunchbase, GoodFirms and Bing Places, then add their URLs to `sameAs` in the Organization JSON-LD.
- [ ] After publishing important page changes, request indexing in Search Console (property `sc-domain:jpandcotech.com`).
- [ ] Mid-January 2027: check the brand search results and what AI assistants say about JP & Co.

## 7. Analytics
- [ ] Decide whether you need analytics. If you add any, choose a cookieless tool, or put a consent banner in front of anything that sets cookies, and update the Privacy Policy.

## 8. QA (repeat after big changes)
- [ ] Lighthouse on mobile and desktop, aiming for 90+ in every category.
- [ ] Widths 320, 375, 768, 1024, 1280 and 1920 px. Safari, Chrome, Firefox and Edge.
- [ ] Keyboard-only pass (skip link, mobile menu, form errors) and a screen reader pass (VoiceOver, NVDA).
- [ ] Reduced motion on: the hero video shouldn't play. Zoom to 200% and 400% with no horizontal scroll.
- [ ] Proofread for **JP & Co.**, **Lakshmi Narayana (Ram)** and **CEO & Founder**. Never use the word "cheap".
