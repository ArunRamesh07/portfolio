# Arunkarthick Ramesh: Engineering Portfolio

A personal, employer-neutral portfolio built with plain HTML5, CSS3 and vanilla JavaScript.
No frameworks, no build step, no backend and no paid service. It works on GitHub Pages or any static host.

## 1. Folder structure

```
portfolio/
├── index.html                 The whole site (all 9 sections). Edit text here.
├── css/portfolio.css             All styling. Colours are variables at the top (:root).
├── js/main.js                 Menu, scroll highlight, reveal effects, project filter, copy email.
├── assets/
│   ├── images/
│   │   ├── photo.jpg          Hero portrait, 650 px wide
│   │   ├── photo-sm.jpg       Hero portrait, 480 px wide (small phones)
│   │   ├── photo-wide.jpg     Wide photo used in the International section
│   │   ├── og-image.png       Preview picture when the link is shared (1200 x 630)
│   │   ├── favicon.svg        Browser tab icon
│   │   └── projects/*.svg     Project illustrations (replaceable, see section 5)
│   └── resume/Arunkarthick-Ramesh-Resume.pdf    The "Download resume" file
├── tools/make_project_svgs.py Optional: regenerates the illustrations
├── robots.txt, sitemap.xml    Search engine files
```

## 2. Run it locally

Option A, quickest: double-click `index.html`. It opens in your browser.

Option B, closer to a real website (recommended):

```bash
cd portfolio
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Stop with `Ctrl+C`.

## 3. Publish it online (free)

**GitHub Pages, using your existing `portfolio` repository**

1. Open your repository on GitHub.
2. Replace the old files with the files from this folder (Add file, Upload files, drag everything in, commit).
   Your old `resume.html` and `images/` folder are no longer used by the new `index.html`; keep or delete them as you prefer.
3. Go to Settings, Pages. Under "Build and deployment" choose "Deploy from a branch", branch `main`, folder `/ (root)`, Save.
4. After about a minute the site is live at `https://<your-username>.github.io/<repository-name>/`.

**Other free hosts** (Netlify, Cloudflare Pages, Vercel): create a new site, drag the whole folder in. No settings needed.

**After publishing, do these three small things**

- In `index.html`, search for `arunramesh07.github.io/portfolio` and replace it with your real address
  (it appears in `canonical`, `og:url`, `og:image` and the structured data).
- Do the same in `robots.txt` and `sitemap.xml`.
- Share the link in a chat or on LinkedIn once to check that the preview picture appears.

A custom domain is optional: Settings, Pages, Custom domain, then follow GitHub's DNS steps.

## 4. Update the content

Everything is plain text in `index.html`. Each section starts with a comment such as `<!-- 4. EXPERIENCE -->`.

| To change | Where |
|---|---|
| Headline numbers on the home page | `<ul class="metrics">`. Change the text, and `data-count` (the number that counts up). |
| About text, target industries | Section `#about` |
| Skills | Section `#skills`: each `<li>` is one skill, the `<em>` is its level note |
| A job | Section `#experience`: copy a `<article class="card role-card">` block |
| Awards, improvement table | Section `#achievements` |
| Certifications | Section `#education`, the `cert-list` |
| Email, LinkedIn | Section `#contact`, and the `mailto:` links (search for the old address) |
| Colours | `css/portfolio.css`, the variables under `:root` (`--navy`, `--blue`, `--cyan` ...) |

Keep claims factual. If a number changes (for example years of experience), also update it in the page title, meta description and `og:description` near the top of `index.html`.

**Adding a project:** in section `#projects`, copy one `<article class="card project reveal" ...>` block and edit:

- `data-cat` : one or more of `structural`, `automation`, `tooling`, `quality` (space separated). This drives the filter buttons.
- the `<img>` file name and its `alt` text (describe what the picture shows)
- the heading, challenge, what you did, and the result line

**Updating the resume:** save the new PDF over `assets/resume/Arunkarthick-Ramesh-Resume.pdf` (same file name keeps the buttons working).
The PDF is public, so check it contains only the contact details you want everyone to see.

## 5. Replace the project images and the photo

**Project images**

1. Put your image in `assets/images/projects/`. JPG, PNG, WebP or SVG all work.
   Use a 16:9 shape, around 1200 x 675 px, and keep each file under about 200 KB (use <https://squoosh.app> to shrink).
2. In `index.html`, change the `src` of that project's `<img>` and write a new `alt` text.
3. Do not publish drawings, screenshots or numbers that belong to your employer or a customer unless you have permission.

**Portrait**

The hero shows your head and shoulders in full. To change it, crop the new picture to a portrait shape of about 6:7
(for example 650 x 754 px) so the whole face stays inside, and save it over `photo.jpg`. Save a 480 px wide copy as `photo-sm.jpg`.
If the proportions differ, update `width`/`height` on the `<img>` in the hero and the `aspect-ratio` line under `.portrait img` in `css/portfolio.css`.
The wide photo in the International section is `photo-wide.jpg` (about 1200 x 628 px). Refresh `og-image.png` if you want the shared preview to match.

## 6. Quality notes

- Responsive layout tested at desktop, tablet and phone widths.
- Accessibility: skip link, landmarks, one `h1`, keyboard-friendly menu and filters, visible focus, image `alt` text, reduced-motion support, colour contrast chosen for readability.
- Performance: no libraries or web fonts, images in three sizes, lazy-loaded project images, small CSS and JavaScript files.
- SEO: title, description, canonical, Open Graph and Twitter tags, structured data (Person), `robots.txt`, `sitemap.xml`.
- Without JavaScript the site is fully readable. Only the animations, filter and mobile menu need it.

To check quality yourself, open the page in Chrome, press F12, choose "Lighthouse", and run it for Performance, Accessibility and SEO.
