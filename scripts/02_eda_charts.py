"""Step 2: exploratory analysis and charts (saved to images/)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")
df = pd.read_csv("data/student_performance_clean.csv")

# 1. Distribution of exam scores
fig, ax = plt.subplots(figsize=(7, 4))
sns.histplot(df["Exam_Score"], bins=30, kde=True, ax=ax, color="#4c72b0")
ax.axvline(df["Exam_Score"].mean(), color="red", ls="--", label=f"Mean = {df['Exam_Score'].mean():.1f}")
ax.set(title="Distribution of exam scores", xlabel="Exam score", ylabel="Students")
ax.legend()
fig.tight_layout(); fig.savefig("images/01_score_distribution.png", dpi=150); plt.close(fig)

# 2. Attendance vs score (with fitted line)
fig, ax = plt.subplots(figsize=(7, 4))
sns.regplot(data=df.sample(1500, random_state=1), x="Attendance", y="Exam_Score",
            scatter_kws={"alpha": 0.25, "s": 12}, line_kws={"color": "red"}, ax=ax)
ax.set(title="Attendance vs exam score", xlabel="Attendance (%)", ylabel="Exam score")
fig.tight_layout(); fig.savefig("images/02_attendance_vs_score.png", dpi=150); plt.close(fig)

# 3. Study hours vs score
fig, ax = plt.subplots(figsize=(7, 4))
sns.regplot(data=df.sample(1500, random_state=1), x="Hours_Studied", y="Exam_Score",
            scatter_kws={"alpha": 0.25, "s": 12}, line_kws={"color": "red"}, ax=ax)
ax.set(title="Weekly study hours vs exam score", xlabel="Hours studied per week", ylabel="Exam score")
fig.tight_layout(); fig.savefig("images/03_study_hours_vs_score.png", dpi=150); plt.close(fig)

# 4. Average score by categorical factors
factors = ["Parental_Involvement", "Access_to_Resources", "Motivation_Level", "Family_Income"]
order = ["Low", "Medium", "High"]
fig, axes = plt.subplots(1, 4, figsize=(14, 4), sharey=True)
for ax, col in zip(axes, factors):
    sns.barplot(data=df, x=col, y="Exam_Score", order=order, errorbar=None, ax=ax, color="#55a868")
    ax.set(title=col.replace("_", " "), xlabel="", ylabel="Average exam score")
    ax.set_ylim(60, 72)
fig.tight_layout(); fig.savefig("images/04_score_by_factor.png", dpi=150); plt.close(fig)

# 5. Correlation heatmap (numeric columns)
fig, ax = plt.subplots(figsize=(7, 5.5))
sns.heatmap(df.select_dtypes("number").corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
ax.set_title("Correlation between numeric features")
fig.tight_layout(); fig.savefig("images/05_correlation_heatmap.png", dpi=150); plt.close(fig)

num = df.select_dtypes("number").corr()["Exam_Score"].drop("Exam_Score").sort_values(ascending=False)
num.to_csv("results/correlation_with_exam_score.csv", header=["correlation"])
print(num.round(3))
