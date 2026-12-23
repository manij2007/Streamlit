import streamlit as st
import sys
from pathlib import Path
from utils.encoding_utils import encode_base64 , decode_base64 , encode_url , decode_url
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0 , str(ROOT_DIR))

def main():
    st.title("🔐 Encoding Tools")
    st.write("Encode and decode text using different encoding formats.")
    st.divider()
    st.subheader("Base64 Encoder & Decoder")
    base64_input = st.text_area(
        "Enter your text" ,
        height = 180 ,
        placeholder = "Enter text or Base64 string..." ,
        key = "base64_input")
    col1 , col2 = st.columns(2)
    with col1:
        if st.button("Encode to Base64" , use_container_width = True):
            try:
                if base64_input.strip():
                    encoded = encode_base64(base64_input)
                    st.success("Text encoded successfully!")
                    st.code(encoded, language="text")
                else:
                    st.warning("Please enter some text.")
            except (ValueError , UnicodeEncodeError) as error:
                st.error(f"Encoding Error: {error}")
    with col2:
        if st.button("Decode from Base64" , use_container_width = True):
            try:
                if base64_input.strip():
                    decoded = decode_base64(base64_input)
                    st.success("Base64 decoded successfully!")
                    st.code(decoded , language = "text")
                else:
                    st.warning("Please enter some Base64 text.")
            except (ValueError , UnicodeDecodeError) as error:
                st.error(f"Decoding Error: {error}")

    st.divider()
    st.subheader("🔗 URL Encoder & Decoder")
    url_input = st.text_area(
        "Enter your text" ,
        height = 150 ,
        placeholder = "Enter text or URL-encoded string..." ,
        key = "url_input")
    col1 , col2 = st.columns(2)
    with col1:
        if st.button("Encode URL" , use_container_width = True):
            try:
                if url_input.strip():
                    encoded = encode_url(url_input)
                    st.success("URL encoded successfully!")
                    st.code(encoded , language = "text")
                else:
                    st.warning("Please enter some text.")
            except (ValueError , UnicodeError) as error:
                st.error(f"Encoding Error: {error}")
    with col2:
        if st.button("Decode URL" , use_container_width = True):
            try:
                if url_input.strip():
                    decoded = decode_url(url_input)
                    st.success("URL decoded successfully!")
                    st.code(decoded , language = "text")
                else:
                    st.warning("Please enter some URL-encoded text.")
            except (ValueError , UnicodeError) as error:
                st.error(f"Decoding Error: {error}")
if __name__ == "__main__":
    main()
