import streamlit as st

st.title("📄 Markdown Previewer")
st.caption("Write, edit and preview your Markdown documents.")
st.divider()
editor_col , preview_col = st.columns(2 , gap = "large")
with editor_col:
    st.subheader("✏️ Markdown Editor")
    markdown_text = st.text_area(
        "Write your Markdown:" ,
        height = 450 ,
        placeholder = """# Welcome to CodeKit

## Introduction

Write your Markdown content here.

- Feature One
- Feature Two

**Bold Text**

*Italic Text*

`Inline Code`
"""
    )

with preview_col:
    st.subheader("👁️ Live Preview")
    with st.container(border=True, height=450):
        if markdown_text.strip():
            st.markdown(markdown_text , unsafe_allow_html = False)
        else:
            st.info("Your Markdown preview will appear here.")
st.divider()
st.caption("CodeKit | Markdown Previewer")