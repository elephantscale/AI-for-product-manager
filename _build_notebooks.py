"""Build all 4 lab notebooks as valid Jupyter .ipynb files."""
import json
import os

BASE = r"c:\Users\aupad\OneDrive\Documents\GitHub\AI-for-product-manager"
_id = 0

def new_id():
    global _id
    _id += 1
    return f"cell{_id:04d}"

def nb(cells):
    return {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.10.0"}
        },
        "cells": cells
    }

def md(src):
    return {"cell_type": "markdown", "id": new_id(), "metadata": {}, "source": src}

def code(src):
    return {"cell_type": "code", "id": new_id(), "metadata": {},
            "execution_count": None, "outputs": [], "source": src}

def save(filename, cells):
    path = os.path.join(BASE, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(nb(cells), f, indent=1, ensure_ascii=False)
    print(f"  Written: {filename}  ({os.path.getsize(path):,} bytes)")

# ============================================================
# LAB 1 — Identifying AI Opportunities
# ============================================================
lab1 = [
md("""# 🧪 Lab 1 — Identifying AI Opportunities in a Product Area
**AI for Product Managers | Visa Rotational APM Program**

---

⏱️ **Estimated Time:** 20–25 minutes
👥 **Format:** Individual review + group discussion

---"""),

md("""## 1. Introduction

One of the most valuable skills a PM can develop in the AI era is the ability to **identify where AI creates real business value** — not just where it's technically possible.

In this lab, you will:
- Review a synthetic dataset of customer issues in a payments product
- Spot patterns across transaction problems, support trends, and customer pain points
- Identify **2–3 product areas** where AI could create measurable value
- Prioritize those opportunities using a simple framework

> **Key mindset:** AI is not a solution looking for a problem. Your job as a PM is to start with the customer problem and ask: *could AI make this meaningfully better?*"""),

md("""## 2. Scenario

You are a **Product Manager on the Visa Consumer Payments team**. Your Head of Product has asked you to prepare a short briefing on potential AI investments for the next planning cycle.

Your team has pulled together data from three sources:
1. **Customer support tickets** — what problems are customers raising most often?
2. **Transaction issue logs** — where are friction and failure points in the payment flow?
3. **Operational metrics** — where is your team spending the most manual effort?

Your task is to **analyze this data and identify the top AI opportunities** your team should investigate further."""),

md("""## 3. Activity

### Step 1 — Review the Data

Run the cell below to load a synthetic dataset representing one quarter of customer issues and support trends. Read through the output carefully before moving to the next step."""),

code("""import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Synthetic Dataset: Customer Support & Transaction Issues (Q3)
support_data = pd.DataFrame({
    'Issue Category': [
        'Declined transactions — unclear reason',
        'Fraud alerts — false positives',
        'Delayed payment notifications',
        'Unrecognized charges',
        'Dispute resolution — too slow',
        'Card not accepted internationally',
        'Rewards not applied correctly',
        'Checkout friction — too many steps',
        'Onboarding — confusing verification',
        'Customer support wait times'
    ],
    'Support Tickets (Q3)': [3420, 2890, 2100, 1870, 1650, 1340, 1120, 980, 870, 760],
    'Avg Resolution Time (days)': [3.2, 1.5, 0.5, 4.8, 12.1, 2.3, 2.0, 0.3, 1.8, 0.8],
    'Customer Satisfaction (CSAT)': [2.8, 3.1, 3.5, 2.6, 2.1, 3.3, 3.4, 3.7, 3.2, 3.0],
    'Manual Ops Effort (hrs/week)': [210, 340, 45, 190, 480, 60, 70, 15, 85, 120]
})

print("=" * 65)
print("  Q3 Customer Support & Transaction Issues — Payments Product")
print("=" * 65)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
display(support_data)"""),

md("""### Step 2 — Visualize the Top Pain Points

Run the cell below to see the top issues by volume and operational effort. Use these charts to guide your pattern-spotting in Step 3."""),

code("""fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle('Q3 Payments Product — Key Issue Signals', fontsize=14, fontweight='bold')

bars1 = axes[0].barh(
    support_data['Issue Category'],
    support_data['Support Tickets (Q3)'],
    color='#1a6bb5', edgecolor='white'
)
axes[0].set_xlabel('Support Tickets (Q3)', fontsize=11)
axes[0].set_title('Support Ticket Volume by Issue', fontsize=12, fontweight='bold')
axes[0].invert_yaxis()
axes[0].tick_params(axis='y', labelsize=9)
for bar, val in zip(bars1, support_data['Support Tickets (Q3)']):
    axes[0].text(val + 30, bar.get_y() + bar.get_height()/2,
                 f'{val:,}', va='center', fontsize=8)

bars2 = axes[1].barh(
    support_data['Issue Category'],
    support_data['Manual Ops Effort (hrs/week)'],
    color='#e05c7a', edgecolor='white'
)
axes[1].set_xlabel('Manual Ops Effort (hrs/week)', fontsize=11)
axes[1].set_title('Operational Effort Required per Issue', fontsize=12, fontweight='bold')
axes[1].invert_yaxis()
axes[1].tick_params(axis='y', labelsize=9)
for bar, val in zip(bars2, support_data['Manual Ops Effort (hrs/week)']):
    axes[1].text(val + 5, bar.get_y() + bar.get_height()/2,
                 f'{val}h', va='center', fontsize=8)

plt.tight_layout()
plt.show()"""),

md("""### Step 3 — Spot the Patterns

Before jumping to solutions, spend **3–4 minutes** reviewing the data. Use the prompts below to guide your thinking:

- Which issues have the **highest ticket volume AND low customer satisfaction**?
- Which issues require the **most manual operational effort**? Could automation help?
- Which issues have **long resolution times**? What is the cost of that delay to the customer?
- Are there issues that cluster together — could one AI solution address multiple problems?

---

📝 **Your turn:** Jot down 2–3 patterns you notice. Then move to Step 4."""),

md("""### Step 4 — Review the AI Opportunity Framework

Run the cell below to see a **sample AI Opportunity Assessment**. Then complete the blank table in Step 5 with your own findings."""),

code("""# Sample AI Opportunity Assessment (Example)
example = pd.DataFrame({
    'Problem': [
        'Dispute resolution takes 12 days avg',
        'Fraud alerts — 2,890 false positives/qtr'
    ],
    'AI Opportunity': [
        'AI-assisted dispute triage and auto-resolution for low-risk cases',
        'ML model to reduce false positive rate in fraud detection'
    ],
    'Expected Value': [
        'Reduce resolution time by ~60%; save ~480 ops hrs/week',
        'Improve CSAT; reduce unnecessary card blocks'
    ],
    'Feasibility': ['Medium', 'High'],
    'Possible Risk': [
        'Model error could wrongly deny valid dispute',
        'Relaxed model could miss real fraud events'
    ]
})

print("EXAMPLE — AI Opportunity Assessment")
print("-" * 80)
display(example)"""),

md("""### Step 5 — Complete Your Own Opportunity Table

Fill in the table below with **2–3 AI opportunities** you identified from the data.
Edit the placeholder text in the code cell, then run it.

> **Tip:** Think beyond automation — consider personalization, prediction, and intelligent alerting."""),

code("""# PARTICIPANT TASK — Edit the rows below with your own findings

my_opportunities = pd.DataFrame({
    'Problem': [
        '[ Your problem #1 ]',
        '[ Your problem #2 ]',
        '[ Your problem #3 ]'
    ],
    'AI Opportunity': [
        '[ Describe the AI capability ]',
        '[ Describe the AI capability ]',
        '[ Describe the AI capability ]'
    ],
    'Expected Value': [
        '[ Business or customer impact ]',
        '[ Business or customer impact ]',
        '[ Business or customer impact ]'
    ],
    'Feasibility (H/M/L)': ['H / M / L', 'H / M / L', 'H / M / L'],
    'Possible Risk': [
        '[ Key concern ]',
        '[ Key concern ]',
        '[ Key concern ]'
    ]
})

print("MY AI OPPORTUNITY ASSESSMENT")
print("-" * 80)
display(my_opportunities)"""),

md("""---

## 4. Reflection & Discussion

Take 5 minutes to discuss the following questions with your group:

**1. Signal prioritization**
You had multiple dimensions of data: volume, resolution time, CSAT, and ops effort. Which signal did you weight most heavily, and why? Would different stakeholders weigh them differently?

**2. Feasibility vs. impact**
Dispute resolution has the highest ops effort but may be the hardest to automate safely. How do you balance feasibility against business impact in your prioritization?

**3. The PM's role**
Which opportunities would require the most cross-functional alignment (engineering, legal, risk, compliance)? How does that affect your roadmap thinking?

**4. What's missing?**
What additional data or signals would you want before committing budget to one of these AI initiatives?

---"""),

md("""## 5. Key Takeaway

> **Great PMs don't start with AI — they start with the problem.**

The most impactful AI investments emerge when you:

1. **Ground yourself in real signals** — support trends, CSAT, resolution time, and ops cost are your compass.
2. **Look for clusters of pain** — the best AI opportunities often sit at the intersection of high volume, low satisfaction, and high manual effort.
3. **Think in value and risk, not just capability** — just because AI *can* do something doesn't mean it *should*.
4. **Stay customer-obsessed** — the question is always: *does this make the customer experience meaningfully better?*

---

**Next Lab →** Lab 2: Prompting for Product Ideation — Learn how to use GenAI as a thought partner for feature development."""),
]

save("Lab1_AI_Opportunity_Identification.ipynb", lab1)

# ============================================================
# LAB 2 — Prompting for Product Ideation
# ============================================================
lab2 = [
md("""# 🧪 Lab 2 — Prompting for Product Ideation
**AI for Product Managers | Visa Rotational APM Program**

---

⏱️ **Estimated Time:** 20–25 minutes
👥 **Format:** Individual exercise + paired comparison + group debrief

---"""),

md("""## 1. Introduction

Generative AI tools like ChatGPT, Gemini, and Copilot can be powerful **thought partners for product managers** — helping you ideate faster, stress-test ideas, and structure your thinking.

But the quality of the output depends almost entirely on the quality of your **prompt**.

In this lab, you will:
- Compare weak vs. strong prompts and understand why output quality differs
- Practice key prompting techniques: **role prompting**, **constraints**, and **structured output requests**
- Rewrite a basic prompt into a senior-PM-grade prompt
- Critically evaluate AI-generated feature ideas the way a real PM would

> **Key mindset:** A great prompt is like a great product brief — the more specific and contextual you are, the more useful the output."""),

md("""## 2. Scenario

You are a **Senior PM on the Visa Digital Payments team**. Leadership has asked you to come to the next planning session with 3–4 candidate feature ideas for improving the **checkout and payment experience** for small business merchants.

You have 30 minutes before the meeting. You decide to use a GenAI tool to help you quickly generate and pressure-test ideas before presenting them to leadership.

**Your challenge:** Get useful, PM-grade output from GenAI — not generic, not vague, not aspirational fluff."""),

md("""## 3. Activity

### Step 1 — Anatomy of a Weak Prompt

Run the cell below to compare a weak prompt with a strong prompt across six key dimensions."""),

code("""import pandas as pd

# Prompt Comparison Table
prompt_comparison = pd.DataFrame({
    'Dimension': [
        'Role / Context',
        'Audience',
        'Constraints',
        'Output Format',
        'Success Criteria',
        'Tone'
    ],
    'Weak Prompt': [
        'None — no role or context given',
        'Not specified',
        'None — no guardrails or scope',
        'Freeform — whatever the model chooses',
        'Not defined',
        'Casual, vague'
    ],
    'Strong Prompt': [
        'Explicitly sets role: "You are a Senior PM at a fintech company..."',
        'Defined: small business merchants in the US',
        'Scoped: mobile checkout, 6-month delivery, no new infrastructure',
        'Structured: table with feature name, user problem, KPI, and key risk',
        'Defined: reduce checkout drop-off by 15%',
        'Executive-ready, concise, business-focused'
    ]
})

print("PROMPT QUALITY COMPARISON")
print("-" * 80)
display(prompt_comparison)"""),

md("""---

### The Prompts Side-by-Side

---

**Weak Prompt:**
```
Give me some ideas for improving payments.
```

---

**Strong Prompt:**
```
You are a Senior Product Manager at a payments technology company working on
the checkout experience for small business merchants in the United States.

Generate 4 AI-powered feature ideas that could reduce checkout drop-off rates
for small merchants accepting card-not-present (online) payments. Each feature should:
- Target a specific friction point in the current checkout flow
- Be feasible to build within 6 months without requiring new payment infrastructure
- Be explainable to a merchant with no technical background

For each feature, provide:
1. Feature name (short, memorable)
2. User problem it solves (1 sentence)
3. How AI is used (1 sentence)
4. Primary success metric (KPI)
5. Biggest risk or concern

Format your response as a table. Keep language concise and business-focused.
```

---

**What changed?** The strong prompt added: a defined role, a specific audience, concrete constraints, a structured output format, and a clear success criterion. Each addition reduces vagueness and increases the usefulness of the output."""),

md("""### Step 2 — Simulated AI Output

Below is a **simulated response** to the strong prompt above. In a live session with internet access, you would paste the prompt into ChatGPT or Gemini and get a real response.

For this lab, we've pre-populated a realistic AI response so you can focus on **evaluating and critiquing** the output — which is the real PM skill."""),

code("""# Simulated AI-Generated Feature Ideas (Response to Strong Prompt)

ai_output = pd.DataFrame({
    'Feature Name': [
        'Smart Retry',
        'Checkout Confidence Score',
        'Instant Decline Explainer',
        'Adaptive Payment Form'
    ],
    'User Problem Solved': [
        'Customers abandon checkout after a single card decline, even if the issue is temporary',
        'Merchants have no visibility into why customers drop off at checkout',
        'Customers receive vague decline messages and have no idea how to resolve them',
        'Long payment forms cause drop-off, especially on mobile devices'
    ],
    'How AI Is Used': [
        'ML model detects transient vs. permanent decline reasons and auto-retries at optimal timing',
        'Real-time scoring model predicts checkout completion probability and surfaces friction signals',
        'NLP model translates cryptic decline codes into plain-language guidance for cardholders',
        'AI pre-fills form fields based on device, location, and transaction history'
    ],
    'Primary KPI': [
        'Checkout completion rate',
        'Merchant dashboard engagement and time-to-insight',
        'Customer re-attempt rate after decline',
        'Mobile checkout completion rate'
    ],
    'Biggest Risk': [
        'Retrying too aggressively could flag merchant for unusual activity',
        'Score may be misread as a guarantee; merchant over-relies on it',
        'Incorrect explanation could mislead customer or expose sensitive data',
        'Pre-fill errors could cause payment failures or fraud exposure'
    ]
})

print("SIMULATED AI OUTPUT — AI-Powered Checkout Features")
print("-" * 80)
display(ai_output)"""),

md("""### Step 3 — Write Your Own Improved Prompt

Now it's your turn. Pick a **different product scenario** from the list below, then write your own strong prompt in the space provided after this cell.

**Choose one scenario:**
- A) AI features to reduce card fraud disputes for premium cardholders
- B) AI features to improve onboarding for new merchant accounts
- C) AI features to personalize rewards and offers for frequent travelers
- D) AI features to help gig economy workers manage payment uncertainty

**Your prompt must include:**
1. A clear role/persona for the AI
2. A specific audience (who is affected)
3. At least 2 constraints (timeline, scope, or technical)
4. A structured output format request
5. A success criterion or metric

---"""),

md("""### ✏️ Your Improved Prompt — Write It Here

*(Double-click this cell to edit it. Replace the placeholder text with your own prompt.)*

---

**My Scenario Choice:** [ A / B / C / D ]

**My Prompt:**

```
[ Write your improved prompt here ]




```

---"""),

md("""### Step 4 — Critique the AI Output Like a PM

Look back at the **simulated AI output** from Step 2. A PM's job is not just to consume AI output — it's to **challenge, refine, and pressure-test** it.

Run the cell below to open the PM Critique Framework, then fill in your assessment."""),

code("""# PM Critique Framework for AI-Generated Features

critique = pd.DataFrame({
    'Evaluation Lens': [
        'Customer Value',
        'Measurability',
        'Feasibility',
        'Risk / Governance',
        'Strategic Fit'
    ],
    'Question to Ask': [
        'Does this solve a real, frequent customer pain — or is it a nice-to-have?',
        'Is the KPI specific enough to declare success? How would we measure it?',
        'Can this be built in the stated timeline? What dependencies exist?',
        'What could go wrong? Who needs to sign off (legal, risk, compliance)?',
        'Does this align with our current product strategy and OKRs?'
    ],
    'My Assessment — Feature: Smart Retry': [
        '[ Your assessment ]',
        '[ Your assessment ]',
        '[ Your assessment ]',
        '[ Your assessment ]',
        '[ Your assessment ]'
    ]
})

print("PM CRITIQUE FRAMEWORK — Evaluating AI-Generated Feature Ideas")
print("-" * 80)
display(critique)
print()
print("Fill in the 'My Assessment' column above, then discuss with your group.")"""),

md("""---

## 4. Reflection & Discussion

**1. Prompt quality matters more than you think**
How different do you think the output would be between the weak and strong prompts in a real GenAI tool? What surprised you about what a well-structured prompt can produce?

**2. AI as a first draft, not a final answer**
Which of the four AI-generated features would you feel comfortable presenting to leadership immediately? Which ones need more refinement? What would you change?

**3. The PM as editor**
How does using GenAI for ideation change the PM's role — from generator of ideas to **editor and curator**? Is that a skill shift you're comfortable with?

**4. Governance of AI-assisted product work**
If AI helped you generate the idea, and AI helped you write the spec — what does the PM actually own? How do you ensure accountability and judgment remain with humans?

---"""),

md("""## 5. Key Takeaway

> **Prompting is a product skill. Treat it like writing a good brief.**

Senior PMs who master prompting will:
- **Move faster** through ideation cycles without waiting on research teams
- **Get more structured, useful output** by applying product thinking to every prompt
- **Maintain judgment** — using AI as a thought partner, not a decision-maker
- **Ask better follow-up questions** — iterating on AI output like a product review process

The best prompt engineers in product contexts are those who already know how to write a great PRD: clear on the user, the problem, the constraints, and the definition of done.

---

**Next Lab →** Lab 3: AI Feature Evaluation Using Product Metrics — Learn how to assess whether an AI feature is actually working."""),
]

save("Lab2_GenAI_Product_Ideation.ipynb", lab2)

# ============================================================
# LAB 3 — AI Feature Evaluation Using Product Metrics
# ============================================================
lab3 = [
md("""# 🧪 Lab 3 — AI Feature Evaluation Using Product Metrics
**AI for Product Managers | Visa Rotational APM Program**

---

⏱️ **Estimated Time:** 20–25 minutes
👥 **Format:** Individual analysis + small group recommendation + class debrief

---"""),

md("""## 1. Introduction

Shipping an AI feature is only half the job. The harder question is: **how do you know if it's actually working?**

AI features fail in ways that traditional features don't — they can be technically functional but practically useless, accurate on average but harmful in edge cases, or engaging for some users while alienating others.

In this lab, you will:
- Review a synthetic dataset from a pilot of an AI-powered fraud alert feature
- Interpret what the metrics tell you — and what they don't
- Perform 1–2 simple calculations to evaluate feature performance
- Make a **launch recommendation** with supporting rationale

> **Key mindset:** Metrics don't make decisions — PMs do. Your job is to know which metrics matter, how to read them, and when the data is telling you something is wrong."""),

md("""## 2. Scenario

Your team recently ran a **90-day pilot** of an AI-powered **Smart Fraud Alert** feature. The feature uses a machine learning model to send cardholders real-time, personalized alerts when a transaction looks unusual — with a plain-language explanation and a one-tap dispute option.

The pilot was run across **two segments**:
- **Group A (Control):** Standard fraud alerts — generic SMS notification only
- **Group B (AI Pilot):** Smart Fraud Alert — personalized, contextual, in-app alert with dispute shortcut

Leadership has asked you to **review the pilot metrics and make a launch recommendation** for the next planning review.

Your goal: decide whether to **launch now, pilot further, or do not proceed**."""),

md("""## 3. Activity

### Step 1 — Review Pilot Metrics

Run the cell below to load the pilot results. Review the data carefully before performing any calculations."""),

code("""import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Synthetic Pilot Dataset: Smart Fraud Alert Feature
pilot_summary = pd.DataFrame({
    'Metric': [
        'Pilot participants',
        'Avg transactions monitored / user / month',
        'True fraud alerts triggered',
        'False positive alerts (not fraud)',
        'Alert open rate',
        'One-tap dispute submissions',
        'Dispute resolution time (avg)',
        'Customer-confirmed fraud caught (%)',
        'Cardholder CSAT score (post-alert)',
        'Cardholders who disabled alerts',
        'Fraud losses averted (estimated)'
    ],
    'Group A — Control': [
        '12,400', '38', '284', '611', '41%',
        'N/A (not available)', '9.2 days', '68%',
        '3.2 / 5.0', '3%', '$1.1M'
    ],
    'Group B — AI Pilot': [
        '11,800', '38', '291', '473', '67%',
        '38% of alerted users', '3.8 days', '81%',
        '4.1 / 5.0', '9%', '$1.7M'
    ]
})

print("=" * 65)
print("  Smart Fraud Alert — 90-Day Pilot Results Summary")
print("=" * 65)
display(pilot_summary)"""),

md("""### Step 2 — Run the Numbers

Run the calculations below to quantify the impact of the AI feature before forming your recommendation."""),

code("""# Key Calculations

fp_control  = 611 / (284 + 611)
fp_pilot    = 473 / (291 + 473)
fp_improve  = (fp_control - fp_pilot) / fp_control * 100

res_ctrl    = 9.2
res_pilot   = 3.8
res_improve = (res_ctrl - res_pilot) / res_ctrl * 100

open_lift   = 67 - 41
loss_uplift = (1.7 - 1.1) / 1.1 * 100

print("=" * 55)
print("  KEY PERFORMANCE COMPARISON: AI Pilot vs. Control")
print("=" * 55)

print(f"\\n  False Positive Rate")
print(f"     Control:  {fp_control:.1%}")
print(f"     AI Pilot: {fp_pilot:.1%}")
print(f"     Improvement: {fp_improve:.1f}% fewer false positives")

print(f"\\n  Dispute Resolution Time")
print(f"     Control:  {res_ctrl} days")
print(f"     AI Pilot: {res_pilot} days")
print(f"     Improvement: {res_improve:.1f}% faster resolution")

print(f"\\n  Alert Open Rate")
print(f"     Control:  41%   |   AI Pilot: 67%")
print(f"     Lift: +{open_lift} percentage points")

print(f"\\n  Estimated Fraud Losses Averted")
print(f"     Control: $1.1M  |  AI Pilot: $1.7M")
print(f"     Uplift: +{loss_uplift:.1f}%")

print(f"\\n  Customer Satisfaction (CSAT)")
print(f"     Control: 3.2 / 5.0   |   AI Pilot: 4.1 / 5.0")
print(f"     Improvement: +0.9 points")

print(f"\\n  CAUTION: 9% of AI Pilot users disabled alerts (vs. 3% Control)")
print(f"  This signal requires investigation before full rollout.")"""),

md("""### Step 3 — Visualize the Key Metrics

Run the chart below to see the performance comparison visually."""),

code("""fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle('Smart Fraud Alert — Pilot vs. Control Performance',
             fontsize=14, fontweight='bold')

groups = ['Control\\n(Standard)', 'AI Pilot\\n(Smart Alert)']

# CSAT
csat = [3.2, 4.1]
axes[0, 0].bar(groups, csat, color=['#a8c4e0', '#003087'], edgecolor='white', width=0.5)
axes[0, 0].set_title('Customer Satisfaction (CSAT)', fontweight='bold')
axes[0, 0].set_ylabel('Score (out of 5)')
axes[0, 0].set_ylim(0, 5)
axes[0, 0].axhline(y=4.0, color='gray', linestyle='--', alpha=0.5, label='4.0 target')
for i, v in enumerate(csat):
    axes[0, 0].text(i, v + 0.08, str(v), ha='center', fontweight='bold')
axes[0, 0].legend(fontsize=8)

# Alert Open Rate
open_rate = [41, 67]
axes[0, 1].bar(groups, open_rate, color=['#a8c4e0', '#003087'], edgecolor='white', width=0.5)
axes[0, 1].set_title('Alert Open Rate (%)', fontweight='bold')
axes[0, 1].set_ylabel('Open Rate (%)')
axes[0, 1].set_ylim(0, 85)
for i, v in enumerate(open_rate):
    axes[0, 1].text(i, v + 1.5, f'{v}%', ha='center', fontweight='bold')

# Dispute Resolution
resolution = [9.2, 3.8]
axes[1, 0].bar(groups, resolution, color=['#e05c7a', '#c8102e'], edgecolor='white', width=0.5)
axes[1, 0].set_title('Avg Dispute Resolution Time (days)', fontweight='bold')
axes[1, 0].set_ylabel('Days (lower is better)')
axes[1, 0].set_ylim(0, 12)
for i, v in enumerate(resolution):
    axes[1, 0].text(i, v + 0.2, f'{v}d', ha='center', fontweight='bold')

# Users who Disabled Alerts
disabled = [3, 9]
axes[1, 1].bar(groups, disabled, color=['#a8c4e0', '#f0a500'], edgecolor='white', width=0.5)
axes[1, 1].set_title('⚠️  Users Who Disabled Alerts (%)', fontweight='bold')
axes[1, 1].set_ylabel('% of Group')
axes[1, 1].set_ylim(0, 15)
for i, v in enumerate(disabled):
    axes[1, 1].text(i, v + 0.3, f'{v}%', ha='center', fontweight='bold')

plt.tight_layout()
plt.show()
print("Note: Lower is better for Resolution Time. Yellow bar = concern signal to investigate.")"""),

md("""### Step 4 — Make Your Launch Recommendation

Based on the pilot data, complete the recommendation worksheet below.

**Choose one:**
- 🟢 **Launch Now** — Full rollout across the product
- 🟡 **Pilot Further** — Expand or extend the pilot with modifications
- 🔴 **Do Not Proceed Yet** — Return to the drawing board"""),

code("""# Launch Recommendation Framework

recommendation = pd.DataFrame({
    'Evaluation Area': [
        'Evidence of Customer Value',
        'KPI Performance',
        'Key Concern / Risk Signal',
        'Data Quality Dependency',
        'Governance / Compliance Note',
        'My Recommendation'
    ],
    'Your Assessment': [
        '[ What does the data tell you about customer value? ]',
        '[ Which KPIs improved? Were targets met? ]',
        '[ What is the 9% opt-out rate telling you? ]',
        '[ What data quality issues could affect this feature? ]',
        '[ Any risk, legal, or privacy considerations? ]',
        '[ Launch Now / Pilot Further / Do Not Proceed ]'
    ]
})

print("LAUNCH RECOMMENDATION WORKSHEET")
print("-" * 60)
display(recommendation)
print()
print("Fill in the 'Your Assessment' column, then share your recommendation with the class.")"""),

md("""### Step 5 — What Would You Need to Know?

No pilot is complete. Think about what additional signals you'd want **before committing to a full launch**:

1. **Why are 9% of AI Pilot users disabling alerts?** What follow-up research would you do?
2. **Are the improvements uniform across customer segments** (age, geography, spend level)? What segments might be harmed?
3. **How was the model trained?** Is there a risk of bias in which transactions get flagged?
4. **What is the cost per alert?** Does the $1.7M in fraud averted justify the infrastructure cost?
5. **What happens when the model is wrong?** What is the customer experience for a false fraud freeze?"""),

md("""---

## 4. Reflection & Discussion

**1. Metrics can mislead**
Most metrics improved — but the opt-out rate tripled. Does one bad signal outweigh many good ones? How do you decide which metric to weight most heavily?

**2. Defining success before the pilot**
Should there have been a pre-defined success threshold for each KPI before the pilot began? How would that have changed the conversation?

**3. The right comparison**
Is comparing AI Pilot to a static control group the right methodology? What are the weaknesses of this approach?

**4. AI-specific failure modes**
AI features can fail in ways traditional features don't — drift, bias, unexpected edge cases. What monitoring would you want in place after launch?

---"""),

md("""## 5. Key Takeaway

> **Evaluating an AI feature requires the same discipline as evaluating any feature — plus awareness of AI-specific risks.**

Senior PMs evaluating AI features should:

1. **Define success metrics before the pilot begins** — not after you see the results
2. **Watch for divergent signals** — when most metrics improve but one gets worse, dig deeper
3. **Ask about equity** — does the AI perform equally well for all customer segments?
4. **Build in monitoring** — AI models drift; what was true at launch may not be true in 6 months
5. **Stay close to the customer** — qualitative signals (why are users opting out?) matter as much as quantitative ones

---

**Next Lab →** Lab 4: AI Product Proposal Workshop — Put everything together in a structured AI product proposal."""),
]

save("Lab3_AI_Feature_Evaluation.ipynb", lab3)

# ============================================================
# LAB 4 — AI Product Proposal Mini Workshop
# ============================================================
lab4 = [
md("""# 🧪 Lab 4 — AI Product Proposal Mini Workshop
**AI for Product Managers | Visa Rotational APM Program**

---

⏱️ **Estimated Time:** 20–25 minutes
👥 **Format:** Individual drafting (12 min) → paired review (5 min) → group share-out (8 min)

---"""),

md("""## 1. Introduction

This is the capstone lab for the program. You'll pull together everything from Labs 1–3 to produce a **1-page AI Product Proposal** — the kind of document a PM would bring to a leadership review or an AI investment committee.

In this lab, you will:
- Select a real-world-inspired product opportunity in the payments space
- Apply the structured proposal template to define your AI feature end-to-end
- Think through success metrics, governance risks, and a minimal pilot design
- Present or share your proposal with another participant for feedback

> **Key mindset:** An AI product proposal is not a technology pitch — it's a **business case for a customer outcome**. The AI is the means, not the end."""),

md("""## 2. Scenario

You have been asked to present a **short AI product proposal** at Visa's next Quarterly Product Review. The CPO has asked each PM team to identify one AI-enabled enhancement that could create meaningful value in the next 6–12 months.

**Your proposal must:**
- Be grounded in a real customer or merchant pain point
- Propose a specific AI capability (not just "use AI")
- Define how you would measure success
- Acknowledge the key risks and governance considerations
- Describe the smallest possible pilot you could run to validate the idea

**Choose one of the following product areas:**

| # | Product Area | Business Context |
|---|--------------|------------------|
| A | Fraud & Disputes | Reduce false positives and resolution time for premium cardholders |
| B | Merchant Onboarding | Use AI to streamline KYC verification and reduce onboarding drop-off |
| C | Personalized Rewards | Recommend relevant offers at the right moment in the spending journey |
| D | Checkout Experience | Reduce friction at payment for small merchants in emerging markets |
| E | B2B Payments | Intelligent cash flow forecasting for small business owners |

*Or propose your own area — check with your instructor.*"""),

md("""## 3. Activity

### Step 1 — Read the Example Proposal

Review the worked example below. It follows the same structure you will use. Note how it avoids technical jargon, focuses on business value, and is specific about metrics and risk."""),

code("""import pandas as pd

# Worked Example: AI Product Proposal
example = {
    'Feature Name': 'Smart Dispute Advisor',
    'Product Area': 'Fraud & Disputes',
    'Submitting PM': 'Example — Visa Consumer Payments Team',

    '1. Customer Problem': (
        "Cardholders who experience fraud spend an average of 12 days waiting for "
        "dispute resolution and receive little communication during that window. "
        "This creates anxiety, erodes trust, and drives calls to support. CSAT for "
        "dispute resolution is 2.1/5.0 — the lowest of any product area."
    ),
    '2. Proposed AI Capability': (
        "An AI-driven dispute triage and status system that: (a) automatically classifies "
        "dispute cases by type and complexity using transaction history and merchant data, "
        "(b) auto-resolves low-risk, high-confidence cases without human review, and "
        "(c) sends cardholders proactive, personalized status updates via app notification."
    ),
    '3. Value to Users / Business': (
        "Customers: Faster resolution (target: 9.2 days to under 4 days), less uncertainty, "
        "higher trust. Business: ~30% reduction in manual ops hours (est. 480 hrs/week to "
        "~335 hrs/week), $2–3M annual savings in dispute handling costs, improved NPS in "
        "premium cardholder segment."
    ),
    '4. Success Metrics (KPIs)': (
        "Primary: Avg dispute resolution time (target: under 4 days). "
        "Secondary: Dispute CSAT (target: above 3.8), auto-resolution rate (target: above 40% "
        "of eligible cases), support call volume related to disputes (target: -20%)."
    ),
    '5. Key Risks & Governance': (
        "(a) Model accuracy risk: Incorrect auto-resolution could wrongly deny a legitimate "
        "dispute. Mitigation: Human review of all auto-resolved cases in pilot; model confidence "
        "threshold above 95%. (b) Regulatory: Dispute resolution timelines are regulated "
        "(Reg E / card network rules). Legal review required. (c) Explainability: Customers "
        "have a right to understand why their dispute was resolved a certain way."
    ),
    '6. First Pilot Idea': (
        "90-day pilot with 10,000 US premium cardholders. Scope: auto-resolution only for "
        "'item not received' disputes under $150 at known merchants. Human review loop retained. "
        "Success gate: achieve above 3.8 CSAT and under 5 days resolution time at 90 days to "
        "proceed to broader rollout. Go/no-go decision owned by Head of Product and Risk."
    )
}

print("=" * 65)
print("  EXAMPLE AI PRODUCT PROPOSAL — For Reference Only")
print("=" * 65)
for section, content in example.items():
    print(f"\\n{'─' * 60}")
    print(f"  {section}")
    print(f"{'─' * 60}")
    print(f"  {content}")
print("\\n" + "=" * 65)"""),

md("""### Step 2 — Prompt Starters to Help You Draft

If you get stuck on any section, use these GenAI prompt starters in ChatGPT, Gemini, or Copilot.

---

**For defining the customer problem:**
```
You are a Senior PM at a payments company. Help me articulate the customer problem
statement for [product area]. The problem should be specific, measurable, and focused
on a real user pain — not a technology gap. Keep it to 3 sentences.
```

**For defining the AI capability:**
```
In plain business language (no jargon), explain how AI could be used to solve
[customer problem]. Describe the capability in 2–3 sentences that a non-technical
executive would understand. Focus on what the system does, not how it works technically.
```

**For defining success metrics:**
```
What are the best 2–3 KPIs to measure whether an AI feature that addresses [problem]
is actually working? Include one customer experience metric, one operational metric,
and one business/financial metric. Suggest realistic improvement targets.
```

**For identifying risks:**
```
What are the top 3 risks of launching an AI feature that [describes the AI capability]
in a regulated financial services context? For each risk, briefly describe a mitigation
approach. Keep the response business-focused, not technical.
```

**For designing a pilot:**
```
Help me design the smallest possible pilot to validate [AI feature idea]. Define:
user segment, scope constraints, timeline, and the success criteria that would allow
us to move forward with a full rollout. Keep it to 4–5 sentences.
```

---"""),

md("""### Step 3 — Complete Your AI Product Proposal

**Double-click this cell to edit it.** Fill in each section with your own content.
You have approximately **12 minutes** for this step.

---

# ✏️ MY AI PRODUCT PROPOSAL

---

**Feature Name:** `[ Give your feature a short, memorable name ]`

**Product Area:** `[ e.g., Fraud & Disputes / Merchant Onboarding / Rewards / Checkout / B2B ]`

**Your Name / Team:** `[ Optional ]`

---

### 1. Customer Problem

*What is the specific customer or merchant pain point this addresses? Be concrete. What is the current experience and why does it fall short? Include a metric if you can.*

> [ Write 2–4 sentences here ]

---

### 2. Proposed AI Capability

*What will the AI system do? Describe it in plain language a non-technical executive can understand. What does the user see or experience differently?*

> [ Write 2–4 sentences here ]

---

### 3. Value to Users and Business

*What outcome does this create for the customer? What is the business benefit (cost, revenue, efficiency, loyalty)? Include target numbers where possible.*

> [ Write 2–4 sentences here ]

---

### 4. Success Metrics (KPIs)

*How will you know if this is working? Define your primary metric and 1–2 secondary metrics. Include a target value for each.*

| Metric | Type | Current Baseline | Target |
|--------|------|-----------------|--------|
| [ Primary KPI ] | Customer / Ops / Financial | [ Baseline ] | [ Target ] |
| [ Secondary KPI 1 ] | Customer / Ops / Financial | [ Baseline ] | [ Target ] |
| [ Secondary KPI 2 ] | Customer / Ops / Financial | [ Baseline ] | [ Target ] |

---

### 5. Key Risks and Governance Considerations

*What could go wrong? How will you protect the customer and the business? Are there regulatory, privacy, or fairness concerns?*

| Risk | Likelihood | Mitigation |
|------|------------|------------|
| [ Risk 1 ] | H / M / L | [ How you'd address it ] |
| [ Risk 2 ] | H / M / L | [ How you'd address it ] |
| [ Risk 3 ] | H / M / L | [ How you'd address it ] |

---

### 6. First Pilot Idea

*What is the smallest, fastest way to validate this idea? Who would be in the pilot? What scope constraints would you put in place? What success threshold triggers a go/no-go decision?*

> [ Write 3–5 sentences here ]

---

### My Recommendation

**Urgency:** `[ Must have now / Strong candidate for next quarter / Worth investigating ]`

**One sentence summary:**

> [ Summarize why leadership should invest in this — in one sentence ]

---"""),

md("""### Step 4 — Peer Review (5 minutes)

Swap your proposal with one other participant and use the checklist below to give feedback.

**Reviewer Checklist:**

| # | Check | ✅ / ⚠️ | Comment |
|---|-------|---------|---------|
| 1 | Is the customer problem specific and measurable? | | |
| 2 | Is the AI capability described in plain language? | | |
| 3 | Are the KPIs specific with target values? | | |
| 4 | Are the risks real and honestly assessed? | | |
| 5 | Is the pilot scope narrow enough to actually test? | | |
| 6 | Would you personally fund this? Why or why not? | | |

> **One thing I'd push back on:** [ Write here ]

> **One thing I found compelling:** [ Write here ]"""),

md("""---

## 4. Reflection & Discussion

**1. Hardest section to fill in**
Which part of the proposal was the most difficult to write — and what does that tell you about what PMs need to know before proposing an AI feature?

**2. The governance test**
Could your proposal pass a review from Legal, Risk, and Privacy today? What would each team push back on?

**3. The minimal pilot principle**
Did your pilot feel truly minimal — or did you scope it too broadly? What's the risk of an overly ambitious pilot?

**4. PM ownership of AI features**
Who is accountable if this AI feature harms a customer? How does the PM structure accountability when engineers build the model, data scientists tune it, and legal approves the scope?

**5. What we didn't cover**
What aspects of AI product management do you feel least prepared for after this workshop? What would you want to go deeper on?

---"""),

md("""## 5. Key Takeaway

> **AI product management is product management — with higher stakes and fewer safety nets.**

The disciplines that make great PMs — customer empathy, rigorous problem definition, metric discipline, risk awareness — are exactly the disciplines needed to build great AI products.

**What changes with AI:**

| Traditional Product | AI-Enabled Product |
|---------------------|-------------------|
| Deterministic — same input, same output | Probabilistic — same input, different outputs |
| Bugs are visible and reproducible | Failures are subtle, statistical, and delayed |
| Launch once and maintain | Continuous monitoring and model retraining |
| Performance is measurable at launch | Performance can degrade silently over time |
| Risk is mostly known at design time | Risk surfaces in production with real data |

---

**The best AI PMs will be those who:**

1. **Start with the customer problem** — not the technology
2. **Define success before building** — metrics, thresholds, and red lines
3. **Build in governance from day one** — not as an afterthought
4. **Embrace the pilot mindset** — validate assumptions with the smallest possible test
5. **Stay curious and keep learning** — AI is moving fast; your edge is judgment, not just knowledge

---

## Congratulations — You've completed all 4 labs!

| Lab | Topic | Key Skill |
|-----|-------|-----------|
| Lab 1 | AI Opportunity Identification | Pattern recognition + prioritization |
| Lab 2 | Prompting for Product Ideation | Prompt quality + PM-as-editor |
| Lab 3 | AI Feature Evaluation | Metric interpretation + launch judgment |
| Lab 4 | AI Product Proposal Workshop | End-to-end AI product thinking |"""),
]

save("Lab4_AI_Product_Proposal_Workshop.ipynb", lab4)

print()
print("All notebooks written successfully.")
