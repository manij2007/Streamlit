# 📝 To-Do List

An interactive task management application built with Python and Streamlit to help users organize daily tasks, track progress, and manage their schedules.

## 📌 About

To-Do List is a simple and intuitive task management application designed to help users stay organized and productive.

The application provides a CRUD-based interface for managing tasks, allowing users to create, view, update, and delete their tasks. It also uses an SQLite database to store task information and provides a visual overview of task statuses.

## ✨ Features

### ➕ Create Tasks
- Add new tasks.
- Assign a status to each task.
- Set a due date for tasks.

### 📖 View Tasks
- Display all saved tasks.
- View task details in a structured table.
- Explore task status statistics.

### ✏️ Update Tasks
- Select an existing task.
- Edit task descriptions.
- Change task statuses.
- Update due dates.

### 🗑️ Delete Tasks
- Select tasks for deletion.
- Remove tasks from the database.
- View the updated task list.

### 📊 Task Analytics
- Analyze task distribution by status.
- Visualize task statuses using an interactive pie chart.

### 🗄️ Database Management
- Store task information using SQLite.
- Manage task records through reusable database functions.
- Maintain task descriptions, statuses, and due dates.

## 🛠️ Technologies

- 🐍 Python
- 🎈 Streamlit
- 🐼 Pandas
- 📊 Plotly
- 🗄️ SQLite

## 📂 Project Structure

```text
To-Do-List/
│
├── app.py
├── modules.py
├── data_base.db
│
└── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/manij2007/To-Do-List.git
```

2. Navigate to the project directory:

```bash
cd To-Do-List
```

3. Install the required libraries:

```bash
pip install streamlit pandas plotly
```

## 🚀 Getting Started

Run the application using Streamlit:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

## 📌 Project Status

Completed – Task management with CRUD operations, SQLite database integration, and interactive task status visualization.

## 👨‍💻 Author

**Mani-Jafari**

[GitHub Profile](https://github.com/manij2007)
