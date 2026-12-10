import sqlite3
import pandas as pd
import numpy as np

rng = np.random.default_rng(7)
n = 5000

leads = pd.DataFrame({
    "lead_id": np.arange(1, n + 1),
    "company_size": rng.choice(["Small", "Medium", "Large"], n, p=[0.5, 0.35, 0.15]),
    "channel": rng.choice(["Google Ads", "Referral", "LinkedIn", "Website"], n),
    "enquiry_date": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 330, n), unit="D"),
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
events.insert(0, "event_id", range(1, len(events) + 1))

conn = sqlite3.connect("funnel.db")
leads.assign(enquiry_date=leads.enquiry_date.dt.strftime("%Y-%m-%d")).to_sql("leads", conn, if_exists="replace", index=False)
events.assign(event_date=events.event_date.dt.strftime("%Y-%m-%d")).to_sql("events", conn, if_exists="replace", index=False)
print("Database created: funnel.db")