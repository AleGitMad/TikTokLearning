export class MockWebSocket {
    onopen = null;
    onmessage = null;
    onclose = null;
    onerror = null;
    readyState = 1;
  
    constructor(url) {
      this.url = url;
      setTimeout(() => {
        if (this.onopen) this.onopen();
        // Simula progressivi update
        let progress = 0;
        let phase = 0;
        this._interval = setInterval(() => {
          progress += 10;
          if (progress > 100) progress = 100;
          if (progress > 25 && phase === 0) phase = 1;
          if (progress > 50 && phase === 1) phase = 2;
          if (progress > 75 && phase === 2) phase = 3;
          if (this.onmessage)
            this.onmessage({
              data: JSON.stringify({ progress, phase }),
            });
          if (progress === 100) {
            clearInterval(this._interval);
            if (this.onclose) this.onclose();
          }
        }, 700);
      }, 500);
    }
    close() {
      this.readyState = 3;
      if (this.onclose) this.onclose();
      if (this._interval) clearInterval(this._interval);
    }
  }
  