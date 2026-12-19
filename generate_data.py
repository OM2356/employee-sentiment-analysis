"""Generate a synthetic employee-message dataset (stand-in for the assessment dataset).

Columns: date, from, subject, body
Run:  python generate_data.py
"""
import random
import pandas as pd

random.seed(42)
EMPLOYEES = [f"employee{i:02d}@company.com" for i in range(1, 13)]
POS = ["Great job on the launch, the team did fantastic work.",
       "I really enjoy working on this project, it is going wonderfully.",
       "Thank you all, excellent progress and I am happy with the results.",
       "Love the new process, it is efficient and helpful."]
NEG = ["I am frustrated with the constant delays, this is terrible.",
       "The workload is awful and I am unhappy with management.",
       "This project is a disaster and I hate the lack of support.",
       "Very disappointed, the deadlines are unfair and stressful."]
NEU = ["Please find the meeting agenda attached.",
       "The report is scheduled for Tuesday at 3 pm.",
       "Forwarding the document for your review.",
       "Reminder that the office is open on Monday."]

# per-employee trend: probability of negative messages rises/falls over time
profile = {e: random.choice(["stable", "declining", "improving", "unhappy"]) for e in EMPLOYEES}
months = pd.period_range("2023-01", "2023-12", freq="M")
rows = []
for e in EMPLOYEES:
    for i, m in enumerate(months):
        for _ in range(random.randint(6, 12)):
            p = profile[e]
            neg = {"stable": .2, "declining": .1 + .06 * i, "improving": .6 - .045 * i, "unhappy": .55}[p]
            pos = {"stable": .4, "declining": .5 - .035 * i, "improving": .15 + .03 * i, "unhappy": .1}[p]
            r = random.random()
            body = random.choice(NEG) if r < neg else random.choice(POS) if r < neg + pos else random.choice(NEU)
            day = random.randint(1, 28)
            rows.append({"date": pd.Timestamp(m.year, m.month, day), "from": e,
                         "subject": f"Update {m.strftime('%b %Y')}", "body": body})
df = pd.DataFrame(rows).sample(frac=1, random_state=1).reset_index(drop=True)
df.to_csv("data/employee_messages.csv", index=False)
print(f"Wrote data/employee_messages.csv with {len(df)} rows")
