# TP3 - Streaming Video Webcam

## Description
Ce projet permet de streamer en temps reel la video d'une webcam d'un serveur vers un client via socket.

## Fonctionnement
- **server.py** : Capture la video de la webcam et l'envoie au client
- **client.py** : Reçoit et affiche le flux video

## Installation

### 1. Creer l'environnement conda
```bash
conda env create -f environment.yaml
conda activate tp3_video