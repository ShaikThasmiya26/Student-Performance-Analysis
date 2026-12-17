# 🎓 Student Performance Analysis: What Drives Exam Scores?

**What the title means**

- **Student Performance**: how well students do in their final exam (the `Exam_Score` column, 55 to 100).
- **Analysis**: cleaning the data, exploring it with charts and SQL, and building a model to find *which factors matter most*: study habits, attendance, family background, school and personal factors.
- **The question in the subtitle**: the goal is not only to describe scores, but to find what actually moves them, so that schools and students know where effort pays off.

---

## Project Overview

Exam results depend on many things at once: how much a student studies, whether they attend class, the support they get at home, access to resources and more. This project analyses a dataset of **6,607 students and 20 attributes** to measure how each factor relates to exam score.

The workflow has four steps:

1. **Clean** the data: fill missing values and fix an impossible score.
2. **Explore** it with statistics and charts.
3. **Query** it with SQL to answer specific business-style questions.
4. **Model** it with regression to predict exam scores and rank the factors.

**Dataset:** Kaggle *Student Performance Factors* (6,607 rows). Columns include hours studied, attendance, previous scores, tutoring sessions, sleep, parental involvement, family income, teacher quality, school type, peer influence and more. Check the dataset's page on Kaggle for its licence and terms of use.

## Objectives

- Clean and validate the dataset.
- Identify which factors are most strongly related to exam score.
- Compare student groups with SQL (attendance bands, parental involvement, tutoring, school type).
- Build a model that predicts exam score and report how accurate it is.
- Turn the results into clear, practical findings.

## Technologies Used

| Area | Tools |
|---|---|
| Language | Python 3 |
| Data handling | pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine learning | scikit-learn (Linear Regression, Random Forest) |
| SQL | SQLite (queries in `sql/analysis_queries.sql`) |

## Project Structure

```
Student-Performance-Analysis/
├── data/
│   ├── StudentPerformanceFactors.csv     # raw dataset
│   └── student_performance_clean.csv     # output of step 1
├── scripts/
│   ├── 01_clean.py                       # cleaning
│   ├── 02_eda_charts.py                  # exploration and charts
│   ├── 03_model.py                       # regression models and feature importance
│   └── 04_run_sql.py                     # runs the SQL queries on SQLite
├── sql/
│   └── analysis_queries.sql              # 7 analysis queries
├── images/                               # all charts
├── results/                              # metrics, importances, SQL output
├── requirements.txt
└── README.md
```

## How to Run

```bash
git clone https://github.com/ShaikThasmiya26/Student-Performance-Analysis.git
cd Student-Performance-Analysis
pip install -r requirements.txt

python scripts/01_clean.py
python scripts/02_eda_charts.py
python scripts/03_model.py
python scripts/04_run_sql.py
```

Run the scripts from the project root, in order.

## Data Cleaning

| Issue | Rows | Fix |
|---|---|---|
| Missing `Teacher_Quality` | 78 | Filled with the most common value |
| Missing `Parental_Education_Level` | 90 | Filled with the most common value |
| Missing `Distance_from_Home` | 67 | Filled with the most common value |
| Exam score above 100 | 1 | Capped at 100 |
| Duplicate rows | 0 | None found |

## Result & Visualization

**Exam scores** average **67.2** and are tightly clustered (the middle half of students score between 65 and 69).

![Score distribution](images/01_score_distribution.png)

**Attendance and study hours** show the clearest upward trends:

| Attendance vs score | Study hours vs score |
|---|---|
| ![Attendance](images/02_attendance_vs_score.png) | ![Study hours](images/03_study_hours_vs_score.png) |

**Average score by support factors** (y-axis starts at 60 to make the differences visible):

![Score by factor](images/04_score_by_factor.png)

**Correlation with exam score:**

![Correlation heatmap](images/05_correlation_heatmap.png)

**What matters most for prediction (Random Forest):**

![Feature importance](images/06_feature_importance.png)

### SQL results

Average exam score by attendance band:

| Attendance | Students | Avg score |
|---|---|---|
| 60–70% | 1,734 | 64.33 |
| 71–80% | 1,689 | 66.43 |
| 81–90% | 1,594 | 68.34 |
| 91–100% | 1,590 | 70.15 |

All query outputs are in [`results/sql_results.md`](results/sql_results.md).

### Model performance (80/20 train-test split)

| Model | R² | Mean absolute error |
|---|---|---|
| **Linear Regression** | **0.77** | **0.45 points** |
| Random Forest | 0.67 | 1.08 points |

![Actual vs predicted](images/07_actual_vs_predicted.png)

## Key Findings

1. **Attendance is the strongest factor.** It has the highest correlation with exam score (0.58) and the highest importance in the model. Students attending 91–100% of classes average **70.2**, against **64.3** for those at 60–70%, a gap of almost 6 points.
2. **Study hours come second** (correlation 0.45). Holding other factors equal, each extra weekly study hour is associated with about **+0.3 points**, and every 10 extra percentage points of attendance with about **+2 points**.
3. **Tutoring helps.** Each additional tutoring session per month is associated with about **+0.5 points**. Students with none average 66.5, against 69.1 for those with five sessions (a small group of 103 students).
4. **Home and school support matter.** Students with *low* parental involvement score about 2 points lower than those with high involvement, and *low* access to resources shows a similar gap (about 2 points). Internet access is associated with about +0.9 points.
5. **Some factors barely matter.** School type (public 67.2 vs private 67.3), gender and sleep hours show almost no relationship with score.
6. **Learning disabilities** are associated with an average of about 1 point lower (66.3 vs 67.4).
7. **A simple model works well.** Linear Regression (R² 0.77) beat Random Forest (R² 0.67), which suggests the relationships are mostly linear. Predictions are within about half a point on average.

**Caution:** this is observational data. These are associations, not proof of cause and effect. Differences between most groups are small compared with the spread in scores.

## Future Improvements

- Build an interactive **Power BI or Streamlit dashboard** so non-technical users can filter by attendance, school type and more.
- Try **gradient boosting (XGBoost / LightGBM)** and tune hyperparameters, with cross-validation rather than a single split.
- Add a **classification view** (pass / at-risk / high-achiever) so schools can identify students who need support early.
- Explain predictions with **SHAP values** for individual students.
- Validate on a **second, real-world dataset**, since the findings should be tested on other data before drawing wider conclusions.
- Package the pipeline as a notebook or script with command-line options and unit tests.

## Author

**Shaik Thasmiya**: data and machine-learning enthusiast who turns raw data into clear, evidence-backed insights.

🔗 GitHub: [@ShaikThasmiya26](https://github.com/ShaikThasmiya26)
