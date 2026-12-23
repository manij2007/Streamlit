# 🛠️ CodeKit | Developer Toolkit

**Essential Tools for Developers — Everything You Need, All in One Place.**

## 📌 About

CodeKit is an all-in-one developer toolkit built with **Python** and **Streamlit**, designed to simplify everyday programming tasks.

It brings together a collection of useful developer utilities in a clean, organized, and user-friendly interface.

Whether you need to format JSON, encode text, generate hashes, test regular expressions, or work with Markdown, CodeKit provides these tools in one convenient platform.

## ✨ Features

CodeKit currently includes 10 developer tools across 6 categories.

### 📋 JSON Tools
- **JSON Formatter** – Format and beautify JSON data.
- **JSON Validator** – Validate JSON structure and syntax.

### 🔄 Encoding Tools
- **Base64 Encoder** – Encode text into Base64 format.
- **URL Encoder** – Encode and decode URL components.

### 🔐 Security Tools
- **Password Generator** – Generate secure random passwords.
- **Hash Generator** – Generate cryptographic hashes.

### 🛠️ Developer Utilities
- **Regex Tester** – Test and validate regular expressions.
- **UUID Generator** – Generate unique identifiers.

### 📝 Text Tools
- **Word Counter** – Analyze words and characters in text.

### 📄 Markdown Tools
- **Markdown Previewer** – Write and preview Markdown content.

## 🎨 Interface

CodeKit features a clean and organized interface with:

- Sidebar-based navigation.
- Dedicated pages for each tool category.
- Search functionality for quickly finding tools.
- Category-based filtering.
- Responsive three-column tool layout.
- Custom styling using CSS.

## 🛠️ Technologies

- **Python** – Core programming language.
- **Streamlit** – Web application framework.
- **CSS** – Custom interface styling.
- **Pathlib** – File and path management.
## 📂 Project Structure

```text
CodeKit/
│
├── app.py
│
├── pages/
│   ├── JSON_Tools.py
│   ├── Encoding_Tools.py
│   ├── Security_Tools.py
│   ├── Developer_Tools.py
│   ├── Text_Tools.py
│   └── Markdown_Tools.py
│
├── utils/
│   ├── __init__.py
│   ├── encoding_utils.py
│   ├── json_utils.py
│   ├── regex_utils.py
│   ├── security_utils.py
│   ├── text_utils.py
│   └── uuid_utils.py
│
├── assets/
│   └── style.css
│
└── README.md
```

### 📁 Directory Overview

- **`app.py`** – Main application entry point, navigation, homepage, and tool categories.
- **`pages/`** – Contains the individual Streamlit pages for each group of developer tools.
- **`utils/`** – Contains reusable Python utility modules responsible for the core logic and processing functions used by the pages.
- **`assets/`** – Stores custom CSS styles used to customize the application interface.
- **`README.md`** – Project documentation and setup instructions.⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/manij2007/CodeKit.git
```

**2. Navigate to the project directory**

```bash
cd CodeKit
```

**3. Install dependencies**

```bash
pip install streamlit
```

**4. Run the application**

```bash
streamlit run app.py
```

## 🚀 Getting Started

After launching CodeKit:

1. Open the application in your browser.
2. Explore the available developer tools.
3. Use the sidebar to navigate between categories.
4. Search for a specific tool or browse the complete collection.
5. Select a tool and start working.

## 📌 Project Status

**Version:** 1.0.0

CodeKit is currently under development, with its core developer utilities and navigation structure implemented.

## 👨‍💻 Author

**Mani**

Building useful tools, exploring Python, and developing practical applications.

---

⭐ If you find CodeKit useful, feel free to explore the project!
