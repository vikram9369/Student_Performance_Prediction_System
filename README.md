# Student Performance Prediction System

**AIML Summer Internship 2026 — IIHMF, MNNIT Allahabad, Prayagraj**
**Capstone Project 1: Student Performance Prediction System**

A machine learning system that predicts a student's final academic grade (**G3**) using attendance,
study time, past grades, and other academic/behavioural indicators, deployed as an interactive
Streamlit web application.

---

## 🌐 Live Demo
https://student-performance-app-vikram.streamlit.app

---

## 1. Problem Statement

Educational institutes need an early, data-driven way to identify students who may need academic
support before final results are declared. This project builds a regression model that predicts a
student's final grade using features such as study time, number of past failures, number of
absences, and first/second period grades (G1, G2).

## 2. Dataset

- **Name:** Student Performance Dataset (UCI Machine Learning Repository — Cortez & Silva, 2008)
- **File:** `student_data.xlsx`
- **Records:** 395 students
- **Features:** 32 attributes (demographic, social, and school-related) + target variable `G3`
  (final grade, scale 0–20)
- **Key attributes used by the deployed model:** `studytime`, `failures`, `absences`, `G1`, `G2`

> Place `student_data.xlsx` inside the `Dataset/` folder before running the notebook.

## 3. Project Folder Structure

```
StudentPerformancePrediction/
│
├── Dataset/               # student_data.xlsx
├── Notebook/               # Student_Performance_Prediction.ipynb (full ML pipeline)
├── Model/                  # final_student_grade_model.pkl (trained Random Forest model)
├── Streamlit_App/          # app.py (deployment web app)
├── Documentation/          # Project_Report.docx
└── README.md
```

## 4. Machine Learning Pipeline (Notebook)

The notebook (`Notebook/Student_Performance_Prediction.ipynb`) follows the complete ML lifecycle:

1. **Data Collection** — Load `student_data.xlsx`
2. **Data Preprocessing** — Missing value check, duplicate check, one-hot encoding of categorical
   features
3. **Exploratory Data Analysis** — Distribution of grades, boxplot (outliers), correlation heatmap
4. **Feature Engineering** — Derived feature `total_study` (studytime × failures)
5. **Model Building** — Trains three regression models:
   - Linear Regression
   - Random Forest Regressor
   - XGBoost Regressor
6. **Model Evaluation** — Compared using MAE, MSE, RMSE, and R² Score
7. **Model Deployment** — Best model (Random Forest) saved as `final_student_grade_model.pkl`

### Model Comparison Results

| Model              | MAE      | MSE      | R² Score |
|---------------------|----------|----------|----------|
| Linear Regression   | 1.6467   | 5.6566   | 0.7241   |
| **Random Forest**   | **1.1646** | **3.7977** | **0.8148** |
| XGBoost             | 1.2120   | 4.2246   | 0.7940   |

**Random Forest** was selected as the final deployed model based on the lowest error and highest
R² score.

## 5. How to Run

### A. Run the Notebook (Model Training)

```bash
cd Notebook
pip install pandas numpy matplotlib seaborn scikit-learn xgboost joblib openpyxl
jupyter notebook Student_Performance_Prediction.ipynb
```

### B. Run the Streamlit App (Deployment)

```bash
cd Streamlit_App
pip install streamlit joblib pandas
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`. Enter study time, past failures,
absences, and G1/G2 grades to get the predicted final grade instantly.

## 6. Tech Stack

- **Language:** Python 3
- **Libraries:** pandas, numpy, matplotlib, seaborn, scikit-learn, xgboost, joblib
- **Deployment:** Streamlit
- **Environment:** Jupyter Notebook / VS Code

## Author

**Vikram Kushwaha**  
B.Tech (Computer Science & Engineering)  
AIML Summer Internship 2026

## 8. Academic Integrity Note

This project was completed as per the AIML Summer Internship 2026 guidelines. AI tools were used
only for learning and code organization; the implementation was understood and completed by the
student.
