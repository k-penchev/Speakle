(function () {
  function renderMlpView(root, state) {
    var input = Array.isArray(state.normalized_flex) ? state.normalized_flex : [];
    var hidden = firstLayer(state.activations);
    var probabilities = Array.isArray(state.probabilities) ? state.probabilities : [];

    root.innerHTML = [
      layerTemplate(input, "input"),
      layerTemplate(hidden, "hidden"),
      layerTemplate(probabilities, "output")
    ].join("");
  }

  function firstLayer(activations) {
    if (!Array.isArray(activations) || !Array.isArray(activations[0])) {
      return [];
    }
    return activations[0];
  }

  function layerTemplate(values, type) {
    if (!values.length) {
      return '<div class="mlp-layer"><div class="empty">No data</div></div>';
    }
    return '<div class="mlp-layer">' + values.map(function (value) {
      return '<div class="node ' + nodeClass(value, type) + '" title="' + formatValue(value) + '"></div>';
    }).join("") + "</div>";
  }

  function nodeClass(value, type) {
    var numeric = Number(value) || 0;
    if (type === "output") {
      return "output positive";
    }
    if (numeric > 0.08) {
      return "positive";
    }
    if (numeric < -0.08) {
      return "negative";
    }
    return "";
  }

  function formatValue(value) {
    return String(Math.round((Number(value) || 0) * 1000) / 1000);
  }

  window.SpeakleMlpView = {
    render: renderMlpView
  };
})();
