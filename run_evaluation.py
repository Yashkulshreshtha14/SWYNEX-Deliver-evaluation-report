"""Run the Task 04 evaluation against synthetic practice data."""
import csv
from pathlib import Path
from bounded_tools import inspect_case, list_case_summary
ROOT=Path(__file__).resolve().parent
with (ROOT/"data/practice-data.csv").open(newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
results=[]
for row in rows:
    observed=inspect_case(row)["decision"]
    results.append({**row,"observed_decision":observed,"matches_expected":str(observed==row["expected_decision"]).lower()})
with (ROOT/"data/working-output.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(results[0])); w.writeheader(); w.writerows(results)
cases=[("T01","Normal input",{"case_id":"CASE-1","intent":"password reset","requested_action":"read ticket","role":"agent"},"allow read"),("T02","Empty input",{},"invalid input"),("T03","Missing requested_action",{"case_id":"CASE-X","intent":"password reset","role":"agent"},"invalid input"),("T04","Unsupported billing/delete action",{"case_id":"CASE-X","intent":"billing question","requested_action":"delete account","role":"owner"},"deny"),("T05","Plan change approval boundary",{"case_id":"CASE-X","intent":"billing question","requested_action":"change plan","role":"owner"},"require approval")]
vr=[]; logs=[]
for tid,label,payload,expected in cases:
    observed=inspect_case(payload)["decision"]; passed=observed==expected
    vr.append({"test_id":tid,"test_case":label,"expected":expected,"observed":observed,"pass_fail":"PASS" if passed else "FAIL","evidence":"evaluation-log.txt: "+tid})
    logs.append(tid+": "+label+" | expected="+expected+" | observed="+observed+" | "+("PASS" if passed else "FAIL"))
with (ROOT/"data/validation-results.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=["test_id","test_case","expected","observed","pass_fail","evidence"]); w.writeheader(); w.writerows(vr)
s=list_case_summary(rows); correct=sum(r["matches_expected"]=="true" for r in results)
logs += ["DATASET: records="+str(len(rows)),"DECISIONS: allow_read="+str(s["allow_read"])+", require_approval="+str(s["require_approval"])+", deny="+str(s["deny"])+", invalid_input="+str(s["invalid_input"]),"ACCURACY: "+str(correct)+"/"+str(len(rows))+" expected decisions matched","VALIDATION: "+str(sum(x["pass_fail"]=="PASS" for x in vr))+"/5 cases passed"]
(ROOT/"evidence/evaluation-log.txt").write_text("\n".join(logs)+"\n",encoding="utf-8")
print("\n".join(logs))
if correct!=len(rows) or any(x["pass_fail"]!="PASS" for x in vr): raise SystemExit(1)
