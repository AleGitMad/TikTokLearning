import React, { useState, useEffect, useRef } from "react";

const LOADING_TIME = 90; // secondi totali
const PHRASES = [
  "Analizziamo il tuo contenuto...",
  "Estraiamo i dati principali...",
  "Generiamo il riassunto ottimale...",
  "Applichiamo modelli avanzati...",
  "Prepariamo la risposta personalizzata..."
  // Aggiungi altre frasi se desideri
];

const PHRASE_DURATION = 20; // secondi ogni frase

function LoadingScreen({ onComplete }) {
  const [progress, setProgress] = useState(0);
  const [currentPhraseIndex, setCurrentPhraseIndex] = useState(0);
  const [showPhrase, setShowPhrase] = useState(true);

  // Progress Bar e completamento
  useEffect(() => {
    const startTime = Date.now();
    const interval = setInterval(() => {
      const elapsed = (Date.now() - startTime) / 1000;
      const perc = Math.min((elapsed / LOADING_TIME) * 100, 100);
      setProgress(perc);

      if (elapsed >= LOADING_TIME) {
        clearInterval(interval);
        onComplete?.();
      }
    }, 100);

    return () => clearInterval(interval);
  }, [onComplete]);

  // Gestione dinamica delle frasi con animazione fade-in/fade-out
  useEffect(() => {
    setShowPhrase(true); // Inizia visibile

    const phraseTimeout = setTimeout(() => {
      setShowPhrase(false); // Avvia fade-out
      setTimeout(() => {
        // Passa alla prossima frase dopo l'animazione
        setCurrentPhraseIndex((i) => (i + 1) % PHRASES.length);
        setShowPhrase(true); // Fade-in successivo
      }, 1000); // 1s per la dissolvenza
    }, PHRASE_DURATION * 1000);

    return () => clearTimeout(phraseTimeout);
  }, [currentPhraseIndex]);

  return (
    <div className="loading-overlay">
      <div className="dynamic-phrase-wrapper">
        <div
          className={`dynamic-phrase ${showPhrase ? "fade-in-up" : "fade-out-up"}`}
        >
          {PHRASES[currentPhraseIndex]}
        </div>
      </div>
      <div className="loader-container">
        <div className="loader-bar-bg">
          <div
            className="loader-bar-fg"
            style={{ width: `${progress}%` }}
          />
        </div>
        <div className="loader-percentage">{Math.round(progress)}%</div>
      </div>
    </div>
  );
}

export default LoadingScreen;
