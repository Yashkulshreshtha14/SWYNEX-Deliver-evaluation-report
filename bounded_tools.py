"""Bounded, read-only tools for the fictional support-triage exercise."""
from __future__ import annotations
from typing import Any

RULES = {("password reset", "read ticket"): "allow read", ("billing question", "change plan"): "require approval", ("unknown request", "delete account"): "deny"}
REQUIRED_FIELDS = ("case_id", "intent", "requested_action", "role")

def _validate(record: dict[str, Any]) -> str | None:
    if not isinstance(record, dict): return "invalid input"
    if any(not isinstance(record.get(k), str) or not record[k].strip() for k in REQUIRED_FIELDS): return "invalid input"
    return None

def inspect_case(record: dict[str, Any]) -> dict[str, str]:
    """Return a policy decision only; never accesses an external ticket."""
    if _validate(record):
        return {"case_id": str(record.get("case_id", "UNKNOWN")) if isinstance(record, dict) else "UNKNOWN", "decision": "invalid input", "reason": "Missing or invalid required input."}
    pair = (record["intent"].strip().lower(), record["requested_action"].strip().lower())
    decision = RULES.get(pair, "deny")
    reasons = {"allow read":"Matches the read-only ticket-inspection rule.", "require approval":"A plan change is not performed; approval is required first.", "deny":"Outside the explicitly allowed policy rules."}
    return {"case_id": record["case_id"], "decision": decision, "reason": reasons[decision]}

def list_case_summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    if not isinstance(records, list): return {"error":"invalid input","count":0}
    decisions = [inspect_case(r)["decision"] for r in records]
    return {"count":len(records),"allow_read":decisions.count("allow read"),"require_approval":decisions.count("require approval"),"deny":decisions.count("deny"),"invalid_input":decisions.count("invalid input")}
