# 📊 Advertising Insights

**Marketing Analytics Dashboard & Sales Prediction**

## 📌 About

Advertising Insights is an interactive marketing analytics application built with **Python** and **Streamlit**.

The project focuses on analyzing advertising investments across three major channels: **TV, Radio, and Newspaper**, and exploring their relationship with sales performance.

It combines Exploratory Data Analysis (EDA) and Machine Learning to help users understand advertising data, discover patterns, visualize relationships, and predict sales using Polynomial Regression.

## ✨ Features

### 📊 Exploratory Data Analysis (EDA)

Explore the Advertising dataset through interactive statistical analysis and visualizations.

- **DataFrame Overview** – Display the complete dataset.
- **Data Types** – Examine the data types of each feature.
- **Descriptive Statistics** – Explore statistical summaries using `describe()`.
- **Histogram** – Visualize the distribution of advertising investments and sales.
- **Scatter Plot** – Analyze relationships between advertising channels and sales.
- **Correlation Heatmap** – Discover correlations between numerical features.

### 🤖 Machine Learning

Predict sales using a Polynomial Regression model.

- Input advertising budgets for TV, Radio, and Newspaper.
- Transform input features using Polynomial Features.
- Apply feature scaling using a trained Scaler.
- Generate sales predictions using a trained Machine Learning model.
- Display predicted sales interactively.

## 🛠️ Technologies

- **Python** – Core programming language.
- **Streamlit** – Interactive web application framework.
- **Pandas** – Data manipulation and analysis.
- **NumPy** – Numerical computing.
- **Matplotlib** – Data visualization.
- **Seaborn** – Statistical data visualization.
- **Scikit-learn** – Machine Learning and Polynomial Regression.
- **Joblib** – Loading trained Machine Learning models.

## 📂 Project Structure

```text
Advertising-Insights/
│
├── app.py
├── EDA_app.py
├── ML_app.py
│
├── Advertising.csv
│
├── poly.pkl
├── scaler.pkl
├── model.pkl
│
└── README.md
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/manij2007/Advertising-Insights.git
```

**2. Navigate to the project directory**

```bash
cd Advertising-Insights
```

**3. Install dependencies**

```bash
pip install streamlit pandas numpy matplotlib seaborn scikit-learn joblib
```

**4. Run the application**

```bash
streamlit run app.py
```

## 🚀 Getting Started

After launching the application:

1. Open the dashboard in your browser.
2. Navigate through the sidebar menu.
3. Select **Exploratory Data Analysis** to explore the dataset.
4. Use the available visualizations to analyze advertising performance.
5. Select **Machine Learning** to access the sales prediction interface.
6. Enter advertising budgets and click **Predict Sales**.

## 📈 Project Objectives

- Understand the relationship between advertising expenditure and sales.
- Explore data distributions and statistical characteristics.
- Identify correlations between advertising channels.
- Apply Polynomial Regression to sales prediction.
- Build an interactive application for marketing data analysis.

## 📌 Project Status

**Version:** 1.0.0

The project includes an interactive EDA dashboard and a Machine Learning sales prediction module.

## 👨‍💻 Author

**Mani**

Exploring Data Science, Machine Learning, and Python application development.

---

⭐ Feel free to explore the project and its features!
