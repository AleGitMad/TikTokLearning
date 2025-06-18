import React, { useState, useRef } from 'react';
import './App.css';
import axios from 'axios';
import { PaperClipIcon, ArrowUpIcon, MicrophoneIcon, DocumentTextIcon } from '@heroicons/react/24/outline';
import MicrophoneRecorder from './MicrophoneRecorder';
import ShuttleAnimation from './ShuttleAnimation';
import LoadingScreen from "./LoadingScreen";
import logo from './logo.svg';
import './TermsConditions.css'; 
import './PrivacyPolicy.css';
import { v4 as uuidv4 } from 'uuid';


function generateSessionId() {
  return uuidv4();
}

function App() {
  // Stato locale per il session_id. Si rigenera SOLO quando richiesto
  const [sessionId, setSessionId] = useState(generateSessionId());

  const MAX_FILE_SIZE_MB = 15;
  const MAX_FILE_SIZE = MAX_FILE_SIZE_MB * 1024 * 1024;

  const [input, setInput] = useState('');
  const [selectedFile, setSelectedFile] = useState(null);
  const [showRecorder, setShowRecorder] = useState(false);
  const [showShuttle, setShowShuttle] = useState(false);
  const [showLoading, setShowLoading] = useState(false);
  const [showFinalMessage, setShowFinalMessage] = useState(false);
  const [toastMessage, setToastMessage] = useState('');



  const fileInputRef = useRef(null);
  const recorderRef = useRef(null);

  const handleSend = () => {
    if (!input && !selectedFile) {
      // Eventuale feedback: nessun dato da inviare
      return;
    }
  
    const formData = new FormData();
    if (input) formData.append("prompt", input);
    formData.append("session_id", sessionId);
    if (selectedFile) {
      formData.append("file", selectedFile);
    }

    axios.post("https://api.easylearning.cloud/api/upload/", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    })
      .then(res => {
        setInput('');
        setSelectedFile(null);
        setShowShuttle(true);
        setTimeout(() => {
          const main = document.querySelector('.main-content');
          if (main) main.classList.add('implode');
        }, 90);
        // Mostra loader dopo la shuttle
        setTimeout(() => {
          setShowShuttle(false);
          setShowLoading(true);   // Attiva la pagina loader
        }, 3000); // adatta il delay se vuoi dopo l'animazione shuttle
      })
      .catch(err => { /* ... */ });
  };
  
  const showToast = (msg) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(''), 4000); // 4 secondi, modificabile
  };
  

  // const handleFileChange = (e) => {
  //   const files = Array.from(e.target.files);
  //   setSelectedFiles((prev) => [...prev, ...files]);
  
  //   files.forEach(file => {
  //     const formData = new FormData();
  //     formData.append('file', file);
  
  //     axios.post('http://localhost:5000/api/upload', formData)
  //       .then(res => {
  //         console.log('Upload riuscito:', res.data);
  //       })
  //       .catch(err => {
  //         console.error('Errore upload:', err);
  //       });
  //   });
  // };

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (!file) return;
  
    // Solo PDF
    if (file.type !== "application/pdf") {
      setSelectedFile(null);
      showToast("Sono ammessi solo file PDF.");
      return;
    }
  
    // Limite dimensione
    if (file.size > MAX_FILE_SIZE) {
      setSelectedFile(null);
      showToast("Il file supera il limite di 15 MB.");
      return;
    }
  
    setSelectedFile(file);
  };

  const handleAttachClick = () => {
    fileInputRef.current.click();
  };

  const handleMicrophoneClick = () => {
    setShowRecorder(true);
    setTimeout(() => {
      recorderRef.current?.startRecordingExternally();
    }, 0);
  };

  const handleNewPrompt = () => {
    setSessionId(generateSessionId());
    setInput('');
    setSelectedFile(null);
    setShowFinalMessage(false);
    setShowLoading(false);
    setShowShuttle(false);
    // Qui puoi anche resettare altri stati se necessario
  };

  return (
    <div className="app-container">
      <header className="header">
        <img src={logo} alt="Logo" className="header-logo" />
        <span className="header-title">EasyLearning</span>
      </header>      
      {toastMessage && (
        <div className="custom-toast">{toastMessage}</div>
      )}

      {showShuttle ? (
        <ShuttleAnimation
          onComplete={() => {
            setShowShuttle(false);
            setShowLoading(true); // mostra messaggio
          }}
        />
      ) : showLoading ? (
          <LoadingScreen
            onComplete={() => {
              setShowLoading(false);
              setShowFinalMessage(true); // Al termine del loader, mostra la pagina finale
            }}
          />
      ) : showFinalMessage ? (
        <div className="tiktok-message-wrapper">
          <div className="tiktok-message">
            <p className="message-text">
              Il tuo video è stato caricato sulla nostra pagina TikTok.<br />
              Dovresti vederlo tra pochi secondi, mentre aspetti scopri anche gli altri contenuti pubblicati!
            </p>
            <div className="button-row">
              <button className="rounded-button" onClick={handleNewPrompt}>
                Nuovo prompt
              </button>
              {/* <a className="rounded-button" href="https://tuo-link-app.it" target="_blank" rel="noopener noreferrer">
                Scarica l'app
              </a> */}
            </div>
          </div>
        </div>
      ) : (
      <main className="main-content">
        <div className="input-area">
          <div className="prompt-label">Cosa studiamo oggi?</div>

          <div className="chat-input-wrapper">
            <input
              type="file"
              ref={fileInputRef}
              style={{ display: 'none' }}
              onChange={handleFileChange}
              accept="application/pdf"
            />

            <div className="chat-input-box" style={{ position: 'relative' }}>
            {selectedFile && (
              <div className="file-preview-scroll-container">
                <div className="file-preview-wrapper">
                  <div className="file-preview">
                    <button className="file-icon-button" disabled>
                      <DocumentTextIcon className="w-5 h-5" />
                    </button>
                    <div className="file-info">            
                      <div className="file-name">{selectedFile.name}</div>
                      <div className="file-type">{selectedFile.type}</div>
                    </div>
                  </div>

                  <button
                    className="file-remove-badge"
                        onClick={() => setSelectedFile(null)}
                  >
                    ×
                  </button>
                </div>              
              </div>
            )}


              
              <textarea
                className="chat-textarea"
                rows={1}
                placeholder="Inserisci il tuo prompt"
                value={input}
                maxLength={200} // Limite nativo HTML
                onChange={(e) => setInput(e.target.value.slice(0, 200))}
                onInput={(e) => {
                  e.target.style.height = 'auto';
                  e.target.style.height = `${e.target.scrollHeight}px`;
                }}
              />
              {/* <div className="char-counter">{input.length}/200</div> */}


              {/* ✅ OVERLAY SOLO SUI BOTTONI */}
              <div
                className="chat-buttons-wrapper">
                {showRecorder && (
                  <div className="recorder-overlay">
                    <MicrophoneRecorder
                      ref={recorderRef}
                      onTranscript={(text) => {
                        if (text.trim()) {
                          setInput((prev) => (prev.trim() ? prev + " " + text : text));
                        }
                        setShowRecorder(false); // chiudi dopo il ✔️
                      }}
                      onCancel={() => setShowRecorder(false)} // chiudi dopo la ❌
                    />
                  </div>
                )}


                {/* BOTTONI SX */}
                <div className="chat-buttons-sx">
                  <div className="tooltip-wrapper">
                    <button className="icon-button circle-button" onClick={handleAttachClick}>
                      <PaperClipIcon className="h-5 w-5 text-black" />
                    </button>
                    <div className="custom-tooltip">
                      <div className="tooltip-box">
                        <strong className="tooltip-title">Text extraction only.</strong><br />
                        <span className="tooltip-desc">È possibile inviare un file PDF di dimensione massima pari a 15 MB.</span>
                      </div>
                      <div className="tooltip-arrow"></div>
                    </div>
                  </div>
                </div>

                {/* BOTTONI DX */}
                <div className="chat-buttons-dx">
                  <div className="tooltip-wrapper">
                    <button className="icon-button circle-button" onClick={handleMicrophoneClick}>
                      <MicrophoneIcon className="h-5 w-5 text-black stroke-current fill-current" />
                    </button>
                    <div className="custom-tooltip">
                      <div className="tooltip-box">
                        <strong className="tooltip-title">Speak now.</strong><br />
                        <span className="tooltip-desc">Utilizza la tua voce per inserire il testo.</span>
                      </div>
                      <div className="tooltip-arrow"></div>
                    </div>
                  </div>
                  <button
                    className="send-button"
                    onClick={handleSend}
                    title="Invia"
                    disabled={input.trim() === ''}
                    >
                    <ArrowUpIcon className="h-5 w-5 fill-white" style={{ color: '#ffffff', fill: '#ffffff' }} />


                  </button>

                </div>
              </div>
            </div>

            

          </div>


        </div>

      </main>
      // {showShuttle && (
      //   <ShuttleAnimation
      //     onComplete={() => {
      //       setShowShuttle(false);
      //       setShowLoading(true); // mostra messaggio
      //     }}
      //   />
      // )}

      // {showLoading && (
      //   <LoadingScreen
      //     onComplete={() => {
      //       setShowLoading(false);
      //       setShowFinalMessage(true); // Al termine del loader, mostra la pagina finale
      //     }}
      //   />
      // )}

      // {showFinalMessage && (
      //   <div className="tiktok-message-wrapper">
      //     <div className="tiktok-message">
      //       <p className="message-text">
      //         Il tuo video è stato caricato sulla nostra pagina TikTok.<br />
      //         Dovresti vederlo tra pochi secondi!
      //       </p>
      //       <div className="button-row">
      //         <button className="rounded-button" onClick={handleNewPrompt}>
      //           Nuovo prompt
      //         </button>
      //         <a className="rounded-button" href="https://tuo-link-app.it" target="_blank" rel="noopener noreferrer">
      //           Scarica l'app
      //         </a>
      //       </div>
      //     </div>
      //   </div>
      )}



      <footer className="footer">
        <div className="footer-scroll">
          <a href="/termsconditions" className="footer-link">Termini e condizioni</a>
          <a href="/privacypolicy" className="footer-link">Informativa sulla privacy</a>
          {/* <a href="/termsconditions" className="footer-link">Cookie policy</a> */}
        </div>
      </footer>
    </div>
    
  );
}

export default App;
