import streamlit as st
import sys
from pathlib import Path
from utils.security_utils import generate_password , generate_hash

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0 , str(ROOT_DIR))

def main():
    st.title("🔐 Security Tools")
    st.write("Useful security utilities for everyday development.")
    st.divider()
    st.subheader("🔑 Password Generator")
    password_length = st.slider(
        "Password Length" ,
        min_value = 4 ,
        max_value = 64 ,
        value = 16)
    st.write("Character Options")
    col1 , col2 = st.columns(2)
    with col1:
        use_uppercase = st.checkbox("Uppercase Letters (A-Z)" , value = True)
        use_lowercase = st.checkbox("Lowercase Letters (a-z)" , value = True)
    with col2:
        use_digits = st.checkbox("Numbers (0-9)" , value = True)
        use_symbols = st.checkbox("Special Characters (!@#$...)" , value = True)
    st.divider()
    if st.button("Generate Password" , use_container_width = True):
        try:
            password = generate_password(
                length = password_length ,
                use_uppercase = use_uppercase ,
                use_lowercase = use_lowercase ,
                use_digits = use_digits ,
                use_symbols = use_symbols)
            st.success("Password generated successfully!")
            st.code(password , language = "text")
            st.caption(f"Password Length: {len(password)} characters")
        except ValueError as error:
            st.error(str(error))
    
    st.divider()
    st.subheader("🛡️ Hash Generator")
    hash_input = st.text_area(
        "Enter text to hash" ,
        height = 150 ,
        placeholder = "Enter your text here..." ,
        key = "hash_input")
    hash_algorithm = st.selectbox(
        "Select Hash Algorithm" ,
        [
            "sha256" ,
            "sha512" ,
            "sha3_256" ,
            "blake2b"] ,
        format_func = lambda algorithm: algorithm.upper())
    if st.button(
        "Generate Hash" ,
        use_container_width = True):
        try:
            if hash_input:
                hashed_text = generate_hash(hash_input , hash_algorithm)
                st.success("Hash generated successfully!")
                st.code(hashed_text , language = "text")
                st.caption(f"Algorithm: {hash_algorithm.upper()}")
            else:
                st.warning("Please enter some text.")
        except ValueError as error:
            st.error(f"Hash Error: {error}")

            
if __name__ == "__main__":
    main()