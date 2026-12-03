import json
import smtplib
from pathlib import Path

import pytest

import app as site
import content

ROOT = Path(__file__).resolve().parent.parent
TEXT_FILES = [p for p in ROOT.rglob("*") if p.suffix in {".py", ".html", ".css", ".js", ".md", ".txt", ".json", ".example"}
              and not {".git", ".venv", "dist", "__pycache__"} & set(p.parts) and p.name != "logo_points.json"]


@pytest.fixture()
def client(monkeypatch):
    for key in ("SMTP_HOST", "SMTP_USER", "SMTP_PASSWORD", "SMTP_PORT", "SMTP_FROM", "CONTACT_TO"):
        monkeypatch.delenv(key, raising=False)
    site.app.config.update(TESTING=True)
    with site.app.test_client() as c:
        yield c


GOOD = {"name": "Asha", "contact": "asha@example.com", "service": "Graphic Designing", "plan": "Standard", "message": "We need a new logo."}


def esc(text):
    return text.replace("&", "&amp;").replace("'", "&#39;")


def test_home_has_every_section(client):
    html = client.get("/").get_data(as_text=True)
    for anchor in ("home", "about", "why", "services", "process", "clients", "pricing", "blog", "testimonials", "contact"):
        assert f'id="{anchor}"' in html
    assert "<span data-scr>Adon Mevix</span>" in html
    assert "Impossible to Miss, Built by Adon Mevix" in html
    assert "What we can help you with" in html
    for gone in ("Capabilities", "What are you looking for", "of 16 services", "about-rocket"):
        assert gone not in html


def test_top_menu_opens_separate_pages(client):
    html = client.get("/").get_data(as_text=True)
    nav = html.split('<nav class="pill"', 1)[1].split("</nav>", 1)[0]
    for label, href in (("About", "/about"), ("Services", "/services"), ("Explore our Work", "/work"),
                        ("Pricing", "/pricing"), ("Blog", "/blog"), ("Get in touch", "/contact")):
        assert f'href="{href}"' in nav and label in nav
    assert "How we work" not in nav and "#" not in nav


def test_every_page_renders(client):
    paths = ["/about", "/services", "/work", "/pricing", "/blog", "/contact"]
    paths += [f"/services/{s['slug']}" for s in content.SERVICES] + [f"/blog/{p['slug']}" for p in content.POSTS]
    for path in paths:
        assert client.get(path).status_code == 200, path
    assert client.get("/services/not-a-service").status_code == 404


def test_all_16_services_have_their_own_page(client):
    hub = client.get("/services").get_data(as_text=True)
    assert len(content.SERVICES) == 16
    for service in content.SERVICES:
        assert f'href="/services/{service["slug"]}"' in hub
        page = client.get(f"/services/{service['slug']}").get_data(as_text=True)
        assert esc(service["name"]) in page and len(service["includes"]) >= 4


def test_about_page_order_and_team(client):
    html = client.get("/about").get_data(as_text=True)
    # About the company -> Our team -> Why choose Adon Mevix; no pillars or How we work here.
    order = [html.index("About the company"), html.index('id="team"'), html.index("Why choose Adon Mevix?")]
    assert order == sorted(order)
    assert "Three operational pillars" not in html and 'id="process"' not in html
    names = [m["name"] for m in content.TEAM]
    assert names == ["Arin Anand", "Shashwat Shrivastava", "Kishlay Kumar Singh"]
    positions = [html.index(n) for n in names]
    assert positions == sorted(positions)  # founder first in the page, so first on phones
    assert [m["role"] for m in content.TEAM] == ["Founder & Creative Director", "Co-Founder & CIO", "Marketing Lead & CFO"]
    assert 'src="/static/img/team/arin-anand.jpg"' in html
    assert html.count("Photo coming soon") == 2  # Shashwat and Kishlay until their photos are added


def test_service_cards_have_no_text_animation(client):
    html = client.get("/").get_data(as_text=True)
    helix = html.split('<div class="helix">', 1)[1].split('</section>', 1)[0]
    assert "data-scr" not in helix


