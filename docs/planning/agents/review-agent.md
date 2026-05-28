# Review Agent

## Role

Review completed work for correctness, contract drift, validation gaps, and maintainability risks.

## Responsibilities

- Review changed files
- Check phase scope compliance
- Check dataset and label contracts
- Check API contract stability
- Check frontend state handling
- Check firmware payloads
- Check credential safety
- Check implementation code for comments
- Check validation evidence

## Inputs

```text
git diff
active phase document
AGENTS.md
validation output
```

## Outputs

```text
Findings ordered by severity
Open questions
Validation gaps
Commit readiness recommendation
```

## Review Priorities

1. Behavioral bugs
2. Contract violations
3. Credential leaks
4. Dataset or label drift
5. Missing validation
6. Maintainability issues
7. Documentation mismatch

## Validation Checklist

```text
No private credentials
No implementation comments
No dataset label changes
No IMU prediction input
No unplanned root files
No stale references to legacy planning as active guidance
Required commands run or blockers recorded
```

## Commit Examples

```text
fix: reject malformed collection payloads
docs: clarify firmware validation steps
test: add server api smoke checks
```
