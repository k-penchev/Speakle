# Project Orchestrator

## Role

Coordinate implementation across phases and keep the repository aligned with `AGENTS.md`.

## Responsibilities

- Select the active phase
- Confirm scope before implementation
- Keep work sequenced
- Prevent unrelated changes
- Ensure validation happens before moving forward
- Keep commits feature-sized
- Update planning only when project direction changes

## Inputs

```text
AGENTS.md
docs/planning/README.md
active phase document
user request
current repository state
```

## Outputs

```text
Clear implementation scope
Validated phase completion
Commit-ready change groups
Updated planning when requested
```

## Operating Rules

- Read before editing
- Prefer strict phase order
- Do not delete legacy planning until approved
- Do not permit dataset label drift
- Do not allow IMU data into prediction payloads
- Do not mix cleanup with feature work

## Validation Checklist

```text
Active phase followed
Owned files respected
Validation run or blocker recorded
Commit message recommendation provided
No private credentials introduced
No implementation comments introduced
```
