# Phase 8: Legacy Cleanup

## Goal

Record the legacy cleanup decisions and keep obsolete materials from returning.

## Scope

- Keep legacy `implementation-phases/` removed
- Keep obsolete root `collect.ino` removed
- Decide whether generated model artifacts should be committed
- Ensure local private config files are ignored if version control is used
- Confirm no important information is lost

## Out of Scope

- New feature implementation
- Dataset changes
- Model redesign
- Firmware behavior changes

## Removed Legacy Files

```text
implementation-phases/
collect.ino
```

Do not recreate these. New firmware belongs under `arduino/`.

## Preservation Check

Confirm the new planning covers:

- Project structure
- Dataset and model
- Flask server API
- Realtime frontend
- ESP32 firmware
- Integration
- Hardening
- Commit discipline
- Role guidance

## Validation

Run:

```text
find docs/planning -type f | sort
```

Confirm:

- New planning files exist
- No references point users back to legacy planning as active guidance
- README and `AGENTS.md` point to `docs/planning/`
- Removed files remain obsolete

## Commit

Recommended commit:

```text
chore: remove legacy planning files
```

## Exit Criteria

- Only the new planning system remains active
- The repository no longer contains obsolete guidance that can mislead future work
