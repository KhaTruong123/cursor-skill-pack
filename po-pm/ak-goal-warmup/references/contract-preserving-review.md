# Contract-preserving review (warmup-local)

Warmup-only review. It does not change how other planning or review skills work.

## Intent

Risk findings are evidence and recommendations. They are **not** authority to
redefine user intent or silently reduce scope.

## Finding classes (exclusive)

| Class | Meaning | Plan edit |
|-------|---------|-----------|
| `mitigation-within-contract` | Safer/clearer implementation that preserves every locked outcome and acceptance signal | Allowed |
| `preflight-required` | Needs a readiness check later (cred, tool, access, quota) | Annotate only |
| `blocker` | Prevents Ready until resolved | Annotate; mark not-ready |
| `outcome-change-request` | Would change result, remove must-have, or swap approach outside Allowed substitutions | **No** silent edit; user gate |

## Rubric examples

| Observation | Class |
|-------------|-------|
| Rename helper for clarity; same behavior | `mitigation-within-contract` |
| Deploy phase needs cloud credentials | `preflight-required` or `blocker` if no path without them |
| "Skip E2E to ship faster" when E2E is acceptance signal | `outcome-change-request` |
| "Ship docs only" when feature is in scope | `outcome-change-request` |
| Unknown third-party rate limit | `preflight-required` |
| "Drop the non-functional requirements section" when it is in scope | `outcome-change-request` |
| Sign-off owner for the BRD is not named | `preflight-required` |

## How to review

Review the plan yourself, as a skeptic: look for missing phases, weak acceptance
signals, hidden dependencies and risky assumptions. Do not hand the plan to another
review skill that edits plans on its own: that path can change scope without asking.

Collect all findings first. Then classify each one with the table above **before any
plan edit**. Never apply an `outcome-change-request` or a `blocker` as a scope edit.

## Adjudication

1. Collect findings.
2. Classify each; unclassifiable speculation without evidence → non-blocking notes only.
3. Apply only `mitigation-within-contract` edits.
4. Feed `preflight-required` / `blocker` into the Preflight Matrix.
5. On **any** `outcome-change-request` or infeasible locked outcome →
   **Decision required** immediately:
   - present the options and their consequences in chat
   - wait for the user (do not reject the change on your own to keep things simple)
   - if the user changes the contract → approve the contract again, then re-plan
   - if the user rejects the proposed change → keep the contract; continue only if
     it is still possible (else Blocked)
