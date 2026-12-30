# QR Code Maker

Customizable QR code generator for text and URLs with PNG export.

## Install
```bash
python -m venv .venv
pip install -r requirements.txt
streamlit run app.py
```

## Tests
Run `pytest -q`. Add genuine app screenshots to `screenshots/` after running locally. This repository includes GitHub Actions CI and a Render Blueprint. For Render use build command `pip install -r requirements.txt` and start command `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT`. Use sample data and review outputs before relying on them.

## License
MIT
