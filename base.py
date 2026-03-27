from queue import Queue
import threading
import time

# Colas
queue_ingesta = Queue()
queue_analisis = Queue()
queue_indexacion = Queue()
queue_respuesta = Queue()

# Knowledge Base
knowledge_base = {}

# Agentes
def agente_ingesta():
    documento = queue_ingesta.get()
    print("Ingesta: procesando documento")

    texto = f"Texto extraído de {documento}"
    time.sleep(1)

    queue_analisis.put(texto)
    queue_ingesta.task_done()

def agente_analisis():
    texto = queue_analisis.get()
    print("Análisis: procesando texto")

    datos = {"resumen": texto.upper()}
    time.sleep(1)

    queue_indexacion.put(datos)
    queue_analisis.task_done()

def agente_indexacion():
    datos = queue_indexacion.get()
    print("Indexación: guardando en KB")

    knowledge_base["doc"] = datos
    time.sleep(1)

    queue_respuesta.put("KB actualizada")
    queue_indexacion.task_done()

def agente_respuesta():
    queue_respuesta.get()
    print("Respuesta: generando respuesta")

    respuesta = knowledge_base.get("doc", "No hay datos")
    print(f"Respuesta al usuario: {respuesta}")

    queue_respuesta.task_done()

# Main
def main():
    threading.Thread(target=agente_ingesta).start()
    threading.Thread(target=agente_analisis).start()
    threading.Thread(target=agente_indexacion).start()
    threading.Thread(target=agente_respuesta).start()

    # Enviar documento
    queue_ingesta.put("documento.pdf")

    # Esperar a que todo termine
    queue_ingesta.join()
    queue_analisis.join()
    queue_indexacion.join()
    queue_respuesta.join()

if __name__ == "__main__":
    main()