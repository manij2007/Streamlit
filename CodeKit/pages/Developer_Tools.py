import streamlit as st
import re
from utils.uuid_utils import generate_uuid
from utils.regex_utils import test_regex
from utils.text_utils import analyze_text

st.set_page_config(
    page_title = "Regex Tester | CodeKit" ,
    page_icon = "🔍" ,
    layout = "wide")
st.title("🔍 Regex Tester")
st.caption("Test and debug your regular expressions.")

st.divider()
st.subheader("Regular Expression")
pattern = st.text_input("Enter your Regex Pattern" , placeholder=r"Example: \d+")
st.subheader("Test Text")
text = st.text_area("Enter the text you want to test" , 
                    height = 200 ,
                    placeholder = "Example: I have 25 apples and 40 oranges.")
ignore_case = st.checkbox("Ignore Case" , value = False)
st.divider()
if st.button("🚀 Test Regex" , use_container_width = True):
    if not pattern:
        st.warning("Please enter a Regex pattern.")
    elif not text:
        st.warning("Please enter some text to test.")
    else:
        try:
            results = test_regex(pattern , text , ignore_case)
            st.subheader("Test Results")
            if results:
                st.success(f"{len(results)} match(es) found!")
                for index , result in enumerate(results , start = 1):
                    with st.expander(f"Match {index}: {result['match']}"):
                        st.write(f"**Match:** {result['match']}")
                        st.write(f"**Start Position:** {result['start']}")
                        st.write(f"**End Position:** {result['end']}")
                        st.write(f"**Groups:** {result['groups']}")
            else:
                st.info("No matches found.")
        except re.error as error:
            st.error(f"Invalid Regex Pattern: {error}")

st.divider()
st.title("🆔 UUID Generator")
st.caption("Generate unique identifiers using UUID version 4.")
st.divider()
st.subheader("UUID Settings")
quantity = st.number_input(
    "Number of UUIDs" ,
    min_value = 1 ,
    max_value = 100 ,
    value = 5 ,
    step = 1)
if "generated_uuids" not in st.session_state:
    st.session_state.generated_uuids = []
if st.button("🚀 Generate UUIDs" , use_container_width = True):
    st.session_state.generated_uuids = [generate_uuid() for _ in range(quantity)]
if st.session_state.generated_uuids:
    st.divider()
    st.subheader("Generated UUIDs")
    for index, generated_id in enumerate(st.session_state.generated_uuids , start = 1):
        st.code(generated_id , language = None)
    uuid_text = "\n".join(st.session_state.generated_uuids)
    st.text_area(
        "All UUIDs" ,
        value = uuid_text ,
        height = 150)
    st.download_button(
        label = "📥 Download UUIDs" ,
        data = uuid_text ,
        file_name = "generated_uuids.txt" ,
        mime = "text/plain" ,
        use_container_width = True)
