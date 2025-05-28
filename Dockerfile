# Immagine di base: Python (scegli la versione adatta)
FROM python:3.13.2-slim-bookworm

# Aggiorna il sistema e installa utilità di base
RUN apt-get update && apt-get install -y \
    curl \
    ffmpeg \
    build-essential \
    gnupg \
    libnss3 \
    libnspr4 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libatspi2.0-0 \
    libxcomposite1 \
    libxdamage1 \
 && rm -rf /var/lib/apt/lists/*

# Installa Node.js 22
RUN curl -fsSL https://deb.nodesource.com/setup_22.x -o nodesource_setup.sh && \
    bash nodesource_setup.sh && \
    apt-get install -y nodejs && \
    rm -f nodesource_setup.sh && \
    rm -rf /var/lib/apt/lists/*

# Imposta la directory di lavoro
WORKDIR /app

# Installa le dipendenze Python
COPY backend/requirements.txt /app/backend/requirements.txt

WORKDIR /app/backend
RUN pip install --no-cache-dir -r requirements.txt

# Installa le dipendenze Node.js
COPY backend/tiktok_uploader/tiktok-signature/package*.json /app/backend/tiktok_uploader/tiktok-signature/
WORKDIR /app/backend/tiktok_uploader/tiktok-signature
RUN npm install

COPY frontend/package*.json /app/frontend/
WORKDIR /app/frontend
RUN npm install

# Esponi porta del frontend
EXPOSE 3000
EXPOSE 5000

WORKDIR /app

# Copia tutto il progetto nella directory di lavoro
COPY . .

COPY start.sh /app/start.sh
RUN chmod +x start.sh

# Comando di avvio (da personalizzare in base al tuo progetto)
CMD ["./start.sh"]
