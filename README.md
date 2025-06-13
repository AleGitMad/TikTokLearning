# EasyLearning
Impara quello che vuoi guardando un video di TikTok!

## Structure
Backend: FastAPI  
Message Queue: RabbitMQ <- (redis)  
Worker: Celery (fastapi)  
Reverse Proxy: Traefik (Caddy / Nginx)  
Frontend: React

### Fixes
* upload loading page
* backend/broker redis?
* SICUREZZAAAA
* cleanup dockers (remove unnecessary files for specific dockers)
* cleanup dependencies
* cleanup project folder (remove node_modules and unused files)
* rallenta video minecraft

## Roadmap

### TikTok
* autobackup docker images
* funzione di ricerca per richieste uguali
* alert su richieste pericolose con messaggio
* aggiornamento db con campo alert
* logo
* outro
* dividere query tra stem e non stem
	* stem con tanti esempi
	* non stem con immedesimazione del lettore

### App
* documento riassuntivo alla fine