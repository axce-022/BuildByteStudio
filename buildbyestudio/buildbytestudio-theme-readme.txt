BuildByTestudio → WordPress Theme Conversion (WPConvert.ai)
==========================================================

Goal: Convert the static ZIP into a WordPress theme (or page templates) using WPConvert.ai, then finish setup in WordPress.

FILES YOU WILL UPLOAD
- buildbytestudio-static.zip

BEFORE YOU START (Quick checklist)
- Decide if you want: Gutenberg (block editor) OR Elementor output.
- Prepare:
  - Your final domain (canonical URL updates)
  - Brand assets (logo, favicon)
  - Real portfolio images
  - GA4 Measurement ID
- Decide form provider:
  - WP plugin form (WPForms / Gravity Forms / Contact Form 7)
  - OR external: Formspree / Mailchimp / Netlify Forms (if you keep static hosting)

OPTION A — WPConvert.ai (recommended)
1) Go to WPConvert.ai
2) Upload: buildbytestudio-static.zip
3) Choose output type:
   - Gutenberg (recommended for speed + future edits)
   - OR Elementor (if you plan a drag-and-drop workflow)
4) Conversion settings to check:
   - Preserve folder structure / clean URLs for:
     /portfolio/
     /custom-portrait/
     /about/
     /faq/
     /blog/
     /contact/
   - Ensure template parts are created:
     Header, Footer, (optional) Breadcrumb component
   - Ensure SEO meta fields map correctly (title + meta description)
5) Export the generated theme package
6) In WordPress Admin:
   - Appearance → Themes → Add New → Upload Theme → Activate
7) Create pages and map templates:
   - Home → front page template
   - Portfolio → page template
   - Custom Portrait → page template
   - About → page template
   - FAQ → page template
   - Blog → posts page or custom listing
   - Contact → page template

OPTION B — Manual developer conversion (for a dev)
1) Create a theme skeleton:
   - style.css (theme header)
   - functions.php
   - templates:
     header.php, footer.php
     page-home.php, page-portfolio.php, page-custom-portrait.php, page-about.php, page-faq.php, page-contact.php
     home.php (blog listing), single.php (blog posts)
2) Paste the HTML sections into templates:
   - Keep semantic structure: header/nav/main/footer
   - Keep class names stable for future edits
3) Enqueue assets:
   - Enqueue /assets/css/styles.css
   - Enqueue /assets/js/main.js (defer where possible)
4) Convert navigation links to WP functions:
   - Use wp_nav_menu for menu editing
5) Replace forms:
   - Use a WP form plugin (recommended) to handle file uploads + spam protection
   - Replace static form markup with shortcode blocks
6) SEO:
   - Install an SEO plugin (Yoast / Rank Math)
   - Copy meta titles/descriptions from each HTML into WP SEO fields
   - Add Organization schema and FAQ schema (plugin or custom JSON-LD block)
7) Images:
   - Upload to Media Library
   - Use WebP where supported; set alt text
   - Use srcset (WordPress generates this automatically)

POST-CONVERSION CHECKLIST (very important)
- URLs:
  - Confirm all pages load at clean paths (no .html in WP URLs).
- SEO:
  - Check titles + descriptions for each page.
  - Add/verify canonical URLs.
  - Submit sitemap in Google Search Console.
- Performance:
  - Ensure images use lazy loading.
  - Ensure JS is deferred and only loads where needed.
- Accessibility:
  - Keyboard navigation works for menus and forms.
  - Labels are connected to inputs.
  - Visible focus rings.
- Forms:
  - Confirm file upload works.
  - Add spam protection (reCAPTCHA / honeypot).
  - Confirm confirmation message and email routing.

NOTES ABOUT DYNAMIC ELEMENTS
- The static site “forms” currently do client-side validation and show a success message via URL query string.
- In WordPress, these should be replaced with a real form handler/plugin.


