import cv2
import socket
import pickle
import struct

# Créer un socket serveur
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(('localhost', 9999))
server_socket.listen(5)

print("Serveur démarré sur le port 9999...")
print("En attente de connexion...")

# Ouvrir la webcam
camera = cv2.VideoCapture(0)

while True:
    client_socket, addr = server_socket.accept()
    print(f"Connexion de {addr}")
    
    try:
        while True:
            # Lire une frame de la webcam
            ret, frame = camera.read()
            if not ret:
                break
            
            # Compresser la frame en JPEG
            ret, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
            
            # Envoyer la taille de la frame puis la frame
            data = pickle.dumps(buffer)
            message = struct.pack("Q", len(data)) + data
            client_socket.sendall(message)
            
    except Exception as e:
        print(f"Erreur: {e}")
        client_socket.close()

camera.release()
server_socket.close()