# 📈 Sales Prediction using Machine Learning

## 🚀 Project Overview

This project predicts product sales based on advertising expenditure across different marketing platforms using Machine Learning.

The objective is to help businesses estimate future sales by analyzing advertising budgets allocated to TV, Radio, and Newspaper campaigns.

A **Random Forest Regressor** was trained and optimized using **RandomizedSearchCV**, resulting in an improved prediction accuracy with an **R² Score of 0.92**.

---

# 🎯 Problem Statement

Businesses invest heavily in advertising but often struggle to estimate the expected sales generated from different advertising channels.

This project solves that problem by building a regression model capable of predicting sales from advertising expenditure.

---

# 📂 Project Structure

```
Sales_Prediction/

│── app.py
│── README.md
│── requirements.txt
│── .gitignore

│
├── data/
│      └── advertising.csv

├── models/
│      ├── sales_model.pkl
│      └── feature_importance.csv

└── notebooks/
       └── Sales_Prediction.ipynb
```

---

# 📊 Dataset

### Features

| Feature | Description |
|----------|-------------|
| TV | TV Advertisement Budget |
| Radio | Radio Advertisement Budget |
| Newspaper | Newspaper Advertisement Budget |

### Target

Sales

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Streamlit
- Pickle

---

# 📈 Machine Learning Workflow

- Data Collection
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Selection
- Train-Test Split
- Model Training
- Cross Validation
- Hyperparameter Tuning
- Model Evaluation
- Model Saving
- Streamlit Web Application

---

# 🤖 Models Evaluated

- Linear Regression
- Ridge Regression
- Lasso Regression
- Decision Tree Regressor
- Random Forest Regressor ✅
- Gradient Boosting Regressor

---

# ⚙ Hyperparameter Tuning

Random Forest Regressor was optimized using

- RandomizedSearchCV
- 5-Fold Cross Validation

The tuned model produced the best overall performance.

---

# 📉 Evaluation Metrics

The model was evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

### Final Model Performance

 R² Score : **0.92** 
 Algorithm : Random Forest Regressor 
 Validation : 5-Fold Cross Validation 

---

# 📊 Feature Importance

The trained Random Forest model indicates the contribution of each advertising platform toward sales prediction.

Typical importance ranking:

1. TV Advertisement
2. Radio Advertisement
3. Newspaper Advertisement

---

# 🌐 Streamlit Web Application

The project includes a professional Streamlit dashboard where users can:

- Enter TV advertisement budget
- Enter Radio advertisement budget
- Enter Newspaper advertisement budget
- Predict expected sales instantly
- View model information
- View feature importance
- Download prediction results

---



Go inside the project

```bash
cd Sales_Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---


# 📌 Future Improvements

- Deploy on Streamlit Community Cloud
- Add XGBoost Model
- Real-Time Sales Prediction API
- Interactive Business Dashboard
- Cloud Deployment
- Model Monitoring

---

# 💼 Business Applications

- Marketing Budget Optimization
- Advertising Strategy Planning
- Sales Forecasting
- Business Decision Support
- ROI Analysis

---

# 👩‍💻 Author

**Pratima**

B.Tech Computer Science Engineering (Artificial Intelligence & Machine Learning)

Machine Learning | Data Science | Artificial Intelligence

---

# ⭐ If you found this project useful

Please consider giving this repository a ⭐ on GitHub.