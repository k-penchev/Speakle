# Phase 6: Integration Workflow

## Goal

Connect model, server, frontend, and firmware into one verified workflow.

## Scope

- Install dependencies
- Train model
- Start server
- Exercise API manually
- Open frontend
- Verify frontend updates from API data
- Connect ESP32 streaming firmware
- Verify collection firmware
- Document the real run commands

## Out of Scope

- Major new features
- Model architecture experiments
- UI redesigns
- Firmware hardware rewiring
- Legacy deletion

## Workflow

1. Install Python dependencies
2. Validate dataset
3. Train model
4. Start Flask server
5. Open frontend
6. POST manual live samples
7. Confirm prediction and visualization
8. Flash streaming firmware
9. Confirm server receives ESP32 data
10. Flash collection firmware if needed
11. Confirm collection endpoint appends data
12. Retrain after collection if requested

## Manual API Checks

Exercise:

```text
GET /api/state
POST /api/data
POST /api/collect
POST /api/retrain
```

Use representative samples for each label.

## Documentation Updates

Update:

```text
README.md
```

README must include:

- Dependency setup
- Dataset validation command
- Training command
- Server command
- Frontend URL
- Manual API examples
- Firmware config instructions
- Firmware upload notes

## Validation

Confirm:

- Fresh dependency install works
- Model training works
- Server starts after training
- Frontend loads through Flask
- API and compatibility endpoints work
- ESP32 payload shape matches server
- `REST` displays as idle
- README commands are accurate

## Commit

Recommended commits:

```text
docs: add end-to-end run instructions
test: verify integration workflow
fix: align integration contracts
```

## Exit Criteria

- A new user can run the full system from README instructions
- Manual test data and ESP32 data both update the frontend
- The implementation is ready for hardening
