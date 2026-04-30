# 💳 Credit Card Fraud Detection System

## 📌 Overview

This project is a Machine Learning-based system that detects fraudulent credit card transactions.
It analyzes transaction data and classifies each transaction as **Fraudulent (1)** or **Legitimate (0)**.

The system is designed to simulate how banks and fintech companies identify suspicious transactions in real time.

---

## 🚨 Problem Statement

Credit card fraud is a major issue in the financial industry, causing billions of dollars in losses every year.

Challenges:

* Fraud transactions are **very rare (highly imbalanced data)**
* Requires **high recall** to catch fraud cases
* Real-time detection is critical

---

## 💡 Solution

This project uses Machine Learning techniques to:

* Process transaction data
* Handle imbalanced datasets using **SMOTE**
* Train a classification model (**Random Forest**)
* Predict fraudulent transactions
* Generate alerts for suspicious activity

---

## 🛠️ Tech Stack

* **Programming Language:** Python
* **Libraries:**

  * Pandas
  * NumPy
  * Scikit-learn
  * Matplotlib
  * Seaborn
  * Imbalanced-learn (SMOTE)
  * Joblib

---

## 📂 Project Structure

```
Credit-Card-Fraud-Detection/
│
├── data/                # Dataset (creditcard.csv)
├── src/                 # Source code
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── model.py
│   ├── evaluate.py
│   └── utils.py
│
├── models/              # Saved ML model
├── outputs/             # Results (graphs, confusion matrix)
├── notebooks/           # Jupyter notebooks (EDA)
├── images/              # Screenshots for README
│
├── main.py              # Main execution file
├── requirements.txt     # Dependencies
└── README.md            # Project documentation
```

---

## 📊 Dataset

* Source: ULB Credit Card Fraud Dataset
* Total transactions: 284,807
* Fraud cases: 492

Features:

* `Time`, `Amount`
* `V1–V28` (anonymized features)
* `Class` (Target: 0 = Normal, 1 = Fraud)

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```
git clone https://github.com/your-username/Credit-Card-Fraud-Detection-System.git
cd Credit-Card-Fraud-Detection-System
```

### 2. Create Virtual Environment

#### Windows:

```
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux:

```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Add Dataset

Place `creditcard.csv` inside:

```
data/creditcard.csv
```

---

## ▶️ How to Run

```
python main.py
```

---

## 📈 Output

* Dataset preview in console
* Model training logs
* Classification report (Precision, Recall, F1-score)
* Confusion Matrix visualization
* Fraud prediction output

---

## 📊 Evaluation Metrics

Since data is imbalanced, we focus on:

* **Precision** → How many predicted frauds are correct
* **Recall** → How many actual frauds are detected
* **F1-score** → Balance between precision & recall

---

## 🔍 Sample Output

```
⚠ FRAUD DETECTED
✅ NORMAL TRANSACTION
```

---

## 🧠 Key Concepts Used

* Data Preprocessing
* Feature Scaling
* Imbalanced Data Handling (SMOTE)
* Classification Models
* Model Evaluation Metrics

---

## 📸 Screenshots (Add these)

* Dataset preview
* Fraud vs Non-fraud graph
* Confusion Matrix
* Model output
* GitHub repository

---

## 🚀 Future Improvements

* Real-time fraud detection API (Flask)
* Streamlit dashboard UI
* Deep Learning models
* Transaction risk scoring system

---

## 🎯 Use Cases

* Banking fraud detection systems
* Payment gateway security
* Financial risk monitoring
* Fintech applications

---

## 👨‍💻 Author

**Abbu Bakar**
B.Tech CSE Student

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share it!
