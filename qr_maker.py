from io import BytesIO
import qrcode
from qrcode.constants import ERROR_CORRECT_M

def generate_qr(data: str, box_size: int = 10, border: int = 4) -> bytes:
    if not isinstance(data, str) or not data.strip():
        raise ValueError("Enter text or a URL to generate a QR code.")
    if not 1 <= box_size <= 30:
        raise ValueError("box_size must be between 1 and 30.")
    if not 1 <= border <= 10:
        raise ValueError("border must be between 1 and 10.")
    qr = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_M, box_size=box_size, border=border)
    qr.add_data(data.strip())
    qr.make(fit=True)
    image = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    output = BytesIO()
    image.save(output, format="PNG")
    return output.getvalue()
