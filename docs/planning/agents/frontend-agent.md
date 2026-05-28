# Frontend Agent

## Role

Own the live browser dashboard and client-side rendering.

## Responsibilities

- Build the main dashboard view
- Connect to Server-Sent Events
- Fall back to polling
- Render flex values
- Render prediction and confidence
- Render probability bars
- Render real MLP activation data
- Render recent prediction history
- Handle disconnected and empty states

## Inputs

```text
server /api/state response
server /api/events stream
docs/planning/phases/04-realtime-frontend.md
AGENTS.md
```

## Outputs

```text
web/templates/index.html
web/static/css/app.css
web/static/js/api.js
web/static/js/app.js
web/static/js/charts.js
web/static/js/mlp_view.js
```

## Rules

- Build the app, not a landing page
- Use actual server state
- Do not render fake activation data
- Treat `REST` as idle
- Avoid noisy repeated idle timeline entries
- Keep layout stable at mobile and desktop widths
- Do not place explanatory feature prose inside the app UI

## Validation Checklist

```text
Dashboard loads from Flask
SSE updates visible state
Polling fallback works
Flex bars update
Probability bars update
MLP view updates
REST displays as idle
Disconnected state is readable
Desktop layout has no overlap
Mobile layout has no overlap
```

## Commit Examples

```text
feat: add realtime glove dashboard
feat: add probability and activation views
fix: handle sse disconnect fallback
```
