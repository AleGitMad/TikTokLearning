import React, { useState, useRef } from 'react';
import './App.css';
import axios from 'axios';
import { PaperClipIcon, ArrowUpIcon, MicrophoneIcon, DocumentTextIcon } from '@heroicons/react/24/outline';
import MicrophoneRecorder from './MicrophoneRecorder';
import ShuttleAnimation from './ShuttleAnimation';
import LoadingScreen from "./LoadingScreen";
import { v4 as uuidv4 } from 'uuid';

function getSessionId() {
  let sessionId = localStorage.getItem('session_id');
  if (!sessionId) {
    sessionId = uuidv4();
    localStorage.setItem('session_id', sessionId);
  }
  return sessionId;
}

function App() {
  const [input, setInput] = useState('');
  const [selectedFiles, setSelectedFiles] = useState([]);
  const [showRecorder, setShowRecorder] = useState(false);
  const [showShuttle, setShowShuttle] = useState(false);
  const [showLoading, setShowLoading] = useState(false);
  const [showFinalMessage, setShowFinalMessage] = useState(false);


  const fileInputRef = useRef(null);
  const recorderRef = useRef(null);

  const handleSend = () => {
    if (!input && selectedFiles.length === 0) {
      // Eventuale feedback: nessun dato da inviare
      return;
    }
  
    const formData = new FormData();
    if (input) formData.append("prompt", input);
    formData.append("session_id", getSessionId());
    selectedFiles.forEach(file => {
      formData.append("files", file);
    });
  
    // TODO link url cloud run
    axios.post("http://128.140.102.77:5000/api/upload/", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    })
      .then(res => {
        console.log('Upload riuscito:', res.data);
        setInput('');
        setSelectedFiles([]);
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
    const files = Array.from(e.target.files);
    setSelectedFiles((prev) => [...prev, ...files]);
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

  return (
    <div className="app-container">
      <header className="header">doomlearning</header>

      <main className="main-content">
        <div className="input-area">
          <div className="prompt-label">Cosa studiamo oggi?</div>

          <div className="chat-input-wrapper">
            <input
              type="file"
              ref={fileInputRef}
              style={{ display: 'none' }}
              onChange={handleFileChange}
              multiple
            />

            <div className="chat-input-box" style={{ position: 'relative' }}>
            {selectedFiles.length > 0 && (
              <div className="file-preview-scroll-container">
                {selectedFiles.map((file, index) => (
                  <div key={index} className="file-preview-wrapper">
                    <div className="file-preview">
                      <button className="file-icon-button" disabled>
                        <DocumentTextIcon className="w-5 h-5" />
                      </button>
                      <div className="file-info">
                        <div className="file-name">{file.name}</div>
                        <div className="file-type">{file.type}</div>
                      </div>
                    </div>

                    <button
                      className="file-remove-badge"
                      onClick={() =>
                        setSelectedFiles((prev) => prev.filter((_, i) => i !== index))
                      }
                    >
                      ×
                    </button>
                  </div>

              

                    
             
                ))}
              </div>
            )}


              
              <textarea
                className="chat-textarea"
                rows={1}
                placeholder="Inserisci il tuo prompt"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onInput={(e) => {
                  e.target.style.height = 'auto';
                  e.target.style.height = `${e.target.scrollHeight}px`;
                }}
              />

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
                      <PaperClipIcon className="w-5 h-5" />
                    </button>
                    <div className="custom-tooltip">
                      <div className="tooltip-box">
                        <strong className="tooltip-title">Text extraction only.</strong><br />
                        <span className="tooltip-desc">Upload docs or images (Max 50, 100MB each)</span>
                      </div>
                      <div className="tooltip-arrow"></div>
                    </div>
                  </div>
                </div>

                {/* BOTTONI DX */}
                <div className="chat-buttons-dx">
                  <div className="tooltip-wrapper">
                    <button className="icon-button circle-button" onClick={handleMicrophoneClick}>
                      <MicrophoneIcon className="w-5 h-5" />
                    </button>
                    <div className="custom-tooltip">
                      <div className="tooltip-box">
                        <strong className="tooltip-title">Speak now.</strong><br />
                        <span className="tooltip-desc">Use your voice to enter text</span>
                      </div>
                      <div className="tooltip-arrow"></div>
                    </div>
                  </div>
                  <button
                    className="send-button"
                    onClick={handleSend}
                    title="Invia"
                    disabled={input.trim() === '' && selectedFiles.length === 0}
                  >
                    <ArrowUpIcon className="w-5 h-5" />
                  </button>

                </div>
              </div>
            </div>

            

          </div>


        </div>

      </main>
      {showShuttle && (
        <ShuttleAnimation
          onComplete={() => {
            setShowShuttle(false);
            setShowLoading(true); // mostra messaggio
          }}
        />
      )}

      {showLoading && (
        <LoadingScreen
          onComplete={() => {
            setShowLoading(false);
            setShowFinalMessage(true); // Al termine del loader, mostra la pagina finale
          }}
        />
      )}

      {showFinalMessage && (
        <div className="tiktok-message-wrapper">
          <div className="tiktok-message">
            <p className="message-text">
              Il tuo video è stato caricato sulla nostra pagina TikTok.<br />
              Dovresti vederlo tra pochi secondi!
            </p>
            <div className="button-row">
              <button className="rounded-button" onClick={() => window.location.reload()}>
                Nuovo prompt
              </button>
              <a className="rounded-button" href="https://tuo-link-app.it" target="_blank" rel="noopener noreferrer">
                Scarica l'app
              </a>
            </div>
          </div>
        </div>
      )}




    </div>
  );
}

export default App;
