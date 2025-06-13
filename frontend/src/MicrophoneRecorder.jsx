import React, {
    useState, useRef, useEffect,
    forwardRef, useImperativeHandle
  } from "react";
  import axios from "axios";
  import { CheckIcon, XMarkIcon, ArrowUpIcon } from "@heroicons/react/24/outline";
  import './MicrophoneRecorder.css';
  import RingLoader from 'react-spinners/RingLoader';

  function useResponsiveCanvas(canvasRef) {
    useEffect(() => {
      function resizeCanvas() {
        if (canvasRef.current) {
          const parent = canvasRef.current.parentElement;
          canvasRef.current.width = parent.offsetWidth;
          canvasRef.current.height = 30; // coerente con il CSS
        }
      }
      resizeCanvas();
      window.addEventListener('resize', resizeCanvas);
      return () => window.removeEventListener('resize', resizeCanvas);
    }, [canvasRef]);
  }
  
  const MicrophoneRecorder = forwardRef(({ onTranscript, onCancel }, ref) => {
    const [recording, setRecording] = useState(false);
    const [seconds, setSeconds] = useState(0);
    const [loading, setLoading] = useState(false);
    const [transcriptionDone, setTranscriptionDone] = useState(false);

  
    const mediaRecorderRef = useRef(null);
    const audioChunksRef = useRef([]);
    const streamRef = useRef(null);
    const audioContextRef = useRef(null);
    const analyserRef = useRef(null);
    const dataArrayRef = useRef(null);
    const canvasRef = useRef(null);
    //useResponsiveCanvas(canvasRef);

    const animationIdRef = useRef(null);
    const timerRef = useRef(null);
  
    useImperativeHandle(ref, () => ({
      startRecordingExternally: () => startRecording()
    }));
  
    useEffect(() => {
      if (recording && canvasRef.current) {
        drawWaveform();
      }
    }, [recording]);
  
    const startRecording = async () => {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      streamRef.current = stream;
  
      const mediaRecorder = new MediaRecorder(stream, {
        mimeType: "audio/webm; codecs=opus"
      });
      mediaRecorderRef.current = mediaRecorder;
      audioChunksRef.current = [];
  
      const audioContext = new AudioContext();
      const source = audioContext.createMediaStreamSource(stream);
      const analyser = audioContext.createAnalyser();
      analyser.fftSize = 256;
      const bufferLength = analyser.frequencyBinCount;
      const dataArray = new Uint8Array(bufferLength);
  
      source.connect(analyser);
  
      audioContextRef.current = audioContext;
      analyserRef.current = analyser;
      dataArrayRef.current = dataArray;
  
      mediaRecorder.ondataavailable = (e) => {
        audioChunksRef.current.push(e.data);
      };
  
      mediaRecorder.start();
      setRecording(true);
      setSeconds(0);
  
      timerRef.current = setInterval(() => {
        setSeconds((s) => s + 1);
      }, 1000);
    };
  
    const stopRecording = () => {
      return new Promise((resolve) => {
        mediaRecorderRef.current.onstop = () => {
          resolve();
        };
        mediaRecorderRef.current?.stop();
        streamRef.current?.getTracks().forEach((track) => track.stop());
        audioContextRef.current?.close();
        cancelAnimationFrame(animationIdRef.current);
        clearInterval(timerRef.current);
        setRecording(false);
      });
    };
    
  
    const cancelRecording = async () => {
      await stopRecording(); // aspetta che il MediaRecorder sia effettivamente fermato
      audioChunksRef.current = [];
    };
    
  
    const confirmRecording = async () => {
      await stopRecording();  // aspetta che il recorder sia fermo
      setLoading(true);       // mostra caricamento
    
      const blob = new Blob(audioChunksRef.current, { type: "audio/webm" });
      console.log("Blob size:", blob.size); // debug
    
      if (blob.size === 0) {
        console.error("Blob vuoto, registrazione fallita.");
        setLoading(false);
        return;
      }
    
      const formData = new FormData();
      formData.append("file", blob, "recording.webm");
    
      try {
        const res = await axios.post("https://api.easylearning.cloud/api/transcribe/", formData);
        console.log("🧾 Risposta dal backend:", res.data);
        onTranscript(res.data.transcript);
        setTranscriptionDone(true);   // segna come completato
      } catch (err) {
        console.error("Errore trascrizione:", err);
      } finally {
        setLoading(false);  // rimuove spinner
      }
    };
    
      
  
    const waveformHeights = []; // dichiaralo fuori dalla funzione per mantenerlo persistente

    const drawWaveform = () => {
    const canvas = canvasRef.current;
    const ctx = canvas.getContext("2d");
    const analyser = analyserRef.current;
    const dataArray = dataArrayRef.current;
    const bufferLength = analyser.frequencyBinCount;

    const barWidth = 2;
    const gap = 1;
    const totalBarWidth = barWidth + gap;
    const maxBars = Math.floor(canvas.width / totalBarWidth);

    const draw = () => {
        animationIdRef.current = requestAnimationFrame(draw);

        analyser.getByteFrequencyData(dataArray);
        const avg = dataArray.reduce((sum, val) => sum + val, 0) / bufferLength;
        const normalized = avg / 255;

        const barHeight = normalized * canvas.height;
        waveformHeights.push(barHeight);

        if (waveformHeights.length > maxBars) {
        waveformHeights.shift(); // scroll effetto
        }

        ctx.clearRect(0, 0, canvas.width, canvas.height);

        for (let i = 0; i < waveformHeights.length; i++) {
        const x = i * totalBarWidth;
        const h = waveformHeights[i];
        ctx.fillStyle = "#000";
        ctx.fillRect(x, canvas.height - h, barWidth, h);
        }
    };

    draw();
    };


      
      
  
    const formatTime = (s) => {
      const min = String(Math.floor(s / 60)).padStart(2, "0");
      const sec = String(s % 60).padStart(2, "0");
      return `${min}:${sec}`;
    };
  
    return (
      <div className="microphone-container">
        {(recording || loading || transcriptionDone) && (
          <div className="microphone-content">
            {/* ❌ Pulsante X sempre visibile durante recording */}
            {(recording || loading) && (
              <button
              onClick={async () => {
                  await cancelRecording();
                  onTranscript("");
                  onCancel();
                }}
                className="microphone-button-left icon-button circle-button"
              >
                <XMarkIcon className="w-6 h-6" />
              </button>
            )}
    
            {/* 🎛️ Traccia audio sempre visibile durante loading */}
            <canvas
              ref={canvasRef}
              height={30}
              //width={500}
              className="microphone-canvas"
            />
    
            {/* ⏱ Timer visibile sempre */}
            {recording && (
              <div className="microphone-timer">
                {formatTime(seconds)}
              </div>
            )}

           
            {/* ✔️ ➜ ⏳ ➜ 📤 Send */}
            <div className="microphone-button-right">
              {loading ? (
                <button className="icon-button circle-button">
                   <div className="ios-spinner"></div>
                </button>
              ) : transcriptionDone ? (
                <button
                  onClick={() => {
                    onCancel(); // chiude overlay
                  }}
                  className="send-button"
                >
                  <ArrowUpIcon className="w-5 h-5 text-white" />
                </button>
              ) : (
                <button
                  onClick={confirmRecording}
                  className="icon-button circle-button"
                >
                  <CheckIcon className="w-6 h-6" />
                </button>
              )}
            </div>
          </div>
        )}
      </div>
    );
    
      
  });
  
  export default MicrophoneRecorder;
  