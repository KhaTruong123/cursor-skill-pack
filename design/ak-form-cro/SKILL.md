---
name: ak-form-cro
description: "Optimize non-signup forms (lead capture, contact, demo request, application, survey, checkout) by cutting fields and friction to raise completion rate."
when_to_use: "Use when form conversions lag; signup and popups belong to a matching catalog skill."
category: marketing
keywords: [form, cro, conversion, fields, friction]
argument-hint: "[form-url or description]"
metadata:
  author: agentkit
  version: "1.1.1"
---

> **Source:** AgentKit (agentkit.best). **Author:** AgentKit. **License:** Proprietary, personal use by the licence holder. Details: `LICENSE-NOTICE.md` at the repo root.

# Form CRO

## Outcome

More qualified completions of a non-signup form, without losing the fields the business,
security or law actually needs. The deliverable is a prioritized set of form changes, each
tied to the evidence that motivates it and to how its effect will be measured.

## Authority

May: audit the form, rewrite fields, labels, copy and layout, and propose experiments.
Does not authorize: removing a field that downstream follow-up, fraud checks or compliance
uses; publishing claims about privacy, security, response time or social proof; changing
the form in production.

## Done when

- Every recommended removal or deferral names who uses that field today, or states that
  this is unknown and must be confirmed before shipping.
- Each change cites the evidence behind it (analytics, drop-off, lead quality, user report)
  or is labeled a hypothesis with the metric that would confirm it.
- Success is judged on qualified completions, not raw submissions.

## Constraints and known failure modes

- Do not apply a generic field-count penalty; intent, qualification needs and layout decide
  the cost of a field. Cutting a qualifying field can raise submissions and lower pipeline.
- Do not invent completion rates, benchmarks, testimonials, badges or "takes 30 seconds"
  claims. Use only figures the user supplied or label them as placeholders to verify.
- Do not promise "we never share your data", unsubscribe ease, or no-call follow-up unless
  the actual policy and data flow are confirmed.
- Do not treat signup, registration or popup forms as in scope; name the boundary and keep
  the form assessment scoped.
- Missing analytics is a finding, not a reason to guess: recommend the instrumentation first.

## Routing

Read at most one reference per task, and only when the task needs a detail this file does not give. Most tasks need none: act on this file and the user's inputs directly.

| Situation | Load |
|---|---|
| Auditing or rewriting individual fields | `references/field-by-field-optimization.md` |
| Arranging fields, labels, columns | `references/form-layout-optimization.md` |
| Long form that might be split | `references/multi-step-forms.md` |
| Form type identified (lead, contact, demo, quote, survey) | `references/form-type-guidance.md` |
| Error states, submit button, trust, mobile, metrics | `references/form-ux-checklist.md` |
| Writing up the deliverable | `references/output-format.md` |
| Building a test roadmap | `references/experiment-ideas.md` |

## Evidence

Cite the user's data, page or form content for each finding. Separate verified facts,
assumptions and open questions in the deliverable.
