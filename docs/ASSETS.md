# Brand assets

## What is here

| File | Source | Used for |
|---|---|---|
| `brand-source/linkedin_banner_final_1584x396.png` | Final approved LinkedIn banner, extracted unmodified from *JP_Co_Brand_Guidelines.docx* (v2.0) | Reference only (and LinkedIn cover). Not used as a website header or hero. |
| `brand-source/email_signature_ram_1200x300.png` | Founder email signature, extracted unmodified from the guidelines | Reference only. Not used on the website. |
| `site/assets/brand/jp-co-lockup-on-dark.{webp,png}` (672 × 158) | Crop of the lockup (monogram, divider, wordmark, descriptor) from the final banner, with the baked navy background removed | Header and footer logo, on navy only |
| `site/assets/brand/jp-monogram-gold.{webp,png}` (162 × 158) | Crop of the gold JP monogram from the final banner, background removed | About page founder panel |
| `brand-source/jp-co-lockup-baked-reference.png` | Same crop with its original background left in place | Reference for checking the derived files |
| `site/favicon-32.png`, `site/apple-touch-icon.png` | Monogram on a `#0B1F3B` tile | Browser and home-screen icons |
| `site/og-image-1200x630.png` | Lockup and tagline from the banner, centred on `#0B1F3B` | Open Graph and Twitter card image |

## How the logo files were made

The individual PNG kit files listed in the brief (`logo_usage_dark_reference.png`, `logo_monogram_gold_reference.png`, `hero_background_2400x1050.png` and so on) were not supplied with this build. The only approved artwork available was the final banner and email signature embedded in the brand guidelines document.

The logo files were cropped from the final banner at its native resolution. They were not redrawn, recoloured, stretched or retyped. The navy background was removed with a colour-to-alpha step: each pixel's opacity is worked out from its distance to the banner's background colour (`#04182B`). This keeps the letterforms and the gold gradient exactly as they appear in the banner, while letting the logo sit on the brand navy `#0B1F3B`, which is slightly lighter than the banner background.

**Limits.** These files are raster images at roughly 1× resolution for the header and below 1× for very large displays. They are fine as interim assets. Before launch, replace them with exports from a professionally redrawn vector master (see `TODO_BEFORE_LAUNCH.md`).

## Replacing the files

1. Export the new transparent lockup as WebP and PNG, keep the filenames above, and put them in `site/assets/brand/`.
2. If the aspect ratio changes, update the `width` and `height` attributes on the logo `<img>` tags in every page, so the browser reserves the right space and the layout doesn't shift as images load.
3. Use the lockup only on navy surfaces. A light-background (navy wordmark) version has not been approved yet.
4. The hero background is an inline SVG ribbon in `site/index.html`, animated by `site/js/site.js`.

## Update, 28 Nov 2026: final logo kit

All brand images on the site are now generated from the founder's final logo kit (Desktop/JP&Co):

| Site file | Made from | How |
|---|---|---|
| `assets/brand/jp-co-lockup-on-dark.(png/webp)` | `JP & Co. Logo_light.png` | Trimmed; navy wordmark and divider recoloured to ivory `#F8F5EB` for navy surfaces. 643×176 |
| `assets/brand/jp-co-lockup-on-light.(png/webp)` | `JP & Co. Logo_light.png` | Trimmed, original colours, for ivory/white surfaces. 643×176 |
| `assets/brand/jp-monogram-gold.(png/webp)` | `JP & Co. Icon_light.png` | Trimmed transparent gold monogram. 339×320 |
| `favicon.ico`, `favicon-32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | `Fav.png` | Resized |
| `og-image-1200x630.png` | `JP & Co. Luxury Tech Banner.png` | Scaled to 1200 wide on a blurred extension of itself |

The kit is still raster (PNG). A vector master (SVG) is still recommended for print and very large sizes.

## Homepage hero video (Nov 2026)

| File | Source | Use |
| --- | --- | --- |
| `site/assets/hero/jp-co-hero-wave-1080p.mp4` | `JP_Co_Smooth_Hero_Wave_1080p.mp4`, unchanged (H.264, 1920×1080, 30 fps, 12 s loop, no audio, ~2 MB, moov at start) | Full-width homepage hero background: autoplay, muted, loop, playsinline, `object-fit: cover` |
| `site/assets/hero/jp-co-hero-wave-poster.webp` / `.jpg` | Supplied poster PNG, converted | Video poster while loading, and the static background for `prefers-reduced-motion` |

## Brand Guidelines v5.0 (30 Nov 2026)

- `brand-source/v5/` holds the v5 guidelines (.docx), the website brief (.md) and the logo/palette reference PNGs. They are not published.
- `site/assets/hero/JP_Co_Hero_Wave_Poster.png` is the v5 poster master, byte-identical to the kit file. `jp-co-hero-wave-poster.webp` is a WebP copy of the same image for faster loading; browsers without WebP get the PNG.
- `site/assets/hero/jp-co-hero-wave-1080p.mp4` is byte-identical to the kit's `JP_Co_Smooth_Hero_Wave_1080p.mp4` (checked with `cmp`); it keeps its existing name.
- The header uses the existing trimmed lockups (navy wordmark on light, ivory on dark) cut from the approved banner. The kit's logo PNGs have baked-in backgrounds and are kept as references only, as the brief advises.
