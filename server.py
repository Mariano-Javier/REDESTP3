import socket
import threading
import json
import time

# Configuración de conexión al servidor local
HOST = '127.0.0.1'
PORT = 65432

def manejar_tarea(conexion_cliente, direccion):
    """
    Desempaqueta la solicitud del cliente, ejecuta la tarea simulando 
    un tiempo de procesamiento y devuelve un reporte con el timestamp.
    """
    try:
        datos_recibidos = conexion_cliente.recv(1024).decode('utf-8')
        if datos_recibidos:
            tarea = json.loads(datos_recibidos)
            nombre_tarea = tarea.get("nombre")
            tiempo_procesamiento = tarea.get("tiempo", 1)
            
            hilo_actual = threading.current_thread().name
            ip_cliente = direccion[0]
            print(f"[WORKER {hilo_actual}] Inicia: '{nombre_tarea}' (Demora estimada: {tiempo_procesamiento}s) (Origen: {ip_cliente})")
            
            # Se simula la carga de trabajo pesada del worker
            time.sleep(tiempo_procesamiento)
            
            resultado = {
                "estado": "Completado",
                "tarea_resuelta": nombre_tarea,
                "resuelto_por": hilo_actual,
                "tiempo_tomado": f"{tiempo_procesamiento} segundos",
                "timestamp": time.strftime("%H:%M:%S")
            }
            
            print(f"[WORKER {hilo_actual}] Finalizó: '{nombre_tarea}' a las {resultado['timestamp']}")
            conexion_cliente.sendall(json.dumps(resultado).encode('utf-8'))
            
    except Exception as e:
        print(f"[ERROR] {e}")
    finally:
        # Se cierra la conexión para liberar recursos del servidor
        conexion_cliente.close()

def iniciar_servidor():
    """
    Configura el socket principal y bloquea la ejecución esperando peticiones de los clientes de forma indefinida. 
    Delega cada nueva conexión entrante a un hilo independiente.
    """
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # SO_REUSEADDR permite reiniciar el script sin esperar a que el puerto se libere
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORT))
    servidor.listen()
    print(f"[SERVIDOR INICIADO] Pool de workers listo en {HOST}:{PORT}...")

    try:
        while True:
            conexion_cliente, direccion = servidor.accept()
            # Despliegue de concurrencia: un hilo nuevo por cada petición
            threading.Thread(target=manejar_tarea, args=(conexion_cliente, direccion)).start()
    except KeyboardInterrupt:
        print("\n[SERVIDOR] Apagando...")
    finally:
        servidor.close()

if __name__ == "__main__":
    iniciar_servidor()