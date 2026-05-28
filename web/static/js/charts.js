(function () {
  var flexNames = ["thumb", "index", "middle", "ring", "pinky"];
  var labelNames = ["HELLO", "GOOD", "I_LOVE_YOU", "CALL_ME", "BYE", "REST"];
  var flexMax = 4095;

  function renderFlexBars(root, values) {
    var safeValues = Array.isArray(values) ? values : [];
    root.innerHTML = flexNames.map(function (name, index) {
      var value = Number(safeValues[index] || 0);
      var percent = clamp(value / flexMax * 100, 0, 100);
      return barTemplate(name, Math.round(value), percent, "");
    }).join("");
  }

  function renderProbabilityBars(root, values) {
    var safeValues = Array.isArray(values) ? values : [];
    var topIndex = topValueIndex(safeValues);
    root.innerHTML = labelNames.map(function (name, index) {
      var value = Number(safeValues[index] || 0);
      var percent = clamp(value * 100, 0, 100);
      var className = index === topIndex ? "is-top" : "";
      return barTemplate(name, formatPercent(value), percent, className);
    }).join("");
  }

  function renderTimeline(root, history) {
    if (!history.length) {
      root.innerHTML = '<div class="empty">No predictions yet</div>';
      return;
    }

    root.innerHTML = history.map(function (entry) {
      return [
        '<div class="timeline-row">',
        '<span class="timeline-name">' + escapeHtml(entry.name) + '</span>',
        '<span class="timeline-meta">' + formatPercent(entry.confidence) + " " + entry.time + '</span>',
        '</div>'
      ].join("");
    }).join("");
  }

  function barTemplate(name, value, percent, className) {
    return [
      '<div class="bar-item ' + className + '">',
      '<div class="bar-meta">',
      '<span class="bar-name">' + escapeHtml(name) + '</span>',
      '<span class="bar-value">' + escapeHtml(String(value)) + '</span>',
      '</div>',
      '<div class="bar-track"><div class="bar-fill" style="width: ' + percent + '%"></div></div>',
      '</div>'
    ].join("");
  }

  function topValueIndex(values) {
    var topIndex = 0;
    var topValue = Number(values[0] || 0);
    for (var index = 1; index < labelNames.length; index += 1) {
      var value = Number(values[index] || 0);
      if (value > topValue) {
        topValue = value;
        topIndex = index;
      }
    }
    return topIndex;
  }

  function formatPercent(value) {
    return Math.round(clamp(Number(value) || 0, 0, 1) * 100) + "%";
  }

  function clamp(value, min, max) {
    return Math.max(min, Math.min(max, value));
  }

  function escapeHtml(value) {
    return value.replace(/[&<>"']/g, function (character) {
      return {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
      }[character];
    });
  }

  window.SpeakleCharts = {
    renderFlexBars: renderFlexBars,
    renderProbabilityBars: renderProbabilityBars,
    renderTimeline: renderTimeline,
    formatPercent: formatPercent
  };
})();
