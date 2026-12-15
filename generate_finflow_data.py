#!/usr/bin/env python
# coding: utf-8

# In[1]:


import csv
import io
import random
import time
from datetime import date, timedelta
from pathlib import Path
import pandas as pd
from faker import Faker

# 1. Setup & Reproducibility Constants
SEED = 42
Faker.seed(SEED)
random.seed(SEED)
fake = Faker("en_US")

AS_OF = date(2026, 5, 10)
SIGNUP_WINDOW_DAYS = 730
SIGNUP_WINDOW_START = AS_OF - timedelta(days=SIGNUP_WINDOW_DAYS)

# 2. Pricing & Correlated Churn Lookup Tables
PLAN_FEES = {
    "Basic": 9.99,
    "Pro": 29.99,
    "Enterprise": 199.00,
}

TIER_CHURN_RATES = {
    "Basic": 0.25,
    "Pro": 0.15,
    "Enterprise": 0.05,
}

REFERRAL_SOURCES = [
    "Organic Search",
    "Paid Search",
    "Social Media",
    "Word of Mouth",
    "Affiliate",
    "Direct",
]
REFERRAL_WEIGHTS = [45, 20, 15, 10, 7, 3]


# 3. Customer Record Generator (Fixed & Extended)
def build_one_customer_extended(index: int) -> dict:
  first = fake.first_name()
  last = fake.last_name()

  # Extension 1: Recent-skew signup dates (peak at ~6 months / 180 days ago)
  # Offset is days after SIGNUP_WINDOW_START (0 = 2 years ago, 730 = AS_OF)
  days_offset = int(
      random.triangular(0, SIGNUP_WINDOW_DAYS, SIGNUP_WINDOW_DAYS - 180)
  )
  signup_date = SIGNUP_WINDOW_START + timedelta(days=days_offset)

  # Extension 2: Referral source
  referral_source = random.choices(
      REFERRAL_SOURCES, weights=REFERRAL_WEIGHTS, k=1
  )[0]

  # Plan tier & fee
  plan_tier = random.choices(
      ["Basic", "Pro", "Enterprise"], weights=[60, 30, 10], k=1
  )[0]
  monthly_fee = PLAN_FEES[plan_tier]

  # Extension 3: Plan-correlated churn rate (Basic: 25%, Pro: 15%, Enterprise: 5%)
  churn_prob = TIER_CHURN_RATES[plan_tier]
  is_active = random.choices(
      [True, False], weights=[1 - churn_prob, churn_prob], k=1
  )[0]

  # Login, churn date, and engagement metrics
  if is_active:
    days_since_login = random.randint(0, 30)
    last_login = AS_OF - timedelta(days=days_since_login)
    churn_date = None

    total_sessions = random.randint(20, 400)
    avg_session_duration = round(random.uniform(3.0, 15.0), 1)
    support_tickets = random.randint(0, 4)
  else:
    days_since_login = random.randint(30, 180)
    last_login = AS_OF - timedelta(days=days_since_login)
    days_since_churn = random.randint(0, days_since_login)
    churn_date = AS_OF - timedelta(days=days_since_churn)

    total_sessions = random.randint(1, 50)
    avg_session_duration = round(random.uniform(1.0, 6.0), 1)
    support_tickets = random.randint(0, 8)

  return {
      "customer_id": f"FF-{index:05d}",
      "first_name": first,
      "last_name": last,
      "email": f"{first.lower()}.{last.lower()}{index}@example.com",
      "city": fake.city(),
      "state": fake.state_abbr(),
      "country": "US",
      "signup_date": signup_date.isoformat(),
      "referral_source": referral_source,
      "plan_tier": plan_tier,
      "monthly_fee": monthly_fee,
      "last_login_date": last_login.isoformat(),
      "total_sessions": total_sessions,
      "avg_session_duration_minutes": avg_session_duration,
      "support_tickets_opened": support_tickets,
      "active": is_active,
      "churn_date": churn_date.isoformat() if churn_date else None,
  }


# 4. Generate 200,000 Customers & Save Base CSV
print("Generating 200,000 customer records...")
start = time.time()
customers = [build_one_customer_extended(i) for i in range(1, 200_001)]
print(f"Generated in {time.time() - start:.2f}s")

