import sqlite3
import glob
import pandas as pd

conn = sqlite3.connect("funnel.db")
report = []

for file in sorted(glob.glob("*.sql")):
    sql = open(file).read()
    result = pd.read_sql(sql, conn)
    text = result.to_string(index=False)
    print("\n== " + file + " ==")
    print(text)
    report.append("== " + file + " ==\n" + text + "\n")

open("query_results.txt", "w").write("\n".join(report))
print("\nSaved: query_results.txt")