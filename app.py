import streamlit as st
from qr_maker import generate_qr

st.set_page_config(page_title="QR Code Maker", page_icon="🔳")
st.title("🔳 QR Code Maker")
st.write("Turn text or a URL into a downloadable QR code.")
content = st.text_area("Text or URL", placeholder="https://example.com")
size = st.slider("QR image size", 4, 16, 8)
if st.button("Generate QR code", type="primary"):
    try:
        png = generate_qr(content, box_size=size)
        st.image(png, caption="Your QR code", width=280)
        st.download_button("Download PNG", png, "qr-code.png", "image/png")
    except ValueError as exc:
        st.error(str(exc))
