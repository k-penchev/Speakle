# Phase 7: Hardening and Release

## Goal

Polish the implementation, remove rough edges, and verify the project is maintainable.

## Scope

- Run all validation commands
- Add focused tests or smoke checks where useful
- Review error handling
- Review frontend empty states
- Review firmware config safety
- Check implementation code for comments
- Check credential handling
- Check docs against actual behavior
- Decide generated artifact policy

## Out of Scope

- New gesture classes
- IMU model input
- Large UI redesigns
- Major model experiments
- Legacy deletion before approval

## Review Areas

Dataset:

```text
No malformed rows
Label mapping preserved
No accidental header
```

Model:

```text
Deterministic training
Artifacts load
Predictions include activations
```

Server:

```text
Clear errors
Stable state shape
SSE works
Compatibility endpoints work
```

Frontend:

```text
No text overlap
Useful disconnected state
REST treated as idle
Visualization uses real data
```

Firmware:

```text
Credentials isolated
Payload names canonical
IMU excluded from payload
Flex order preserved
```

## Validation

Run every available project validation command.

Also check:

```text
No private credentials in examples
No implementation code comments
No stale README commands
No new files outside approved structure
```

## Commit

Recommended commits:

```text
fix: harden api payload validation
fix: improve disconnected frontend state
test: add project smoke checks
docs: align readme with verified workflow
```

## Exit Criteria

- The full workflow is reliable
- Documentation matches reality
- The project is ready for legacy cleanup
