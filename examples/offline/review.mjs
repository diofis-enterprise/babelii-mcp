// Offline example only. No network, credentials, or transaction operations.
import { readFileSync } from "node:fs";

export function nextReview(obs) {
  const { phase } = obs;
  if (["execution_unknown", "order_recorded", "payment_settled", "fulfillment_failed"].includes(phase)) {
    return obs.originalReference === true ? "inspect_original" : "contact_support";
  }
  if (["fulfilled", "refunded"].includes(phase)) return "show_recorded_result";
  if (phase === "discovery") return "browse_only";
  if (phase !== "prepared") return "stop_unknown";
  if (obs.canOrder !== true || obs.executionEnabled !== true) return "stop_no_permission";
  if (obs.quoteCurrent !== true) return "review_current_quote";
  if (obs.totalKnown !== true) return "review_final_total";
  if (obs.approved !== true || obs.paymentUnchanged !== true) return "request_confirmation";
  // This is never an execute instruction. The server retains all authority.
  return "ready_for_authorized_review";
}

const fixture = JSON.parse(readFileSync(new URL("./review-cases.json", import.meta.url), "utf8"));
let failures = 0;
for (const item of fixture.cases) {
  const actual = nextReview(item.observation);
  const matched = actual === item.expected;
  console.log(item.id + ": " + actual + (matched ? " (match)" : " (mismatch)"));
  if (!matched) failures += 1;
}
console.log("Synthetic client examples: " + (fixture.cases.length - failures) + "/" + fixture.cases.length + " matched");
process.exitCode = failures ? 1 : 0;
