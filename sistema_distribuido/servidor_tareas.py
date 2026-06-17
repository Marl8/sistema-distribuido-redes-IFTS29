import socket
import json
import threading
from concurrent.futures import ThreadPoolExecutor
import time
import random

# Configuración del Servidor
HOST = '127.0.0.1'  # Localhost
PORT = 65432        # Puerto para escuchar tareas
MAX_WORKERS = 3     # Tamaño del pool de hilos (simulando 3 workers)

# Pool de Hilos para simular los Workers
worker_pool = ThreadPoolExecutor(max_workers=MAX_WORKERS)

"""
    Función que simula el trabajo de un Worker.
    Maneja la tarea y devuelve el resultado al cliente.
"""

def procesar_tarea(conn, addr, tarea_id, datos):
    print(f"[WORKER {threading.get_ident()}] Iniciando tarea {tarea_id} para {addr}...")
    
    # Simulamos el procesamiento de la tarea (tiempo variable)
    tiempo_proceso = random.uniform(1.0, 3.0)
    time.sleep(tiempo_proceso)
    
    # Simulamos una tarea
    if datos.get('tipo') == 'suma':
        resultado_valor = sum(datos.get('valores', []))
        status = 'COMPLETADO'
    else:
        resultado_valor = None
        status = 'ERROR (Tipo de tarea desconocido)'
    resultado = {
        'tarea_id': tarea_id,
        'status': status,
        'resultado': resultado_valor,
        'procesado_por_worker_hilo': threading.get_ident(),
        'tiempo_proceso_segundos': tiempo_proceso
    }   
    # Enviar resultado de vuelta al cliente
    try:
        conn.sendall(json.dumps(resultado).encode('utf-8'))
        print(f"[SERVIDOR] Resultado de tarea {tarea_id} enviado a {addr}.")
    except Exception as e:
        print(f"[ERROR] Error enviando resultado a {addr}: {e}")
    finally:
        conn.close()

        
"""
    Inicia el servidor de sockets y escucha conexiones.
"""        

def iniciar_servidor():    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVIDOR] Escuchando tareas en {HOST}:{PORT}...")        
        tarea_contador = 0
        
        while True:
            conn, addr = s.accept()
            tarea_contador += 1
            print(f"[SERVIDOR] Conexión recibida de {addr}. Tarea asignada ID: {tarea_contador}")
            
            # Recibir la tarea
            try:
                data = conn.recv(1024)
                if not data:
                    break
                tarea_datos = json.loads(data.decode('utf-8'))
                
                # Asignar la tarea al pool de workers - Actua como Load Balancer
                worker_pool.submit(procesar_tarea, conn, addr, tarea_contador, tarea_datos)               
            except Exception as e:
                print(f"[ERROR] Error procesando solicitud de {addr}: {e}")
                conn.close()

if __name__ == "__main__":
    iniciar_servidor()