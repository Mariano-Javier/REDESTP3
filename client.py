import socket
import json
import threading

# Configuración de conexión al nodo servidor
HOST = '127.0.0.1'
PORT = 65432

def enviar_solicitud(nombre_tarea, tiempo_simulado):
    """
    Conecta al servidor, envía una tarea empaquetada en JSON 
    y espera de forma asíncrona la resolución del worker.
    """
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        cliente.connect((HOST, PORT))
        tarea = {
            "nombre": nombre_tarea,
            "tiempo": tiempo_simulado
        }
        
        # Se serializa y se envia la petición
        cliente.sendall(json.dumps(tarea).encode('utf-8'))
        
        # Bloquea la ejecución de este hilo hasta recibir respuesta
        datos_recibidos = cliente.recv(1024).decode('utf-8')
        if datos_recibidos:
            respuesta = json.loads(datos_recibidos)
            print(f"\n[RESPUESTA DEL SERVIDOR] Tarea '{respuesta['tarea_resuelta']}'")
            print(f" -> Resuelto por: {respuesta['resuelto_por']}")
            print(f" -> Tiempo de procesamiento: {respuesta['tiempo_tomado']}")
            print(f" -> Hora de finalización en Servidor: {respuesta['timestamp']}")
            
    except Exception as e:
        print(f"[ERROR CLIENTE] {e}")
    finally:
        cliente.close()

def iniciar_prueba_estres():
    """
    Dispara múltiples solicitudes simultáneas para comprobar que 
    el servidor no se bloquea y procesa en paralelo.
    """
    print("::: INICIANDO PRUEBA DE CONCURRENCIA :::")
    print("Disparando 3 solicitudes simultáneas de diferente peso...\n")
    
    # Se empaquetan las tareas en hilos del lado del cliente
    tarea1 = threading.Thread(target=enviar_solicitud, args=("1. Backup de Base de Datos", 6))
    tarea2 = threading.Thread(target=enviar_solicitud, args=("2. Generación de Reporte Mensual", 3))
    tarea3 = threading.Thread(target=enviar_solicitud, args=("3. Consulta de Turno Disponible", 1))
    
    # Se inician todas las peticiones al mismo tiempo
    tarea1.start()
    tarea2.start()
    tarea3.start()
    
    # Se usa join() para que el script principal no finalice hasta que lleguen las respuestas
    tarea1.join()
    tarea2.join()
    tarea3.join()
    
    print("\n::: PRUEBA FINALIZADA :::")

if __name__ == "__main__":
    iniciar_prueba_estres()