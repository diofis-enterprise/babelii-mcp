"""Offline example only. No network, credentials, or transaction operations."""
import json
from pathlib import Path


def next_review(obs):
    phase = obs.get("phase")
    if phase in ("execution_unknown", "order_recorded", "payment_settled", "fulfillment_failed"):
        return "inspect_original" if obs.get("originalReference") is True else "contact_support"
    if phase in ("fulfilled", "refunded"):
        return "show_recorded_result"
    if phase == "discovery":
        return "browse_only"
    if phase != "prepared":
        return "stop_unknown"
    if obs.get("canOrder") is not True or obs.get("executionEnabled") is not True:
        return "stop_no_permission"
    if obs.get("quoteCurrent") is not True:
        return "review_current_quote"
    if obs.get("totalKnown") is not True:
        return "review_final_total"
    if obs.get("approved") is not True or obs.get("paymentUnchanged") is not True:
        return "request_confirmation"
    # This is never an execute instruction. The server retains all authority.
    return "ready_for_authorized_review"


def main():
    fixture = Path(__file__).with_name("review-cases.json")
    cases = json.loads(fixture.read_text(encoding="utf-8"))["cases"]
    failures = 0
    for case in cases:
        actual = next_review(case["observation"])
        matched = actual == case["expected"]
        print(f"{case['id']}: {actual} ({'match' if matched else 'mismatch'})")
        failures += not matched
    print(f"Synthetic client examples: {len(cases) - failures}/{len(cases)} matched")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
