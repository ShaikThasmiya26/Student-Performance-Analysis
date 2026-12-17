"""Step 1: clean the raw dataset.

- fill missing categorical values with the most common value (mode)
- cap exam scores at 100 (one record is 101, which is impossible)
- drop duplicate rows
- add an attendance band used in the SQL / EDA steps
"""
import pandas as pd

RAW = "data/StudentPerformanceFactors.csv"
CLEAN = "data/student_performance_clean.csv"

df = pd.read_csv(RAW)
report = {"rows_raw": len(df)}

missing = df.isna().sum()
report["missing_before"] = missing[missing > 0].to_dict()
for col in missing[missing > 0].index:
    df[col] = df[col].fillna(df[col].mode()[0])

report["scores_above_100"] = int((df["Exam_Score"] > 100).sum())
df["Exam_Score"] = df["Exam_Score"].clip(upper=100)

report["duplicates_dropped"] = int(df.duplicated().sum())
df = df.drop_duplicates()

df["Attendance_Band"] = pd.cut(
    df["Attendance"], bins=[59, 70, 80, 90, 100],
    labels=["60-70", "71-80", "81-90", "91-100"])

df.to_csv(CLEAN, index=False)
report["rows_clean"] = len(df)
print(report)
