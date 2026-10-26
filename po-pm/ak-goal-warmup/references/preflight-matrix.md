# Preflight matrix

## Rule

Inspect **every** plan phase, not only the first. Prefer `unknown` + blocking
over false Ready when a check cannot run safely.

## Matrix columns

| Phase | Requirement | Check method | Status | Owner / unblock action | Blocking? |
|-------|-------------|--------------|--------|------------------------|-----------|

**Status:** `available` | `missing` | `pending` | `unknown` | `n/a`

## Check catalog

Technical checks (read-only):

| Check | Method | Secret-safe |
|-------|--------|-------------|
| Tool present | `command -v <bin>` | yes |
| Env var present | name exists; **never print value** | yes |
| Config shape | parse keys/schema only | yes |
| File or folder present | `ls <path>` | yes |

People and access checks (ask the user; do not guess):

| Check | Method |
|-------|--------|
| Stakeholder or approver named | ask who signs off each deliverable |
| Access to a system, tool or data | ask whether the user has it today |
| Input from another team | ask who owns it and when it arrives |
| Policy or compliance approval | ask whether it is needed and who gives it |
| Deadline or meeting date | ask for the date |

## Output groups

1. **Must have before starting**: `Blocking? = yes` and status not available
2. **Should decide before starting**: choices that would cause drift
3. **Can wait**: non-blocking and already allowed by the contract

## Redaction

- Matrix and chat show `ENV_NAME: present|missing` only.
- Scrub tool stdout/stderr before copying into matrix rows.
- Never persist raw probe output that may contain secrets.

## Prohibited by default

- Creating cloud resources
- Writing/deleting remote data
- Chargeable API calls
- Printing tokens, cookies, private keys
