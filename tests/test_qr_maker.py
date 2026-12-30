import pytest
from io import BytesIO
from PIL import Image
from qr_maker import generate_qr

def test_generates_valid_png():
    data = generate_qr("https://example.com")
    image = Image.open(BytesIO(data))
    assert image.format == "PNG"
    assert image.width > 0

def test_rejects_blank_content():
    with pytest.raises(ValueError):
        generate_qr("  ")
