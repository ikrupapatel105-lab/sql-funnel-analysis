import sqlite3
import sys
import pandas as pd
import numpy as np

month = sys.argv[1]                      # example: 2026-12
conn = sqlite3.connect("funnel.db")

already = pd.read_sql(f"SELECT COUNT(*) AS n FROM leads WHERE enquiry_date LIKE '{month}%'", conn)["n"][0]
if already > 0:
    sys.exit(f"{month} is already loaded. Nothing added.")

next_lead = int(pd.read_sql("SELECT MAX(lead_id) AS m FROM leads", conn)["m"][0]) + 1
next_event = int(pd.read_sql("SELECT MAX(event_id) AS m FROM events", conn)["m"][0]) + 1

rng = np.random.default_rng(int(month.replace("-", "")))
n = 500
days = pd.Period(month).days_in_month

leads = pd.DataFrame({
    "lead_id": np.arange(next_lead, next_lead + n),
    "company_size": rng.choice(["Small", "Medium", "Large"], n, p=[0.5, 0.35, 0.15]),
    "channel": rng.choice(["Google Ads", "Referral", "LinkedIn", "Website"], n),
    "enquiry_date": pd.to_datetime(month + "-01") + pd.to_timedelta(rng.integers(0, days, n), unit="D"),
})

stages = ["enquiry", "demo_booked", "quote_sent", "purchase"]
pass_rate = [0.60, 0.55, 0.45]
boost = {"Small": 0.85, "Medium": 1.0, "Large": 1.2}

rows = []
for _, lead in leads.iterrows():
    date = lead["enquiry_date"]
    rows.append((int(lead["lead_id"]), "enquiry", date))
    for i, p in enumerate(pass_rate):
        if rng.random() > min(1, p * boost[lead["company_size"]]):
            break
        date = date + pd.Timedelta(days=int(rng.integers(1, 10)))
        rows.append((int(lead["lead_id"]), stages[i + 1], date))

events = pd.DataFrame(rows, columns=["lead_id", "event_type", "event_date"])
events.insert(0, "event_id", range(next_event, next_event + len(events)))

leads.assign(enquiry_date=leads.enquiry_date.dt.strftime("%Y-%m-%d")).to_sql("leads", conn, if_exists="append", index=False)
events.assign(event_date=events.event_date.dt.strftime("%Y-%m-%d")).to_sql("events", conn, if_exists="append", index=False)
print(f"Added {len(leads)} leads and {len(events)} events for {month}")