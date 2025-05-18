# Immagine di base: Python (scegli la versione adatta)
FROM python:3.13.2-slim-bookworm

# Aggiorna il sistema e installa utilità base
RUN apt-get update && apt-get install -y \
    curl \
    ffmpeg \
    build-essential

# Installa Node.js (scegli la versione adatta)
RUN curl -fsSL https://deb.nodesource.com/setup_22.x -o nodesource_setup.sh && bash nodesource_setup.sh \
    apt-get install -y nodejs

# Imposta la directory di lavoro
WORKDIR /app

# Copia i file delle dipendenze Python
COPY backend/requirements.txt .

# Installa le dipendenze Python
RUN pip install --no-cache-dir -r requirements.txt

# Copia i file delle dipendenze Node.js
# COPY frontend/package.json frontend/package-lock.json* ./
COPY backend/tiktok_uploader/tiktok-signature/package.json backend/tiktok_uploader/tiktok-signature/package-lock.json* ./

# Installa le dipendenze Node.js
# RUN npm install

# Copia tutto il progetto nella directory di lavoro
COPY . .

# Comando di avvio (da personalizzare in base al tuo progetto)
CMD ["sh", "-c", "python backend/main.py"]