# 📊 Advertising Insights

An interactive data analysis and machine learning application for exploring advertising performance and predicting sales.

## 📌 About

Advertising Insights is a Streamlit application designed to analyze the relationship between advertising expenditure and sales.

The project explores advertising data across three marketing channels: TV, Radio, and Newspaper. It combines Exploratory Data Analysis (EDA) with a machine learning model to provide insights and sales predictions.

## ✨ Features

### 📊 Exploratory Data Analysis
- Display and explore the advertising dataset.
- Review data types and descriptive statistics.
- Analyze advertising and sales distributions using histograms.
- Explore relationships between advertising channels and sales using scatter plots.
- Visualize feature correlations using a heatmap.

### 🤖 Machine Learning
- Use Polynomial Features for modeling nonlinear relationships.
- Apply feature scaling.
- Load trained machine learning components.
- Predict sales based on advertising expenditure.

## 🛠️ Technologies

- 🐍 Python
- 🎈 Streamlit
- 🐼 Pandas
- 🔢 NumPy
- 📈 Matplotlib
- 🎨 Seaborn
- 🤖 Scikit-learn
- 📦 Joblib

## 📂 Project Structure

```text
Advertising-Insights/
│
├── app.py
├── EDA_app.py
├── ML_app.py
│
├── Advertising.csv
├── poly.pkl
├── scaler.pkl
├── model.pkl
│
└── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/manij2007/Advertising-Insights.git
```

2. Navigate to the project directory:

```bash
cd Advertising-Insights
```

3. Install the required libraries:

```bash
pip install streamlit pandas numpy matplotlib seaborn scikit-learn joblib
```

## 🚀 Getting Started

Run the application using Streamlit:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

## 📌 Project Status

Completed – Advertising data exploration and sales prediction using machine learning.

## 👨‍💻 Author

**Mani-Jafari**

[GitHub Profile](https://github.com/manij2007)
