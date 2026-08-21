# 🌸 Iris Flower Species Predictor

A machine learning classification project that predicts the species of an Iris flower based on its sepal and petal measurements.

The trained SVM model is integrated into a Streamlit web application where users can enter flower measurements and receive a predicted species along with probability estimates.

## 🚀 Live Demo

[Live App](https://first-data-science-project-npgvsby8sndtfuvavzd3n3.streamlit.app/)

A machine learning classification project that predicts the species of an Iris flower based on its sepal and petal measurements.
---

## 📌 Project Overview

The objective of this project is to build a complete machine learning classification workflow using the Iris dataset.

The project covers:

- Data understanding
- Data preprocessing
- Feature scaling
- Model training
- Model comparison
- Hyperparameter tuning
- Model evaluation
- Error analysis
- Feature influence analysis
- Model serialization
- Streamlit application developmen

---

## 📊 Dataset

The project uses the Iris dataset containing measurements of three Iris species:

- Setosa
- Versicolor
- Virginica

### Features

| Feature | Description |
|---|---|
| Sepal Length | Length of the sepal |
| Sepal Width | Width of the sepal |
| Petal Length | Length of the petal |
| Petal Width | Width of the petal |

### Target

The target variable is the Iris flower species.

---

## 🤖 Machine Learning

Several classification models were evaluated during the project.

The final model selected was a:

**Support Vector Machine (SVM)**

Hyperparameter tuning was performed using `GridSearchCV`.

### Best SVM Parameters

```text
C = 0.1
kernel = linear
gamma = scale

## ▶️ How to Run Locally

### Step 1: Clone the repository

```bash
git clone https://github.com/melveee/first-data-science-project.git
```

### Step 2: Go to the project folder

```bash
cd first-data-science-project
```

### Step 3: Create a Conda environment

```bash
conda create -n iris-ds python=3.12
```

### Step 4: Activate the environment

```bash
conda activate iris-ds
```

### Step 5: Install the required libraries

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.
