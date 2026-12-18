import csv, time
from agent.scenarios import SCENARIOS, run_scenario

rows = [run_scenario(*scenario) for scenario in SCENARIOS]
with open("scenario_results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader(); writer.writerows(rows)
print("Scenario                         Result  Steps  Tokens  Time(ms)")
for r in rows:
    print(f"{r['scenario'][:32]:32} {r['result']:6}  {r['steps']:5}  {r['tokens']:6}  {r['elapsed_ms']:8}")
print(f"\nPassed: {sum(r['result']=='PASS' for r in rows)}/{len(rows)}")
print("Saved scenario_results.csv")
