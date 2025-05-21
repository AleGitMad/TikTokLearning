#!/bin/bash

# Avvia backend
cd /app/backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 5000 &
BACKEND_PID=$!

# Avvia frontend
cd /app/frontend && npm start &
FRONTEND_PID=$!

# Attendi che entrambi i processi terminino
wait $BACKEND_PID
wait $FRONTEND_PID
