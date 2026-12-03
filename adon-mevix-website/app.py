"""Adon Mevix immersive website.

Run locally:
    pip install -r requirements.txt
    flask --app app run --debug        # or: python app.py

The page is rendered by Flask from content.py. The 3D scenes run in the
browser (static/js/stage.js), because WebGL only exists there.
"""
from __future__ import annotations

import os
import re
import smtplib
import ssl
from email.message import EmailMessage
from pathlib import Path

from flask import Flask, abort, jsonify, render_template, request

import content

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__)

# Longest value accepted for each contact form field.
FIELD_LIMITS = {"name": 80, "contact": 120, "service": 80, "plan": 40, "message": 2000}
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


GROUP_LABELS = dict(content.GROUPS)


def static_exists(rel_path: str) -> bool:
    return bool(rel_path) and (BASE_DIR / "static" / rel_path).is_file()


def page_context(page: str = "home") -> dict:
    """Everything the templates need. `page` marks the current menu item."""
    first_index = {}
    for i, service in enumerate(content.SERVICES):
        first_index.setdefault(service["group"], i)
    groups = [(gid, label, first_index[gid]) for gid, label in content.GROUPS if gid in first_index]
    plan_options = [plan["name"] for pack in content.PACKAGES.values() for plan in pack["plans"]]
    team = [dict(member, has_photo=static_exists(member.get("photo", ""))) for member in content.TEAM]
    return {
        "page": page,
        "site": content.SITE,
        "details": content.CONTACT_DETAILS,
        "nav": content.NAV,
        "pages": content.PAGES,
        "about": content.ABOUT,
        "why": content.WHY,
        "pillars": content.PILLARS,
        "services": content.SERVICES,
        "services_heading": content.SERVICES_HEADING,
        "groups": groups,
        "group_labels": GROUP_LABELS,
        "process": content.PROCESS,
        "clients": content.CLIENTS,
        "placeholders": range(content.CLIENT_PLACEHOLDERS),
        "packages": content.PACKAGES,
        "addons": content.ADDONS,
        "posts": content.POSTS,
        "team": team,
        "work": content.WORK,
        "work_placeholders": range(content.WORK_PLACEHOLDERS),
        "testimonials": content.TESTIMONIALS,
        "testimonial_placeholders": range(content.TESTIMONIAL_PLACEHOLDERS),
        "contact": content.CONTACT,
        "plan_options": plan_options,
    }


@app.get("/")
def home():
    return render_template("index.html", **page_context("home"))


@app.get("/about")
def about():
    return render_template("about.html", **page_context("about"))


@app.get("/services")
def services():
    return render_template("services.html", **page_context("services"))


@app.get("/services/<slug>")
def service_detail(slug: str):
    index = next((i for i, s in enumerate(content.SERVICES) if s["slug"] == slug), None)
    if index is None:
        abort(404)
    service = content.SERVICES[index]
    related = [s for s in content.SERVICES if s["group"] == service["group"] and s["slug"] != slug]
    nxt = content.SERVICES[(index + 1) % len(content.SERVICES)]
    return render_template("service.html", service=service, related=related, next_service=nxt, **page_context("services"))


@app.get("/work")
def work():
    return render_template("work.html", **page_context("work"))


@app.get("/pricing")
def pricing():
    return render_template("pricing.html", **page_context("pricing"))


@app.get("/blog")
def blog():
    return render_template("blog.html", **page_context("blog"))


@app.get("/blog/<slug>")
def blog_post(slug: str):
    post = next((p for p in content.POSTS if p["slug"] == slug), None)
    if post is None:
        abort(404)
    return render_template("post.html", post=post, **page_context("blog"))


@app.get("/contact")
def contact_page():
    return render_template("contact.html", **page_context("contact"))


@app.errorhandler(404)
def not_found(_err):
    return render_template("404.html", **page_context("404")), 404


def smtp_settings() -> dict | None:
    """Mail settings from environment variables, or None if not set up."""
    host, user, password = (os.environ.get(k, "").strip() for k in ("SMTP_HOST", "SMTP_USER", "SMTP_PASSWORD"))
    if not (host and user and password):
        return None
    return {
        "host": host,
        "port": int(os.environ.get("SMTP_PORT", "587")),
        "user": user,
        "password": password,
        "sender": os.environ.get("SMTP_FROM", user),
        "to": os.environ.get("CONTACT_TO", content.CONTACT_DETAILS["email"]),
    }


def send_enquiry(cfg: dict, form: dict) -> None:
    msg = EmailMessage()
    msg["Subject"] = f"New enquiry from {form['name']} - {form['service'] or 'website'}"
    msg["From"] = cfg["sender"]
    msg["To"] = cfg["to"]
    if EMAIL_RE.match(form["contact"]):
        msg["Reply-To"] = form["contact"]
    msg.set_content(
        "\n".join(
            [
                f"Name: {form['name']}",
                f"Email / phone: {form['contact']}",
                f"Service: {form['service'] or 'Not sure yet'}",
                f"Plan: {form['plan'] or 'Not decided'}",
                "",
                form["message"],
            ]
        )
    )
    context = ssl.create_default_context()
    if cfg["port"] == 465:
        with smtplib.SMTP_SSL(cfg["host"], cfg["port"], context=context, timeout=15) as smtp:
            smtp.login(cfg["user"], cfg["password"])
            smtp.send_message(msg)
    else:
        with smtplib.SMTP(cfg["host"], cfg["port"], timeout=15) as smtp:
            smtp.starttls(context=context)
            smtp.login(cfg["user"], cfg["password"])
            smtp.send_message(msg)


@app.post("/api/contact")
def contact_api():
    data = request.get_json(silent=True) or request.form.to_dict()
    if not isinstance(data, dict):
        data = {}
    # Hidden "website" field: people leave it empty, spam bots fill it in.
    if str(data.get("website", "")).strip():
        return jsonify(ok=True)

    form = {key: str(data.get(key, "")).strip()[:limit] for key, limit in FIELD_LIMITS.items()}
    errors = {}
    if not form["name"]:
        errors["name"] = "Please add your name."
    if not form["contact"]:
        errors["contact"] = "Add an email or phone number so we can reply."
    if not form["message"]:
        errors["message"] = "Tell us a little about what you need."
    if errors:
        return jsonify(ok=False, errors=errors), 400

    cfg = smtp_settings()
    if cfg is None:
        return jsonify(ok=False, reason="not_configured", email=content.CONTACT_DETAILS["email"]), 503
    try:
        send_enquiry(cfg, form)
    except (smtplib.SMTPException, OSError) as exc:
        app.logger.error("Contact email failed: %s", exc)
        return jsonify(ok=False, reason="send_failed", email=content.CONTACT_DETAILS["email"]), 502
    return jsonify(ok=True)


@app.get("/healthz")
def healthz():
    return jsonify(ok=True)


@app.after_request
def headers(resp):
    resp.headers.setdefault("X-Content-Type-Options", "nosniff")
    resp.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    if request.path.startswith("/static/"):
        resp.headers.setdefault("Cache-Control", "public, max-age=86400")
    return resp


if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", "5000")))
