from io import BytesIO
import qrcode
def generate(value):
 if not value.strip(): raise ValueError("Enter content")
 q=qrcode.QRCode(box_size=10,border=4); q.add_data(value); q.make(fit=True)
 b=BytesIO(); q.make_image(fill_color="black",back_color="white").save(b,format="PNG"); return b.getvalue()
