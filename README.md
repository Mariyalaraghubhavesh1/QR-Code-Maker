# QR Code Maker

[![Tests](https://github.com/Mariyalaraghubhavesh1/QR-Code-Maker/actions/workflows/tests.yml/badge.svg)](https://github.com/Mariyalaraghubhavesh1/QR-Code-Maker/actions/workflows/tests.yml) · [Live app](https://qr-code-maker-hc0x.onrender.com) · [MIT License](LICENSE)

Create downloadable QR-code images from text, URLs, email addresses, and other short content.

## Features
- Generate QR codes from user-provided text or URLs
- Download PNG output
- Adjust error correction and image size
- Validate input and test core QR generation logic

## Live demo

**[Open QR Code Maker](https://qr-code-maker-hc0x.onrender.com)**

The public demo runs on Render's free instance and may take a short time to wake after inactivity.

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
python -m pytest -q
```

## Screenshots
See [screenshots/README.md](screenshots/README.md) for guidance on adding genuine captures from the running app.

## Stack
Python · Streamlit · qrcode · Pillow · pytest

## License
Distributed under the [MIT License](LICENSE).
