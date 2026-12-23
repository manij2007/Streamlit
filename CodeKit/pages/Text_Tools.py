import streamlit as st
from utils.text_utils import analyze_text

st.title("📝 Word Counter")
st.caption("Analyze words, characters, sentences and lines.")
st.divider()
st.subheader("Enter Your Text")
text = st.text_area(
    "Your Text" ,
    height = 250 ,
    placeholder = "Start typing or paste your text here..." ,
    label_visibility = "collapsed")
if text:
    result = analyze_text(text)
    st.divider()
    st.subheader("Text Statistics")
    col1 , col2 , col3 = st.columns(3)
    with col1:
        st.metric("Words" , result["words"])
    with col2:
        st.metric("Characters" , result["characters"])
    with col3:
        st.metric("Characters (No Spaces)" , result["characters_without_spaces"])
    col4 , col5 = st.columns(2)
    with col4:
        st.metric("Lines" , result["lines"])
    with col5:
        st.metric("Sentences" , result["sentences"])

    st.divider()
    st.subheader("Advanced Statistics")
    col6 , col7 , col8 = st.columns(3)
    with col6:
        st.metric("Average Word Length" , result["average_word_length"])
    with col7:
        st.metric("Longest Word" , result["longest_word"] or "-")
    with col8:
        st.metric("Shortest Word" , result["shortest_word"] or "-")
else:
    st.info("Enter some text to see its statistics.")