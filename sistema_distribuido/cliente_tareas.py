import socket
import json
import time
import random

# Configuración del Cliente
HOST = '127.0.0.1'  # La dirección del servidor
PORT = 65432        # El puerto del servidor

"""
    Se conecta al servidor envía una tarea y recibe el resultado.
"""

def enviar_tarea(tipo_tarea, valores):
    tarea = {
        'tipo': tipo_tarea,
        'valores': valores
    }
    
    # Crear un socket TCP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
            
            # Enviar la tarea como JSON
            print(f"[CLIENTE] Enviando tarea: {tarea}")
            s.sendall(json.dumps(tarea).encode('utf-8'))
            
            # Recibir el resultado
            data = s.recv(1024)
            if data:
                resultado = json.loads(data.decode('utf-8'))
                print(f"[CLIENTE] Resultado recibido: {json.dumps(resultado, indent=2)}")
            else:
                print("[CLIENTE] No se recibió respuesta del servidor.")
                
        except ConnectionRefusedError:
            print(f"[ERROR] No se pudo conectar al servidor en {HOST}:{PORT}. ¿Está corriendo?")
        except Exception as e:
            print(f"[ERROR] Ocurrió un error: {e}")

if __name__ == "__main__":
    # Simular el envío de varias tareas secuenciales
    print("--- INICIANDO CLIENTE DE TAREAS ---")
    for i in range(5): # Enviamos 5 tareas
        num_valores = random.randint(2, 5)
        valores_aleatorios = [random.randint(1, 100) for _ in range(num_valores)]
        
        enviar_tarea('suma', valores_aleatorios)
        time.sleep(1) 
    print("--- CLIENTE FINALIZADO ---")