raw_csv_path = Path("finflow-customers-200k.csv")
with open(raw_csv_path, "w", newline="", encoding="utf-8") as f:
  writer = csv.DictWriter(f, fieldnames=list(customers[0].keys()))
  writer.writeheader()
  writer.writerows(customers)

# 5. Clean Plan Metadata & Enrich Dataset (Lesson 4.5)
raw_metadata_csv = """plan_tier,marketing_name,target_segment,monthly_fee_listed,launch_date
 Basic ,Starter Plan,Individual,9.99,2019-03-15
PRO,Professional,SMB,29.99,2020-08-01
 enterprise ,Enterprise Plus,Enterprise,199.00,2021-11-30
PRO,Professional,SMB,29.99,2020-08-01
Legacy,Heritage Plan,Individual,,2017-06-12"""

plans_raw = pd.read_csv(
    io.StringIO(raw_metadata_csv), parse_dates=["launch_date"]
)
plans_raw["plan_tier_clean"] = plans_raw["plan_tier"].str.strip().str.title()
plans = (
    plans_raw.drop_duplicates(subset=["plan_tier_clean"], keep="first")
    .drop(columns=["plan_tier"])
    .copy()
)

df = pd.read_csv(
    raw_csv_path, parse_dates=["signup_date", "last_login_date", "churn_date"]
)
df_enriched = pd.merge(
    df, plans, left_on="plan_tier", right_on="plan_tier_clean", how="left"
)

enriched_csv_path = Path("finflow-enriched-200k.csv")
df_enriched.to_csv(enriched_csv_path, index=False)
print(f"Saved {enriched_csv_path} with shape {df_enriched.shape}\n")

# 6. Sanity Check Verification
churn_by_tier = (1 - df_enriched.groupby("plan_tier")["active"].mean()) * 100
print("Verified Churn Rate by Tier (Target: Basic ~25%, Pro ~15%, Ent ~5%):")
print(churn_by_tier.round(2))


# In[2]:


import pandas as pd

# Load the dataset (skip if df_enriched is already in memory)
df = pd.read_csv(
    "finflow-enriched-200k.csv",
    parse_dates=["signup_date", "last_login_date", "churn_date"],
)

# 1. Plan tier distribution (Target: ~60% Basic, ~30% Pro, ~10% Enterprise)
print("--- 1. Plan Tier Distribution ---")
tier_pct = df["plan_tier"].value_counts(normalize=True) * 100
print(tier_pct.round(2))
print()

# 2. Referral source distribution (Target: 45 / 20 / 15 / 10 / 7 / 3)
print("--- 2. Referral Source Distribution ---")
ref_pct = df["referral_source"].value_counts(normalize=True) * 100
print(ref_pct.round(2))
print()

# 3. Recent-skew signup dates (Target: ~60% in last 12 months, ~90% in last 18 months)
print("--- 3. Signup Date Recency ---")
as_of = pd.Timestamp("2026-05-10")
in_last_12m = (df["signup_date"] >= as_of - pd.Timedelta(days=365)).mean() * 100
in_last_18m = (df["signup_date"] >= as_of - pd.Timedelta(days=545)).mean() * 100
print(f"Signed up in last 12 months: {in_last_12m:.1f}%")
print(f"Signed up in last 18 months: {in_last_18m:.1f}%")
print(
    f"Full date range: {df['signup_date'].min().date()} to"
    f" {df['signup_date'].max().date()}"
)
print()

# 4. Churn rate by plan tier (Target: Basic ~25%, Pro ~15%, Enterprise ~5%)
print("--- 4. Churn Rate by Plan Tier ---")
churn_by_tier = (1 - df.groupby("plan_tier")["active"].mean()) * 100
print(churn_by_tier.round(2))
print()

# 5. Active Monthly Recurring Revenue (MRR)
active_mrr = df.loc[df["active"], "monthly_fee"].sum()
print(f"--- 5. Active MRR: ${active_mrr:,.2f} ---")


# In[3]:


df_clean = df_enriched.drop(columns=["referral_source"], errors="ignore").copy()


# In[4]:


df_clean.to_csv("finflow-enriched-200k.csv", index=False)


# In[ ]:




