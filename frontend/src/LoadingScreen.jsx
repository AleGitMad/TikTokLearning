import React, { useState, useEffect } from "react";

/* === CONFIGURAZIONE CRONOMETRIA === */
const TOTAL_TIME = 60;                       // secondi complessivi
const ANCHORS    = [0, 20, 40, 60, 80, 100]; // breakpoint percentuali
const SEGMENTS   = ANCHORS.length - 1;       // 5 segmenti
const SEGMENT_DURATION = TOTAL_TIME / SEGMENTS; // 12 s ciascuno
const LINEAR_TIME  = SEGMENT_DURATION - 1;   // 11 s lineari
const LINEAR_RATIO = 0.65;                   // porzione del range coperta in modo lineare

/* === COPY DINAMICO === */
const PHRASES = [
  "Generazione audio…",
  "Generazione sottotitoli…",
  "Montaggio video…",
  "Caricamento su Instagram",
];

/* === FUNZIONE DI MAPPING TEMPO → PROGRESS === */
function computeProgress(elapsed) {
  const segment = Math.min(
    Math.floor(elapsed / SEGMENT_DURATION),
    SEGMENTS - 1
  );

  const segElapsed = elapsed - segment * SEGMENT_DURATION;
  const start = ANCHORS[segment];
  const end   = ANCHORS[segment + 1];

  // Ultimo segmento (80 → 100) interamente lineare
  if (segment === SEGMENTS - 1) {
    const t = segElapsed / SEGMENT_DURATION; // [0, 1]
    return start + (end - start) * t;
  }

  // Tratto lineare (primi 11 s)
  if (segElapsed < LINEAR_TIME) {
    const linearRange = (end - start) * LINEAR_RATIO;      // es. 0 → 13 %
    const t = segElapsed / LINEAR_TIME;                    // [0, 1]
    return start + linearRange * t;
  }

  // Ultimo secondo: scatto secco al breakpoint successivo
  return end;
}

/* === COMPONENTE === */
function LoadingScreen({ onComplete }) {
  const [progress, setProgress] = useState(0);
  const [currentPhraseIndex, setCurrentPhraseIndex] = useState(0);
  const [showPhrase, setShowPhrase] = useState(true);
  const [mounted, setMounted] = useState(false);

  /* Animazione ingresso overlay */
  useEffect(() => {
    // Garantisce la transizione animata di ingresso
    requestAnimationFrame(() => {
      setMounted(true);
    });
  }, []);

  /* Animazione percentuale/progress bar */
  useEffect(() => {
    let rafId = null;
    const startTime = Date.now();

    const update = () => {
      const elapsed = (Date.now() - startTime) / 1000; // s
      const p = computeProgress(elapsed);
      setProgress(p);

      if (elapsed >= TOTAL_TIME) {
        setProgress(100);
        onComplete?.();
        return;
      }
      rafId = requestAnimationFrame(update);
    };

    update();
    return () => rafId && cancelAnimationFrame(rafId);
  }, [onComplete]);

  /* Rotazione frasi di stato ogni 12 s */
  useEffect(() => {
    setShowPhrase(true);

    const nextStep = () => {
      setShowPhrase(false);
      setTimeout(() => {
        setCurrentPhraseIndex((i) => Math.min(i + 1, PHRASES.length - 1));
        setShowPhrase(true);
      }, 1000); // fade di 1 s
    };

    if (currentPhraseIndex < PHRASES.length - 1) {
      const timeout = setTimeout(nextStep, SEGMENT_DURATION * 1000 - 1000);
      return () => clearTimeout(timeout);
    }
  }, [currentPhraseIndex]);

  /* Render */
  return (
    <div className={`loading-overlay scale-fade-overlay${mounted ? " entered" : ""}`}>
      <div className="dynamic-phrase-wrapper">
        <div className={`dynamic-phrase ${showPhrase ? "fade-in" : "fade-out"}`}>
          {PHRASES[currentPhraseIndex]}
        </div>
      </div>

      <div className="loader-container">
        <div className="loader-bar-bg">
          <div className="loader-bar-fg" style={{ transform: `scaleX(${progress / 100})` }} />
        </div>
        <div className="loader-percentage">{Math.round(progress)}%</div>
      </div>
    </div>
  );
}

