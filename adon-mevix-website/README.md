# Adon Mevix website

**Impossible to Miss, Built by Adon Mevix**

A 3D website for Adon Mevix, built with **Python (Flask)**. About 100,000
glowing particles morph between seven scenes as you scroll, starting with the
Adon Mevix knight drawn in particles at the centre of the home page.

### Home page (scroll)

| Scroll | 3D scene | Section |
| --- | --- | --- |
| 1 | Knight logo inside a light ring | Adon Mevix: Impossible to Miss, Built by Adon Mevix |
| 2 | Burst of light | About us |
| 3 | Rotating particle torus | Why choose Adon Mevix? and the three operational pillars |
| 4 | DNA double helix | What we can help you with: 16 service cards revolve around the DNA |
| 5 | Glowing honeycomb wall | How we work and Our trusted clients |
| 6 | Spiral galaxy | Pricing and add-on services |
| 7 | Ember forest | Blog, Testimonials and Let's work together |

### Separate pages (top menu)

| Menu | Page | What's on it |
| --- | --- | --- |
| About | `/about` | About the company, our team (3 people), why choose Adon Mevix |
| Services | `/services` | All 16 services as buttons, each opening its own page at `/services/<name>` |
| Explore our Work | `/work` | Gallery of work samples with category filters and a larger view |
| Pricing | `/pricing` | Social media and website packages, add-on services |
| Blog | `/blog` | All posts, each on its own page at `/blog/<name>` |
| Get in touch | `/contact` | Contact details and the enquiry form |

Theme: black and dark purple. Headings in **Alice**, body text in **Lora**.

## Project layout

```
app.py                 Flask app: every page, /api/contact, /healthz
content.py             All site copy: services, team, packages, blog, contact details
templates/             Jinja templates: one per page, plus _parts.html (shared blocks)
static/css/site.css    Styles
static/js/stage.js     WebGL particle engine (runs in the browser)
static/js/site.js      Scroll scenes, DNA cards, process path, tabs, gallery, form
static/img/            Logo, favicon, touch icon (add team/, work/, clients/ here)
static/data/           Logo particle points (made from the logo)
tools/make_logo_assets.py  Rebuilds the logo files and particle points
freeze.py              Exports a static copy of every page (for GitHub Pages)
tests/                 pytest tests
source/                Original logo artwork
```

## Run it on your computer

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
flask --app app run --debug
```

Open http://127.0.0.1:5000. Run the tests with `pytest`.

## Edit the content

Everything a visitor reads is in `content.py`: the 16 services, the How we work
stages, both package sets and prices, add-ons, blog posts and contact details.
Change it, save, refresh. Use normal hyphens (-), never em dashes: a test fails
if one slips in.

### Things to add before launch

The site shows clearly marked placeholders until these are added in `content.py`:

| What | Where | How |
| --- | --- | --- |
| Team photos | `TEAM` | Arin's photo is in. Add `shashwat-shrivastava.jpg` and `kishlay-kumar-singh.jpg` to `static/img/team/`. Portrait photos, about 4:5, work best. |
| Work samples | `WORK` | Put images in `static/img/work/` and add one entry per sample. |
| Customer reviews | `TESTIMONIALS` | Add real reviews only, with the customer's permission. |
| Client logos | `CLIENTS` | See below. |

### Add your client logos

The Trusted Clients strip shows placeholder slots until you add real logos:

1. Put each logo in `static/img/clients/` (transparent PNG or SVG works best).
2. In `content.py`, add one line per client to `CLIENTS`:

```python
CLIENTS = [
    {"name": "Company name", "logo": "img/clients/company.png"},
    {"name": "Another company", "logo": "img/clients/another.svg"},
]
```

Logos show in white and light up in full colour on hover.

### Add a blog post

Add an entry to `POSTS` in `content.py` with a `slug`, title, category, date,
read time, excerpt and body. It appears on the home page and the blog page, and
gets its own page at `/blog/<slug>`.

### Facebook link

`CONTACT_DETAILS["facebook_url"]` is empty, so the Facebook page shows as text.
Paste the page link there to make it clickable.

## Change the logo

```bash
python tools/make_logo_assets.py path/to/new-logo.png
```

This removes the white background, makes the favicon and touch icon, and
re-samples the logo into the particle points the 3D intro draws.

## Contact form email

The form posts to `/api/contact`, which emails the enquiry when these
environment variables are set (see `.env.example`):

| Variable | Example |
| --- | --- |
| `SMTP_HOST` | `smtp.gmail.com` |
| `SMTP_PORT` | `587` (or `465` for SSL) |
| `SMTP_USER` | `adonmevix@gmail.com` |
| `SMTP_PASSWORD` | a Gmail app password, never the normal password |
| `SMTP_FROM` | `adonmevix@gmail.com` |
| `CONTACT_TO` | where enquiries go, defaults to `adonmevix@gmail.com` |

For Gmail, turn on 2-step verification, then create an app password at
myaccount.google.com/apppasswords and use it as `SMTP_PASSWORD`.

Without these settings the site still works: the form copies the visitor's
message and asks them to email adonmevix@gmail.com or call, so no enquiry is
lost silently.

## Deploy to GitHub Pages

This repository includes a GitHub Actions workflow at
`.github/workflows/pages.yml`. It installs Flask, runs `python freeze.py`,
and publishes the generated `dist/` directory to GitHub Pages.

### Enable GitHub Pages once

1. Open the repository on GitHub.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**.
4. Save the setting.

After that, every push to `main` that changes `adon-mevix-website/` automatically
builds and publishes the site. You can also start a deployment manually from
the repository's **Actions** tab using **Deploy static site to GitHub Pages**.

GitHub Pages is a static host, so it does not run Flask or the `/api/contact`
email endpoint. The exported site keeps its pages, styling, assets and browser
interactions; the contact form uses its copy-and-email fallback instead of
sending mail from the server.

## Notes

- The 3D runs on WebGL2 in the visitor's browser; phones get fewer particles.
  Browsers without WebGL2 see a dark purple gradient with all content intact.
- Motion is reduced for visitors who turn on "reduce motion" in their settings.
- Prices and package details come from the Adon Mevix deck. The blog articles
  are rewritten from the posts on the current site; review them before launch.
