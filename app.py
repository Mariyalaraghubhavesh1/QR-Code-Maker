import streamlit as st
from qr_maker import generate
st.title("🔳 QR Code Maker"); v=st.text_area("Text or URL")
if st.button("Generate"):
 try:
  b=generate(v); st.image(b); st.download_button("Download PNG",b,"qr.png")
 except Exception as e: st.error(str(e))