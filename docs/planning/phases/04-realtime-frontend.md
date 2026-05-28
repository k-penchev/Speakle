# Phase 4: Realtime Frontend

## Goal

Build the live browser dashboard for the glove.

## Scope

- Create the main HTML template
- Create dashboard CSS
- Create JavaScript API client
- Render current gesture
- Render flex sensor bars
- Render probability bars
- Render MLP activation visualization
- Render recent prediction timeline
- Show connection status
- Connect to Server-Sent Events
- Fall back to polling

## Out of Scope

- Marketing pages
- Model training changes
- Firmware changes
- Server API redesign

## Owned Files

```text
web/templates/index.html
web/static/css/app.css
web/static/js/api.js
web/static/js/app.js
web/static/js/charts.js
web/static/js/mlp_view.js
```

## UI Areas

- Current gesture
- Idle state for `REST`
- Confidence
- Five flex bars
- Six probability bars
- MLP visualization
- Recent prediction timeline
- Connection indicator

## Frontend Rules

- Do not build a landing page
- Do not add explanatory feature text inside the app
- Use real server state
- Use real activations for the MLP view
- Keep layout stable on desktop and mobile
- Avoid text overlap
- Keep panels compact and readable
- Treat repeated `REST` values quietly

## State Contract

The frontend reads:

```text
connected
updated_at
raw_flex
normalized_flex
prediction
probabilities
activations
```

The frontend must handle:

- Missing model data
- Server unavailable
- SSE disconnect
- Polling fallback
- `REST` confidence display

## Validation

Start the server and open:

```text
GET /
```

Then post test samples to:

```text
POST /api/data
```

Confirm:

- Current gesture updates
- Flex bars update
- Probabilities update
- MLP view updates from activation data
- Timeline updates without noisy repeated idle entries
- SSE works
- Polling fallback works
- Mobile and desktop layouts remain usable

## Commit

Recommended commits:

```text
feat: add realtime glove dashboard
feat: add mlp activation visualization
```

## Exit Criteria

- The frontend clearly shows what the glove is doing in real time
- All visual areas reflect the same server state
- The app is useful with manual API test data before ESP32 integration
