# QR Code Maker

Create downloadable QR-code images from text, URLs, email addresses or other short content.

## Features
- Generate QR codes from user-provided text
- Download crisp PNG output
- Adjust error correction and image size through the Python module
- Input validation and automated tests

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Tests
```bash
pytest -q
```

## Screenshots
Add genuine screenshots from your running app to `screenshots/`.

## Deployment
A Render Blueprint is included; review it and authorize deployment in your Render account before publishing.

## Stack
Python · Streamlit · qrcode · Pillow · pytest

## License
MIT
