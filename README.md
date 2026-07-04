# Local Flask URL Shortener

A small URL shortener built with Flask. It stores shortened links on your PC in a local JSON file, so it does not need a database.

## Project Structure

```text
url-shortener/
  app.py
  requirements.txt
  README.md
  static/
    styles.css
  templates/
    404.html
    index.html
  storage/
    urls.json
```

The `storage` folder and `urls.json` file are created automatically the first time the app runs.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Open this URL in your browser:

```text
http://127.0.0.1:5000
```

## How It Works

- Enter a long URL.
- Optionally enter a custom short code.
- The app saves the short code and original URL in `storage/urls.json`.
- Visiting `http://127.0.0.1:5000/yourcode` redirects to the saved URL.

## Notes

- This app is intended for local use on your PC.
- The storage file is plain JSON, so you can back it up or edit it manually if needed.
- Custom codes can only contain letters and numbers.
