# 📂 Metadata Extractor

A Streamlit web application for extracting file information, managing upload records, and analyzing uploaded files through an interactive dashboard.

## 📌 About

Metadata Extractor is a file analysis application built with Streamlit. It allows users to upload different types of files, explore their available information, and keep track of uploaded files using an SQLite database.

The application supports image, audio, and PDF files, providing a simple interface for exploring file information and managing upload history.

## ✨ Features

### 🖼️ Image Metadata
- Upload PNG, JPG, and JPEG images.
- Preview uploaded images.
- Extract available image information.
- Display basic image properties, including format and dimensions.

### 🎵 Audio Metadata
- Upload MP3, OGG, and WAV files.
- Play uploaded audio files.
- Display available audio file information.

### 📄 PDF Documents
- Upload PDF files.
- Extract and display text from the first page.

### 🗄️ Database Management
- Store uploaded file records in an SQLite database.
- Track filenames, file types, file sizes, and upload dates.
- View previously uploaded files.
- Analyze upload records through database-based statistics and visualizations.

## 📁 Supported File Types

| Category | Supported Formats |
|---|---|
| 🖼️ Images | PNG, JPG, JPEG |
| 🎵 Audio | MP3, OGG, WAV |
| 📄 Documents | PDF |

## 🛠️ Technologies

- 🐍 Python
- 🎈 Streamlit
- 🗄️ SQLite

## 🗃️ Database Structure

The application uses SQLite to store uploaded file records.

**Table: `Filestable`**

| Column | Description |
|---|---|
| `Filename` | Uploaded file name |
| `Filetype` | File format or type |
| `Filesize` | Uploaded file size |
| `Upload_data` | Upload date and time |

## 📂 Project Structure

```text
Metadata-Extractor/
│
├── app.py
├── Database.db
└── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/Metadata-Extractor.git
```

2. Navigate to the project directory:

```bash
cd Metadata-Extractor
```

3. Install Streamlit:

```bash
pip install streamlit
```

Install any additional Python packages required by the application.

## 🚀 Getting Started

Run the application using Streamlit:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

## 📌 Project Status

**Completed** – File information extraction, upload history management, and database-based analysis.

## 👨‍💻 Author

**Your Name**

[GitHub Profile](https://github.com/your-username)
