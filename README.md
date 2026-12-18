# 📱 Mobile Price Prediction Using Machine Learning

A Python-based command-line application that analyzes mobile phone prices and predicts estimated prices using Machine Learning. The project uses Python, Pandas, and Scikit-learn to analyze smartphone data in Pakistani Rupees (PKR).

## 🚀 Features

- 📋 Display all mobile phones.
- 📊 Calculate average prices by brand.
- 💰 Find mobile phones within a specified budget.
- 🔍 Search mobile phones by brand.
- 📈 Display price statistics.
- 🤖 Predict mobile prices using Machine Learning.
- 💾 Save and load the trained Machine Learning model.

## 🛠️ Technologies Used

- Python 3.10
- Pandas
- Scikit-learn
- Joblib
- CSV Dataset
- Random Forest Regression

## 📂 Project Structure

```text
mobile-price-analyzer/
│
├── main.py
├── ml_model.py
├── mobile_prices.csv
├── mobile_price_model.pkl
├── requirements.txt
├── data_sources.md
├── README.md
└── .gitignore
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/sayyedasif48/mobile-price-analyzer.git
```

**2. Open the project directory**

```bash
cd mobile-price-analyzer
```

**3. Create a virtual environment (Optional)**

```bash
py -m venv venv
```

**4. Activate the virtual environment**

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**5. Install dependencies**

```bash
py -m pip install -r requirements.txt
```

**6. Run the application**

```bash
py main.py
```

## 📊 Dataset

The project uses `mobile_prices.csv`, which contains sample smartphone information, including:

- Brand
- Model
- Price (PKR)
- RAM (GB)
- Storage (GB)
- Source
- Collection Date

The dataset contains 21 sample records. Some source and collection-date fields are missing. Prices may change and are not live market quotations.

## 🤖 Machine Learning Model

The project uses **Random Forest Regression** to estimate mobile phone prices.

**Input Features:**
- Brand
- RAM
- Storage

**Target Variable:**
- Price (PKR)

The brand feature is processed using OneHotEncoder.

The dataset is divided into training and testing sets using a 75:25 split.

### Model Evaluation

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | PKR 18,238.50 |
| Root Mean Squared Error (RMSE) | PKR 20,565.96 |
| R² Score | 0.47 |

These results are preliminary because the dataset is small. Predictions are experimental estimates, not guaranteed market prices.

## 🎯 Project Objective

The objective of this project is to practice Python programming, data analysis, dataset handling, and Machine Learning by developing a mobile phone price prediction system.

## 👨‍💻 Developer

**Sayyed Asif Ali**

GitHub: [@sayyedasif48](https://github.com/sayyedasif48)

---

⭐ If you find this project useful, consider giving it a star!