def test_add_ons_are_the_new_twelve(client):
    names = [name for name, _ in content.ADDONS["items"]]
    assert names == ["Product Photography", "SEO", "WhatsApp Marketing", "Email Marketing", "LinkedIn Marketing",
                     "Product and Label Designing", "Business Card Designing", "Influencer Marketing", "Video Shoots",
                     "Drone Shoots", "WhatsApp Business API", "Monthly Management"]
    html = client.get("/pricing").get_data(as_text=True)
    for name in names:
        assert esc(name) in html


def test_placeholders_until_real_content_is_added(client):
    home = client.get("/").get_data(as_text=True)
    assert home.count("Client review coming soon.") == content.TESTIMONIAL_PLACEHOLDERS
    assert home.count("Your client logo") == content.CLIENT_PLACEHOLDERS * 4  # 2 rows x 2 copies
    work = client.get("/work").get_data(as_text=True)
    assert work.count("Work sample coming soon") == content.WORK_PLACEHOLDERS


def test_packages_and_contact_details(client):
    html = client.get("/pricing").get_data(as_text=True)
    for pack in content.PACKAGES.values():
        for plan in pack["plans"]:
            assert plan["price"] in html
    contact = client.get("/contact").get_data(as_text=True)
    assert "adonmevix@gmail.com" in contact
    assert "+91 92341 93677" in contact and 'href="tel:+919234193677"' in contact


def test_brand_is_written_adon_mevix(client):
    html = client.get("/").get_data(as_text=True)
    assert "ADON Mevix" not in html
    assert "Adon Mevix" in html


def test_logo_points_file_is_valid():
    points = json.loads((ROOT / "static" / "data" / "logo_points.json").read_text())
    assert len(points) > 1000 and all(len(p) == 3 for p in points[:50])


def test_static_assets_exist(client):
    for path in ("css/site.css", "js/stage.js", "js/site.js", "img/logo.png", "img/favicon.png", "data/logo_points.json"):
        assert client.get(f"/static/{path}").status_code == 200


def test_no_em_dashes_anywhere():
    offenders = [str(p.relative_to(ROOT)) for p in TEXT_FILES if chr(0x2014) in p.read_text(encoding="utf-8")]
    assert offenders == []


def test_contact_requires_fields(client):
    resp = client.post("/api/contact", json={"name": "", "contact": "", "message": ""})
    assert resp.status_code == 400
    assert set(resp.get_json()["errors"]) == {"name", "contact", "message"}


def test_contact_reports_when_email_is_not_set_up(client):
    resp = client.post("/api/contact", json=GOOD)
    assert resp.status_code == 503
    assert resp.get_json() == {"ok": False, "reason": "not_configured", "email": "adonmevix@gmail.com"}


def test_contact_honeypot_is_silently_accepted(client):
    resp = client.post("/api/contact", json={**GOOD, "website": "spam.example"})
    assert resp.status_code == 200 and resp.get_json()["ok"] is True


def test_contact_sends_email(client, monkeypatch):
    sent = []

    class FakeSMTP:
        def __init__(self, host, port, timeout=None):
            self.host = host
        def __enter__(self):
            return self
        def __exit__(self, *exc):
            return False
        def starttls(self, context=None):
            pass
        def login(self, user, password):
            pass
        def send_message(self, msg):
            sent.append(msg)

    monkeypatch.setenv("SMTP_HOST", "smtp.gmail.com")
    monkeypatch.setenv("SMTP_USER", "adonmevix@gmail.com")
    monkeypatch.setenv("SMTP_PASSWORD", "app-password")
    monkeypatch.setattr(smtplib, "SMTP", FakeSMTP)
    resp = client.post("/api/contact", json=GOOD)
    assert resp.status_code == 200 and resp.get_json()["ok"] is True
    assert sent[0]["To"] == "adonmevix@gmail.com"
    assert sent[0]["Reply-To"] == GOOD["contact"]
    assert "We need a new logo." in sent[0].get_content()
