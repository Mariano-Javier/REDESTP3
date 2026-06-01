# PFO 3: Rediseño como Sistema Distribuido (Cliente-Servidor)

Este repositorio contiene la implementación práctica del PFO 3, donde se transforma un sistema tradicional en una arquitectura distribuida y concurrente utilizando sockets en Python. 

Además del código fuente, se incluye el diagrama de arquitectura que detalla las capas de presentación, red, lógica de negocio y almacenamiento distribuido.

![Diagrama de Arquitectura](diagrama.png)

##  Objetivo del Proyecto

El objetivo principal de este código es demostrar la viabilidad y eficiencia de un modelo concurrente basado en un pool de workers dinámico. 

Se buscó resolver el clásico cuello de botella de los servidores secuenciales (donde una petición pesada bloquea a todos los demás usuarios) implementando un servidor capaz de delegar cada conexión entrante a un hilo de ejecución independiente (`threading`). Esto permite que la capa de lógica de negocio escale y maneje múltiples solicitudes en paralelo sin degradar la experiencia de respuesta.

##  ¿Qué se quiso probar? (Prueba de Concurrencia)

Para evidenciar que el sistema es verdaderamente asíncrono y los workers operan de forma 100% independiente, se diseñó una prueba de estrés automatizada desde el lado del cliente.

**El experimento consiste en:**
1. Disparar múltiples solicitudes al servidor en el mismo milisegundo exacto.
2. Asignar a cada solicitud un "peso" o tiempo de procesamiento diferente, simulando operaciones reales de un entorno de gestión clínica.

### Escenario Simulado:
Se envían las siguientes tres tareas en simultáneo:
* **Tarea A:** Backup de Base de Datos (Simulación: 6 segundos de demora).
* **Tarea B:** Generación de Reporte Mensual de Pacientes (Simulación: 3 segundos de demora).
* **Tarea C:** Consulta de Turnos Disponibles (Simulación: 1 segundo de demora).

**Resultado Esperado y Demostrado:**
Si el servidor no fuera concurrente, las tareas se resolverían en orden de llegada (A, luego B, luego C), demorando un total de 10 segundos para responder la última.
Gracias a la implementación de hilos paralelos, la Tarea C (Consulta de Turnos) se resuelve y responde al primer segundo, sin importar que la Tarea A siga procesando su pesada carga en el fondo.

## Tecnologías Utilizadas
* **Lenguaje:** Python 3.x
* **Librerías:** `socket` (comunicación de red TCP/IP), `threading` (concurrencia, asincronía y workers), `json` (serialización de cargas útiles), `time` (simulación de latencia en la prueba de estrés).

## Instrucciones de Ejecución

Para ejecutar la prueba de concurrencia de forma local:

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Mariano-Javier/REDESTP3.git
   cd REDESTP3
   ```

2. **Iniciar el Servidor:**
   ```bash
   python server.py
   ```

3. **Ejecutar el Cliente:**
   ```bash
   python client.py
   ```