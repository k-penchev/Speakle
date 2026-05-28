(function () {
  function SpeakleApi(onState, onConnection) {
    this.onState = onState;
    this.onConnection = onConnection;
    this.eventSource = null;
    this.pollTimer = null;
    this.mode = "offline";
  }

  SpeakleApi.prototype.start = function () {
    this.fetchState();
    this.openEvents();
  };

  SpeakleApi.prototype.openEvents = function () {
    if (!window.EventSource) {
      this.startPolling();
      return;
    }

    this.stopPolling();
    this.eventSource = new EventSource("/api/events");

    this.eventSource.onopen = function () {
      this.setMode("online");
    }.bind(this);

    this.eventSource.onmessage = function (event) {
      this.setMode("online");
      this.onState(JSON.parse(event.data));
    }.bind(this);

    this.eventSource.onerror = function () {
      this.closeEvents();
      this.startPolling();
    }.bind(this);
  };

  SpeakleApi.prototype.fetchState = function () {
    fetch("/api/state")
      .then(function (response) {
        if (!response.ok) {
          throw new Error("state unavailable");
        }
        return response.json();
      })
      .then(function (state) {
        this.onState(state);
        if (this.mode !== "online") {
          this.setMode("polling");
        }
      }.bind(this))
      .catch(function () {
        this.setMode("offline");
      }.bind(this));
  };

  SpeakleApi.prototype.startPolling = function () {
    this.setMode("polling");
    if (this.pollTimer) {
      return;
    }
    this.fetchState();
    this.pollTimer = window.setInterval(this.fetchState.bind(this), 1500);
  };

  SpeakleApi.prototype.stopPolling = function () {
    if (this.pollTimer) {
      window.clearInterval(this.pollTimer);
      this.pollTimer = null;
    }
  };

  SpeakleApi.prototype.closeEvents = function () {
    if (this.eventSource) {
      this.eventSource.close();
      this.eventSource = null;
    }
  };

  SpeakleApi.prototype.setMode = function (mode) {
    this.mode = mode;
    this.onConnection(mode);
  };

  window.SpeakleApi = SpeakleApi;
})();
