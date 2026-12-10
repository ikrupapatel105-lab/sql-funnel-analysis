import sqlite3
import sys
import pandas as pd

conn = sqlite3.connect("funnel.db")
sql = open(sys.argv[1]).read()
print(pd.read_sql(sql, conn).to_string(index=False))