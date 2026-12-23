import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title = "CodeKit | Developer Toolkit" ,
    page_icon = "🛠️" ,
    layout = "wide" ,
    initial_sidebar_state = "expanded")

css_path = Path(__file__).resolve().parent / "assets" / "style.css"
if css_path.exists():
    with open(css_path , encoding = "utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>" ,
            unsafe_allow_html=True)
        
tools = [
    {
        "name" : "JSON Formatter" ,
        "icon" : "📋" ,
        "description" : "Format and beautify your JSON data." ,
        "category" : "JSON"} ,
    {
        "name" : "JSON Validator" ,
        "icon" : "✅" ,
        "description" : "Validate JSON structure and syntax." ,
        "category" : "JSON"} ,
    {
        "name" : "Base64 Encoder" ,
        "icon" : "🔐" ,
        "description" : "Encode text into Base64 format." ,
        "category" : "Encoding"} ,
    {
        "name" : "URL Encoder" ,
        "icon" : "🔗" ,
        "description" : "Encode and decode URL components." ,
        "category" : "Encoding"} ,
    {
        "name" : "Password Generator" ,
        "icon" : "🔑" ,
        "description" : "Generate secure random passwords." ,
        "category" : "Security"} ,
    {
        "name" : "Hash Generator" ,
        "icon" : "🛡️" ,
        "description" : "Generate cryptographic hashes." ,
        "category" : "Security"} ,
    {
        "name" : "Regex Tester" ,
        "icon" : "🔍" ,
        "description" : "Test and validate regular expressions." ,
        "category" : "Developer"} ,
    {
        "name" : "UUID Generator" ,
        "icon" : "🆔" ,
        "description" : "Generate unique identifiers." ,
        "category" : "Developer"} ,
    {
        "name" : "Word Counter" ,
        "icon" : "📝" ,
        "description" : "Analyze words and characters in text." ,
        "category" : "Text"} ,
        {
        "name" : "Markdown Previewer" , 
        "icon" : "📄" ,
        "description" : "Write and preview Markdown content." ,
        "category": "Markdown"}]

def home_page():
    st.markdown("""
        <div style="margin-bottom:25px;">
            <p class="section-label">DEVELOPER TOOLKIT</p>
            <h1 style="font-size:38px; margin-bottom:5px;">
                Welcome to CodeKit 👋
            </h1>
            <p style="font-size:16px;">
                Everything you need, all in one place.
            </p>
        </div>
    """ , unsafe_allow_html = True)

    search = st.text_input(
        "Search" ,
        placeholder = "🔍 Search for a developer tool..." ,
        label_visibility = "collapsed")

    st.markdown("<br>" , unsafe_allow_html = True)

    category_mapping = {
        "All" : "All" ,
        "📋 JSON Tools" : "JSON" ,
        "🔄 Encoders & Decoders" : "Encoding" ,
        "🔐 Security Tools" : "Security" ,
        "🛠️ Developer Utilities" : "Developer" ,
        "📝 Text Tools" : "Text" ,
        "📄 Markdown Tools" : "Markdown"}
    selected_category = category_mapping[category]

    filtered_tools = tools.copy()
    if selected_category != "All" :
        filtered_tools = [
            tool for tool in filtered_tools
            if tool["category"] == selected_category]
    if search:
        filtered_tools = [
            tool for tool in filtered_tools
            if search.lower() in tool["name"].lower()
            or search.lower() in tool["description"].lower()]
    st.markdown(
        '<p class="section-label">AVAILABLE TOOLS</p>' ,
        unsafe_allow_html = True)
    st.subheader("Explore Developer Tools")
    if filtered_tools:
        columns = st.columns(3)
        for index , tool in enumerate(filtered_tools):
            with columns[index % 3]:
                st.markdown(f"""
                    <div class="tool-card">
                        <div class="tool-icon">
                            {tool["icon"]}
                        </div>
                        <div class="tool-title">
                            {tool["name"]}
                        </div>
                        <div class="tool-description">
                            {tool["description"]}
                        </div>
                    </div>
                """, unsafe_allow_html = True)
                st.markdown("<br>", unsafe_allow_html = True)
    else:
        st.info("No tools found. Try another search.")
def all_tools_page():
    st.title("🧰 All Developer Tools")
    st.write("Explore the complete CodeKit toolkit.")
    for tool in tools:
        st.markdown(
            f"**{tool['icon']} {tool['name']}** — "
            f"{tool['description']}")
def about_page():
    st.title("About CodeKit")
    st.write("""
        CodeKit is an all-in-one developer toolkit
        designed to simplify everyday programming tasks.

        Our goal is to provide useful developer utilities
        in one clean and accessible platform.
    """)
    st.info("CodeKit is currently under development.")

home = st.Page(
    home_page ,
    title = "Home" ,
    icon = "🏠" ,
    default = True)

all_tools = st.Page(
    all_tools_page ,
    title = "All Tools" ,
    icon = "🧰")

json_tools = st.Page(
    "pages/JSON_Tools.py" ,
    title = "JSON Tools" ,
    icon = "📋")

encoding_tools = st.Page(
    "pages/Encoding_Tools.py" ,
    title = "Encoding Tools" ,
    icon = "🔄")

security_tools = st.Page(
    "pages/Security_Tools.py" ,
    title = "Security Tools" ,
    icon = "🔐")

developer_tools = st.Page(
    "pages/Developer_Tools.py" ,
    title = "Developer Tools" ,
    icon = "🛠️")

text_tools = st.Page(
    "pages/Text_Tools.py" ,
    title = "Text Tools" ,
    icon = "📝")

markdown_tools = st.Page(
    "pages/Markdown_Tools.py" ,
    title = "Markdown Tools" ,
    icon = "📄")

about = st.Page(
    about_page ,
    title = "About CodeKit" ,
    icon = "ℹ️")

pages = {
    "MAIN MENU" : [home, all_tools] ,
    "TOOL CATEGORIES": [
        json_tools ,
        encoding_tools ,
        security_tools ,
        developer_tools ,
        text_tools ,
        markdown_tools] ,
    "INFORMATION": [about]}
navigation = st.navigation(pages , position = "hidden")
with st.sidebar:
    st.markdown("""
        <h1 style="color:#8B5CF6; margin-bottom:0;">
            🛠️ CodeKit
        </h1>
        <p style="color:#94A3B8; font-size:13px;">
            Essential Tools for Developers
        </p>
    """ , unsafe_allow_html = True)
    st.divider()
    st.caption("MAIN MENU")

    st.page_link(home , label = "🏠 Home")
    st.page_link(all_tools , label = "🧰 All Tools")

    st.divider()
    st.caption("TOOL CATEGORIES")
    st.page_link(json_tools , label = "📋 JSON Tools")
    st.page_link(encoding_tools , label = "🔄 Encoding Tools")
    st.page_link(security_tools , label = "🔐 Security Tools")
    st.page_link(developer_tools ,label = "🛠️ Developer Tools")
    st.page_link(text_tools , label = "📝 Text Tools")
    st.page_link(markdown_tools , label = "📄 Markdown Tools")
    category = st.radio(
        "Other Categories" ,
        [
            "All" ,
            "📋 JSON Tools" ,
            "🔄 Encoders & Decoders" ,
            "🔐 Security Tools" ,
            "🛠️ Developer Utilities" ,
            "📝 Text Tools" ,
            "📄 Markdown Tools"
        ] , label_visibility = "collapsed")

    st.divider()
    st.page_link(about , label = "ℹ️ About CodeKit")
    st.divider()
    st.caption("CODEKIT")
    st.caption("Version 1.0.0")
    
navigation.run()