export default LoadingScreen;



// import React, { useState, useEffect, useRef } from "react";
// import { MockWebSocket } from "./MockWebSocket"; // importa la classe mock

// const USE_MOCK = true;

// // Inserisci qui le frasi delle fasi (indicizzate con 'phase')
// const PHRASES = [
//   "Generazione audio...",
//   "Generazione sottotitoli...",
//   "Montaggio video...",
//   "Caricamento su TikTok...",
//   // Aggiungi eventuali altre frasi secondo la logica aziendale
// ];

// const WS_URL = "ws://localhost:5000/ws/progress/";

// function LoadingScreen({ sessionId, onComplete }) {
//   const [progress, setProgress] = useState(0);
//   const [phase, setPhase] = useState(0);
//   const [showPhrase, setShowPhrase] = useState(true);
//   const wsRef = useRef(null);

//   // useEffect(() => {
//   //   if (!sessionId) return;
//   //   const ws = new WebSocket(`${WS_URL}${sessionId}`);
//   //   wsRef.current = ws;

//   //   ws.onopen = () => {
//   //     // La connessione è stata aperta
//   //   };

//   //   ws.onmessage = (event) => {
//   //     try {
//   //       const data = JSON.parse(event.data);
//   //       if (typeof data.progress === "number") setProgress(data.progress);
//   //       if (typeof data.phase === "number") setPhase(data.phase);
//   //       if (data.progress >= 100 && typeof onComplete === "function") {
//   //         onComplete();
//   //       }
//   //     } catch (e) {
//   //       // Gestione errori parsing
//   //     }
//   //   };

//   //   ws.onerror = (err) => {
//   //     // Logging di eventuali errori di connessione
//   //   };

//   //   ws.onclose = () => {
//   //     // Connessione chiusa dal server
//   //   };

//   //   return () => {
//   //     ws.close();
//   //   };
//   // }, [sessionId, onComplete]);

//   useEffect(() => {
//     const ws = USE_MOCK
//       ? new MockWebSocket("mock://test")
//       : new WebSocket(`${WS_URL}${sessionId}`);
//     wsRef.current = ws;

//     ws.onopen = () => {};
//     ws.onmessage = (event) => {
//       // uguale a prima
//       const data = JSON.parse(event.data);
//       if (typeof data.progress === "number") setProgress(data.progress);
//       if (typeof data.phase === "number") setPhase(data.phase);
//       if (data.progress >= 100 && typeof onComplete === "function") {
//         onComplete();
//       }
//     };
//     ws.onerror = () => {};
//     ws.onclose = () => {};

//     return () => ws.close();
//   }, [sessionId, onComplete]);

//   // Gestione delle frasi con effetto fade-in/fade-out
//   useEffect(() => {
//     setShowPhrase(true);
//     const phraseTimeout = setTimeout(() => {
//       setShowPhrase(false);
//       setTimeout(() => {
//         setShowPhrase(true);
//       }, 1000); // Fade-in successivo
//     }, 18000); // Cambia frase ogni 18 secondi, puoi parametrizzare a piacere
//     return () => clearTimeout(phraseTimeout);
//   }, [phase]);

//   return (
//     <div className={`loading-overlay`}>
//       <div className="dynamic-phrase-wrapper">
//         <div
//           className={`dynamic-phrase ${showPhrase ? "fade-in-up" : "fade-out-up"}`}
//         >
//           {PHRASES[phase] || PHRASES[PHRASES.length - 1]}
//         </div>
//       </div>
//       <div className="loader-container">
//         <div className="loader-bar-bg">
//           <div
//             className="loader-bar-fg"
//             style={{ width: `${progress}%` }}
//           />
//         </div>
//         <div className="loader-percentage">{Math.round(progress)}%</div>
//       </div>
//     </div>
//   );
// }

// export default LoadingScreen;
