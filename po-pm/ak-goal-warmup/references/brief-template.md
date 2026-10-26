# Brief templates

The warmup **never** starts the work. The user starts it in a new request, using the
brief below.

## Ready

```markdown
# Goal brief (from ak-goal-warmup)

## Outcome contract (LOCKED)
- Intended result: ...
- In scope: ...
- Out of scope: ...
- Acceptance signals: ...
- Constraints: ...
- Allowed substitutions: ...
- Decision owner: user

## Plan
- Path: <file path or "in chat">
- Contract traceability: present

## Preflight
- Blocking: none
- Can wait: <list or none>

## Scope guard (follow while doing the work)
At each phase boundary:
1. Compare the proposed deliverables with the locked contract.
2. On a real mismatch, pause for the user. Do not finish with less scope.
3. Do not weaken, skip or delete checks or tests to make them pass.
4. Pause for a human decision instead of inventing product choices.

## Start instruction (the user pastes this into a new chat)
Complete <intended result>.
Read first: <plan path>.
Follow the LOCKED outcome contract above.
Check after each phase: <acceptance signals>.
Apply the scope guard at each phase boundary.
Stop when done, or when a human decision is needed.
Do not add scope.
```

## Blocked

```markdown
# Goal warmup: Blocked

Open blockers (only):
1. <requirement>: status missing. Action: <exact user action>
2. ...

Resume: run ak-goal-warmup again after these are supplied.
Do not start the work until Ready.
```

## Decision required

```markdown
# Goal warmup: Decision required

## Trade-off
<what makes the locked outcome hard or impossible>

## Options
1. <option>: consequences ...
2. <option>: consequences ...
3. Abort the warmup

Reply with the option number. The contract is locked again if the outcome changes.
```
