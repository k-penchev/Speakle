(function () {
  var layerNames = ["Input", "Hidden", "Output"];
  var xPositions = [14, 50, 86];

  function renderMlpView(root, state) {
    var layers = [
      asNumbers(state.normalized_flex),
      asNumbers(firstLayer(state.activations)),
      asNumbers(state.probabilities)
    ];

    root.innerHTML = [
      '<div class="mlp-stage">',
      svgTemplate(layers),
      '<div class="mlp-layers">',
      layers.map(layerTemplate).join(""),
      "</div>",
      "</div>"
    ].join("");
  }

  function svgTemplate(layers) {
    var lines = [];
    for (var layerIndex = 0; layerIndex < layers.length - 1; layerIndex += 1) {
      var source = layers[layerIndex];
      var target = layers[layerIndex + 1];
      if (!source.length || !target.length) {
        continue;
      }
      var sourceIndexes = strongestIndexes(source, Math.min(4, source.length));
      var targetIndexes = strongestIndexes(target, Math.min(5, target.length));
      sourceIndexes.forEach(function (sourceIndex) {
        targetIndexes.forEach(function (targetIndex) {
          lines.push(connectionTemplate(
            xPositions[layerIndex],
            yPosition(sourceIndex, source.length),
            xPositions[layerIndex + 1],
            yPosition(targetIndex, target.length),
            connectionStrength(source[sourceIndex], target[targetIndex])
          ));
        });
      });
    }
    return '<svg class="mlp-links" viewBox="0 0 100 100" preserveAspectRatio="none">' + lines.join("") + "</svg>";
  }

  function layerTemplate(values, index) {
    var nodes = values.length ? values.map(nodeTemplate).join("") : '<div class="empty">No data</div>';
    return [
      '<div class="mlp-layer">',
      '<div class="mlp-label">' + layerNames[index] + '</div>',
      '<div class="mlp-nodes">',
      nodes,
      "</div>",
      "</div>"
    ].join("");
  }

  function nodeTemplate(value) {
    var numeric = Number(value) || 0;
    var strength = Math.min(1, Math.abs(numeric));
    var size = 12 + Math.round(strength * 12);
    var className = numeric < -0.05 ? "negative" : numeric > 0.05 ? "positive" : "quiet";
    return [
      '<div class="node-wrap">',
      '<div class="node ' + className + '" style="width: ' + size + 'px; height: ' + size + 'px; opacity: ' + (0.38 + strength * 0.62) + '" title="' + formatValue(numeric) + '"></div>',
      '<span>' + formatValue(numeric) + '</span>',
      "</div>"
    ].join("");
  }

  function connectionTemplate(x1, y1, x2, y2, strength) {
    return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" style="opacity: ' + (0.08 + strength * 0.38) + '; stroke-width: ' + (0.35 + strength * 1.45) + '"></line>';
  }

  function strongestIndexes(values, limit) {
    return values.map(function (value, index) {
      return { index: index, strength: Math.abs(Number(value) || 0) };
    }).sort(function (left, right) {
      return right.strength - left.strength;
    }).slice(0, limit).map(function (entry) {
      return entry.index;
    });
  }

  function connectionStrength(left, right) {
    return Math.min(1, (Math.abs(Number(left) || 0) + Math.abs(Number(right) || 0)) / 2);
  }

  function yPosition(index, length) {
    if (length <= 1) {
      return 50;
    }
    return 10 + index * (80 / (length - 1));
  }

  function firstLayer(activations) {
    if (!Array.isArray(activations) || !Array.isArray(activations[0])) {
      return [];
    }
    return activations[0];
  }

  function asNumbers(values) {
    if (!Array.isArray(values)) {
      return [];
    }
    return values.map(function (value) {
      return Number(value) || 0;
    });
  }

  function formatValue(value) {
    return String(Math.round((Number(value) || 0) * 100) / 100);
  }

  window.SpeakleMlpView = {
    render: renderMlpView
  };
})();
