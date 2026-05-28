# Phase 1: Foundation and Structure

## Goal

Create the strict project structure and root project files without implementing behavior.

## Scope

- Create the final directories
- Add root `README.md`
- Add `requirements.txt`
- Add placeholder package files only where imports require them
- Keep `dataset.csv` unchanged
- Keep `gestures.md` available
- Keep the cleaned root focused on current planning and source files

## Out of Scope

- Model training
- Flask route implementation
- Frontend behavior
- Firmware rewrite
- Dataset edits
- Legacy cleanup

## Owned Files

```text
README.md
requirements.txt
server/
server/routes/
server/services/
ml/
models/
web/templates/
web/static/css/
web/static/js/
arduino/glove_stream/
arduino/collect/
```

## Required Structure

```text
server/
  routes/
  services/
ml/
models/
web/
  templates/
  static/
    css/
    js/
arduino/
  glove_stream/
  collect/
```

## Rules

- Do not move `dataset.csv`
- Do not modify `dataset.csv`
- Do not create private `config.h` yet unless the user asks
- Do not implement behavior prematurely

## Validation

Run:

```text
find . -maxdepth 4 -type d | sort
```

Confirm:

- All target directories exist
- `dataset.csv` is unchanged
- `gestures.md` is unchanged
- `AGENTS.md` remains the source of truth

## Commit

Recommended commit:

```text
chore: establish project structure
```

## Exit Criteria

- Every planned subsystem has a destination folder
- Root remains readable
- Future phases can add files without reorganizing
