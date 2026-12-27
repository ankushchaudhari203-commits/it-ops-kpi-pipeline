\# IT Operations KPI Pipeline



An automated project that turns messy IT support ticket exports into clean, trustworthy KPI charts using \*\*dbt\*\* and \*\*DuckDB\*\*—all running locally on a laptop with zero cloud setup.



\## Why I Built This

Teams often export support tickets from ServiceNow into separate spreadsheets and clean them by hand every week. Small mistakes (duplicate tickets, blank team names, impossible dates) easily slip into executive dashboards and cause arguments over whose numbers are right.



This project solves that by building one repeatable process that cleans data automatically, separates broken tickets instead of deleting them, and calculates KPIs in a single shared place.



\## How It Works (4 Simple Steps)

1\. \*\*Raw data (`raw\_incidents`):\*\* 1,004 synthetic ServiceNow-style tickets, including 4 intentional mistakes (a duplicate ID, a blank team, an invalid priority `P9`, and a ticket marked fixed before it was opened).

2\. \*\*Clean-up (`stg\_incidents`):\*\* Removes duplicates, fixes date formats, and labels blank assignment groups as `Unassigned`.

3\. \*\*KPI table (`mart\_sla\_performance`):\*\* Keeps only valid tickets and calculates three metrics in one place:

&#x20;  - \*\*Fix time (MTTR):\*\* Hours from opened to resolved.

&#x20;  - \*\*SLA miss:\*\* Whether fix time missed the priority target (P1: 4h, P2: 8h, P3: 24h, P4: 72h).

&#x20;  - \*\*First-touch resolution:\*\* Whether a ticket was solved without being reassigned.

4\. \*\*Exceptions list (`audit\_rejected\_incidents`):\*\* Pulls out broken tickets with a clear `rejection\_reason` so support admins can fix the root cause without breaking dashboards.



\## Built-In Quality Checks

After transforming the data, `dbt test` runs automatic checks to make sure:

\- No duplicate or blank ticket IDs remain.

\- Every priority is between `P1` and `P4`.

\- No ticket is marked resolved before it was opened.



\## Sample Output Charts

\[charts/mttr\_by\_priority.png]

\[charts/sla\_breach\_by\_priority.png]

\[charts/first\_touch\_by\_team.png]



\## How to Run Locally

```bash

python generate\_data.py        # Create synthetic ticket CSV

\# Load raw\_incidents.csv into it\_ops.duckdb, then:

cd it\_ops\_dbt

dbt run                        # Clean data, build KPIs, and sort bad rows

dbt test                       # Verify all data quality checks pass

dbt docs generate \&\& dbt docs serve  # View the visual data flow map



