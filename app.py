import json
import os
import random
import string
from urllib.parse import urlparse

from flask import Flask, abort, flash, redirect, render_template, request, url_for


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "local-dev-secret-key")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "storage")
DATA_FILE = os.path.join(DATA_DIR, "urls.json")


def ensure_storage():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump({}, file, indent=2)


def load_urls():
    ensure_storage()
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_urls(urls):
    ensure_storage()
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(urls, file, indent=2, sort_keys=True)


def normalize_url(raw_url):
    raw_url = raw_url.strip()
    if not raw_url:
        return ""

    parsed = urlparse(raw_url)
    if not parsed.scheme:
        raw_url = f"https://{raw_url}"
        parsed = urlparse(raw_url)

    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        return ""

    return raw_url


def generate_code(urls, length=6):
    alphabet = string.ascii_letters + string.digits
    while True:
        code = "".join(random.choice(alphabet) for _ in range(length))
        if code not in urls:
            return code


@app.route("/", methods=["GET", "POST"])
def index():
    urls = load_urls()
    short_url = None

    if request.method == "POST":
        original_url = normalize_url(request.form.get("url", ""))
        custom_code = request.form.get("custom_code", "").strip()

        if not original_url:
            flash("Enter a valid http or https URL.")
            return render_template("index.html", urls=urls, short_url=short_url)

        if custom_code:
            if not custom_code.isalnum():
                flash("Custom codes can only use letters and numbers.")
                return render_template("index.html", urls=urls, short_url=short_url)
            if custom_code in urls:
                flash("That custom code is already taken.")
                return render_template("index.html", urls=urls, short_url=short_url)
            code = custom_code
        else:
            code = generate_code(urls)

        urls[code] = original_url
        save_urls(urls)
        short_url = url_for("redirect_short_url", code=code, _external=True)
        flash("Short URL created.")

    return render_template("index.html", urls=urls, short_url=short_url)


@app.route("/<code>")
def redirect_short_url(code):
    urls = load_urls()
    destination = urls.get(code)
    if not destination:
        abort(404)
    return redirect(destination)


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    ensure_storage()
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1", use_reloader=False)
