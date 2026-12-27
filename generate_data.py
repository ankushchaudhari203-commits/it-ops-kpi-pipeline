import random
from datetime import datetime, timedelta
import pandas as pd

random.seed(42)
start = datetime(2026, 7, 1)
groups = ["Service Desk", "Network Ops", "IAM", "Cloud Infra", "Desktop Support"]
cats = ["Access", "Hardware", "Network", "Software", "Database"]
depts = ["Finance", "Engineering", "HR", "Sales", "Support"]
sla_map = {"P1": 4, "P2": 8, "P3": 24, "P4": 72}

rows = []
for i in range(1, 1001):
    opened = start + timedelta(hours=random.randint(0, 24 * 120))
    prio = random.choices(["P1", "P2", "P3", "P4"], weights=[5, 15, 45, 35])[0]
    state = random.choices(["Closed", "Resolved", "Open"], weights=[55, 30, 15])[0]
    hrs = round(random.expovariate(1 / (sla_map[prio] * 0.7)), 2)
    resolved = opened + timedelta(hours=hrs) if state != "Open" else None
    rows.append({
        "incident_id": f"INC{i:06d}",
        "opened_at": opened.isoformat(),
        "resolved_at": resolved.isoformat() if resolved else None,
        "priority": prio,
        "category": random.choice(cats),
        "assignment_group": random.choice(groups),
        "state": state,
        "sla_target_hours": sla_map[prio],
        "reassignment_count": random.choices([0, 1, 2, 3], weights=[60, 22, 12, 6])[0],
        "caller_department": random.choice(depts),
    })

# Intentional dirty data for dbt tests to catch
rows.append(rows[0].copy())
rows.append({**rows[1], "incident_id": "INC999001", "opened_at": "2026-09-10T10:00:00", "resolved_at": "2026-09-09T08:00:00"})
rows.append({**rows[2], "incident_id": "INC999002", "assignment_group": None, "state": "Closed"})
rows.append({**rows[3], "incident_id": "INC999003", "priority": "P9"})

pd.DataFrame(rows).to_csv("raw_incidents.csv", index=False)
print("Created raw_incidents.csv with", len(rows), "rows")
