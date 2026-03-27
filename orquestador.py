from queue import Queue
from base import agente_ingesta, agente_analisis, agente_indexacion, agente_respuesta
from base import queue_ingesta, queue_analisis, queue_indexacion, queue_respuesta
import threading

def main():
    # Lanzar agentes (paralelo)
    threading.Thread(target=agente_ingesta, daemon=True).start()
    threading.Thread(target=agente_analisis, daemon=True).start()
    threading.Thread(target=agente_indexacion, daemon=True).start()
    threading.Thread(target=agente_respuesta, daemon=True).start()

    # Simulación de entrada usuario
    queue_ingesta.put("documento.pdf")

    # Esperar a que todo el flujo termine
    queue_ingesta.join()
    queue_analisis.join()
    queue_indexacion.join()
    queue_respuesta.join()

    input("Pulsa Enter para salir...")

if __name__ == "__main__":
    main()