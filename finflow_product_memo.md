MEMORANDUM: FinFlow Customer Churn Investigation
To: Lina (VP of Product), Product Leadership Directors

From: Product Analytics (via Hannah Whitford, Northstar)

Date: December 15, 2026

Subject: Tier-Level Churn Drivers and Retention Priorities

Executive Summary
FinFlow’s overall customer churn rate is ~20.0% across 200,000 accounts, but churn is heavily concentrated in our entry-level tier: Starter Plan (Basic) customers churn at ~25.0%—five times the ~5.0% churn rate of Enterprise Plus (Enterprise) customers. Because Starter Plan accounts represent 60% of our user base (~120,000 subscribers) and monthly signups have accelerated sharply over the past 12 months, reducing Starter Plan churn is FinFlow’s highest-leverage retention priority.

Findings
Starter Plan Churn Is 5x Higher Than Enterprise: Starter Plan (Basic) customers churn at ~25.0%, compared to ~15.0% for Professional (Pro) and ~5.0% for Enterprise Plus (Enterprise). Starter Plan alone accounts for roughly three-quarters of all lost customer accounts.

Enterprise Anchors Revenue While Starter Drives Volume: Enterprise Plus makes up just 10% of subscribers (~20,000 accounts) yet generates over half of FinFlow’s active monthly recurring revenue (~$3.78M/month), whereas Starter Plan generates ~$0.90M/month across ~90,000 active users.

Tier Churn Gaps Hold Steady Across All 25 Cohorts: Cross-tabulating signup cohorts from May 2024 through May 2026 confirms that the ~25% / ~15% / ~5% churn separation persists across every acquisition month rather than stemming from a single seasonal dip.

Low Session Volume and Support Friction Precedes Churn: Churned subscribers average ~25 total sessions and open roughly twice as many support tickets (~4.0 tickets) as active subscribers (~210 sessions, ~2.0 tickets), signaling early onboarding drop-off.

Recommendations
Redesign Starter Plan Onboarding & Upgrade Flows (Highest Impact): Focus product investment on first-30-day activation and Starter-to-Professional upgrade prompts. Reducing Starter Plan churn by 5 percentage points (from 25% to 20%) would retain roughly 6,000 customers and preserve ~$720,000 in annualized recurring revenue.

Trigger Proactive Outreach on Repeat Support Tickets: Flag Starter and Professional accounts opening 3 or more support tickets within their first 60 days for automated success intervention before session activity drops below 30 sessions.

Standardize Equal-Tenure Cohort Tracking in Production: Instrument 30-, 60-, and 90-day post-signup churn tracking so product leadership can measure whether onboarding changes improve retention without waiting for full cohort maturation.

Data Caveats and Limitations
This analysis was prototyped on a synthetic 200,000-customer dataset (finflow-enriched-200k.csv) generated via Python Faker and modeled against FinFlow’s 21-field schema and pricing tiers, rather than live production records. Before executing product changes, these queries must be run directly against FinFlow’s production data warehouse to confirm exact schema parity, validate billing tables, and verify sample sizes and true tenure effects.

AI Use Note
AI assistance (Gemini) was used during this engagement to verify Pandas aggregation syntax, debug tier-weighted churn generation logic, and structure Plotly subplot layouts. All generated code, statistical calculations, and dashboard visuals were independently executed, sanity-checked against target distributions, and verified against the 200,000-row dataset by the analyst.