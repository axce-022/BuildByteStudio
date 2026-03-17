## BuildByTestudio — Static Brochure Site (HTML/CSS/JS)

This repo contains a **static, SEO-first brochure website** for BuildByTestudio (custom digital portraits).

### What’s included
- **Pages**
  - `/index.html`
  - `/portfolio/index.html`
  - `/custom-portrait/index.html`
  - `/about/index.html`
  - `/faq/index.html` (includes FAQ JSON-LD)
  - `/blog/index.html`
  - `/blog/post-1.html` (900–1200 word draft)
  - `/blog/post-2.html` (900–1200 word draft)
  - `/blog/post-3.html` (900–1200 word draft)
  - `/blog/post-4.html` (900–1200 word draft)
  - `/contact/index.html` (success state via `?success=1`)
- **SEO**
  - `/sitemap.xml`
  - `/robots.txt`
  - Open Graph + Twitter meta tags on each page
  - Canonical tags on each page
  - JSON-LD Organization schema on home page
- **Assets**
  - `/assets/css/styles.css`
  - `/assets/js/main.js`
  - `/assets/images/*` (placeholder WebP + JPG + favicons; replace with real portfolio images and logos)

### How to run locally
Because this is static HTML, you can open `index.html` directly. For best results (and correct absolute paths), run a tiny static server:

- PowerShell:

```powershell
cd C:\Users\axce7\Projects\buildbyestudio
python -m http.server 8080
```

Then open `http://localhost:8080/`.

### Replace placeholders (important)
- **GA4**: Replace `G-XXXXXXXXXX` in `/index.html` (and replicate to other pages if you add GA everywhere).
- **Domain**: Replace `https://www.buildbytestudio.com` canonical URLs with your real production domain (or keep if that’s your final).
- **Logos/Favicon**: Replace:
  - `/assets/images/buildbytestudio-logo-primary.png`
  - `/assets/images/favicon-32.png`, `/assets/images/favicon-192.png`, `/assets/images/apple-touch-icon.png`
- **Portfolio images**: Replace placeholder images in `/assets/images/` with real WebP + JPG exports (keep filenames SEO-friendly).

### Forms (lead capture + file upload)
This site includes **front-end validation only**. To receive submissions, connect forms to one of:
- **Netlify Forms**: Add `data-netlify="true"` to `<form>` and a hidden `form-name` field; deploy to Netlify.
- **Formspree**: Set `action="https://formspree.io/f/{your-id}"` and `method="POST"`.
- **Mailchimp**: Use an embedded form endpoint (email capture) and optionally a separate file upload handler.

Notes:
- File uploads are not handled by static hosting unless your provider supports it (Netlify Forms does; Formspree supports paid tiers).
- The “success” UX on `/contact/` uses `?success=1` and client-side redirect (see `/assets/js/main.js`).

### Responsive images guidance (recommended)
For real images, generate multiple sizes and use `srcset`:
- Suggested widths: **640, 960, 1280, 1600**
- Use WebP as primary and JPG as fallback where needed

Example pattern:

```html
<picture>
  <source
    type="image/webp"
    srcset="/assets/images/example-640.webp 640w, /assets/images/example-1280.webp 1280w"
    sizes="(max-width: 640px) 100vw, 50vw"
  />
  <img src="/assets/images/example-1280.jpg" alt="Descriptive alt text" loading="lazy" />
</picture>
```

### WordPress conversion
See `buildbytestudio-theme-readme.txt` for exact steps using WPConvert.ai and a developer-friendly checklist.


