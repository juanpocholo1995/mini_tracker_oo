from mini_tracker import Tracker

tracker = Tracker()

tracker.iniciar_tarea("Iniciar tarea")
tracker.detener_tarea(2.5)
tracker.detener_tarea(1.5)

total = tracker.consultar_total()
print(f"Tiempo total acumulado: {total} horas")