"""Step 4: load the cleaned data into SQLite and run sql/analysis_queries.sql."""
import sqlite3

import pandas as pd

df = pd.read_csv("data/student_performance_clean.csv")
con = sqlite3.connect(":memory:")
df.to_sql("students", con, index=False)

queries = [q.strip() for q in open("sql/analysis_queries.sql").read().split(";") if "SELECT" in q]
out = []
for q in queries:
    title = [l for l in q.splitlines() if l.startswith("--")][-1].lstrip("- ").strip()
    res = pd.read_sql_query(q, con)
    print(f"\n{title}\n{res.to_string(index=False)}")
    out.append(f"## {title}\n\n{res.to_markdown(index=False)}\n")
open("results/sql_results.md", "w").write("\n".join(out))
