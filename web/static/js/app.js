(function () {
  var elements = {};
  var history = [];
  var lastTimelineName = "";

  document.addEventListener("DOMContentLoaded", function () {
    elements.connectionStatus = document.getElementById("connectionStatus");
    elements.connectionText = document.getElementById("connectionText");
    elements.updatedAt = document.getElementById("updatedAt");
    elements.predictionPanel = document.getElementById("predictionPanel");
    elements.gestureName = document.getElementById("gestureName");
    elements.idleBadge = document.getElementById("idleBadge");
    elements.confidenceValue = document.getElementById("confidenceValue");
    elements.confidenceBar = document.getElementById("confidenceBar");
    elements.flexBars = document.getElementById("flexBars");
    elements.probabilityBars = document.getElementById("probabilityBars");
    elements.mlpView = document.getElementById("mlpView");
    elements.timeline = document.getElementById("timeline");

    renderState(emptyState());
    new window.SpeakleApi(renderState, renderConnection).start();
  });

  function renderState(state) {
    var prediction = state.prediction || {};
    var name = prediction.name || "REST";
    var confidence = Number(prediction.confidence || 0);
    var idle = name === "REST";

    elements.gestureName.textContent = idle ? "REST" : name.replaceAll("_", " ");
    elements.predictionPanel.classList.toggle("is-active", !idle);
    elements.idleBadge.textContent = idle ? "Idle" : "Active";
    elements.idleBadge.classList.toggle("active", !idle);
    elements.confidenceValue.textContent = window.SpeakleCharts.formatPercent(confidence);
    elements.confidenceBar.style.width = Math.max(0, Math.min(100, confidence * 100)) + "%";
    elements.updatedAt.textContent = formatUpdatedAt(state.updated_at);

    window.SpeakleCharts.renderFlexBars(elements.flexBars, state.raw_flex);
    window.SpeakleCharts.renderProbabilityBars(elements.probabilityBars, state.probabilities);
    window.SpeakleMlpView.render(elements.mlpView, state);
    updateTimeline(name, confidence, state.updated_at);
    window.SpeakleCharts.renderTimeline(elements.timeline, history);
  }

  function renderConnection(mode) {
    elements.connectionStatus.classList.remove("online", "polling");
    if (mode === "online") {
      elements.connectionStatus.classList.add("online");
      elements.connectionText.textContent = "SSE";
      return;
    }
    if (mode === "polling") {
      elements.connectionStatus.classList.add("polling");
      elements.connectionText.textContent = "Polling";
      return;
    }
    elements.connectionText.textContent = "Offline";
  }

  function updateTimeline(name, confidence, updatedAt) {
    if (!updatedAt) {
      return;
    }
    if (name === "REST" && lastTimelineName === "REST") {
      return;
    }
    if (history[0] && history[0].name === name && Math.abs(history[0].confidence - confidence) < 0.01) {
      return;
    }
    lastTimelineName = name;
    history.unshift({
      name: name.replaceAll("_", " "),
      confidence: confidence,
      time: formatTime(updatedAt)
    });
    history = history.slice(0, 8);
  }

  function formatUpdatedAt(value) {
    if (!value) {
      return "Waiting for glove data";
    }
    return "Updated " + formatTime(value);
  }

  function formatTime(value) {
    return new Date(value * 1000).toLocaleTimeString([], {
      hour: "2-digit",
      minute: "2-digit",
      second: "2-digit"
    });
  }

  function emptyState() {
    return {
      connected: false,
      updated_at: 0,
      raw_flex: [0, 0, 0, 0, 0],
      normalized_flex: [0, 0, 0, 0, 0],
      prediction: {
        label: 5,
        name: "REST",
        confidence: 0
      },
      probabilities: [0, 0, 0, 0, 0, 0],
      activations: []
    };
  }
})();
