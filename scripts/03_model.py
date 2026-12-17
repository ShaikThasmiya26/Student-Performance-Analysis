"""Step 3: predict exam score from the other features."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

df = pd.read_csv("data/student_performance_clean.csv").drop(columns="Attendance_Band")
X, y = df.drop(columns="Exam_Score"), df["Exam_Score"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)

cat = X.select_dtypes(exclude="number").columns.tolist()
pre = ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), cat)], remainder="passthrough")

models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1),
}
metrics, fitted = {}, {}
for name, m in models.items():
    pipe = Pipeline([("pre", pre), ("model", m)]).fit(X_tr, y_tr)
    pred = pipe.predict(X_te)
    metrics[name] = {"R2": round(r2_score(y_te, pred), 3), "MAE": round(mean_absolute_error(y_te, pred), 2)}
    fitted[name] = (pipe, pred)
print(metrics)
json.dump(metrics, open("results/model_metrics.json", "w"), indent=2)

# Feature importance from the random forest; one-hot columns are summed back to the
# original feature so each factor gets a single score.
rf = fitted["Random Forest"][0]
names = rf.named_steps["pre"].get_feature_names_out()
imp = pd.Series(rf.named_steps["model"].feature_importances_, index=names)
imp.index = [n.split("__")[1] for n in imp.index]
grouped = {}
for n, v in imp.items():
    base = next((c for c in cat if n.startswith(c + "_")), n)
    grouped[base] = grouped.get(base, 0) + v
top = pd.Series(grouped).sort_values(ascending=False)
top.to_csv("results/feature_importance.csv", header=["importance"])
print(top.head(8).round(3))

fig, ax = plt.subplots(figsize=(7, 4.5))
sns.barplot(x=top.head(10).values, y=top.head(10).index, ax=ax, color="#4c72b0")
ax.set(title="Top 10 features for predicting exam score (Random Forest)", xlabel="Importance", ylabel="")
fig.tight_layout(); fig.savefig("images/06_feature_importance.png", dpi=150); plt.close(fig)

pred = fitted["Linear Regression"][1]
fig, ax = plt.subplots(figsize=(5.5, 5))
ax.scatter(y_te, pred, alpha=0.3, s=10)
lim = [y_te.min(), y_te.max()]
ax.plot(lim, lim, "r--")
ax.set(title="Linear Regression: actual vs predicted", xlabel="Actual score", ylabel="Predicted score")
fig.tight_layout(); fig.savefig("images/07_actual_vs_predicted.png", dpi=150); plt.close(fig)
