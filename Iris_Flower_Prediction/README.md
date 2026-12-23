# 🌸 Iris Flower Prediction

A Streamlit web application for exploring the Iris flower dataset and predicting flower species using a trained Support Vector Classifier (SVC) model.

## About

Iris Flower Prediction is a machine learning project built with Streamlit. It provides an interactive environment for performing Exploratory Data Analysis (EDA) and predicting Iris flower species based on four numerical measurements.

The application classifies flowers into three species:

- Setosa
- Versicolor
- Virginica

## Features

### Exploratory Data Analysis
- Display the Iris dataset.
- View data types and descriptive statistics.
- Explore feature distributions using histograms.
- Visualize relationships between flower measurements using scatter plots.
- Analyze species distribution with pie and count plots.
- Compare measurements across species using box plots.
- Explore feature correlations using a heatmap.

### Machine Learning
- Load a pre-trained Support Vector Classifier (SVC) model.
- Enter four flower measurements interactively.
- Predict the flower species.
- Display the predicted class directly in the application.

## Technologies

- Python
- Streamlit
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- Joblib

## Project Structure

```text
Iris-Flower-Prediction/
│
├── app.py
├── EDA_app.py
├── ML_app.py
├── Iris.csv
├── svc_model.pkl
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/manij2007/Iris-Flower-Prediction.git
```

2. Navigate to the project directory:

```bash
cd Iris-Flower-Prediction
```

3. Install the required dependencies:

```bash
pip install streamlit numpy pandas matplotlib seaborn plotly scikit-learn joblib
```

## Getting Started

Run the application using Streamlit:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

## Project Status

Completed – Interactive data exploration and Iris flower species prediction.

## Author

**Your Name**

[GitHub Profile](https://github.com/your-username)
