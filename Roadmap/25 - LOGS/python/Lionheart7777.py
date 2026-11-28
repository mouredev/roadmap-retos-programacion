import logging
import time
# ejercicio

logging.basicConfig(level=logging.DEBUG, 
                    format="%(asctime)s - %(levelname)s - %(message)s",
                    handlers=[logging.StreamHandler()])

logging.debug("Esto es un mensaje de DEBUG")
logging.info("Esto es un mensaje de INFO")
logging.warning("Esto es un mensaje de WARNING")
logging.error("Esto es un mensaje de ERROR")
logging.critical("Esto es un mensaje de CRITICAL")

# EXTRA

class TaskManager:
    
    def __init__(self) -> None:
        self.tasks = {}
        
    
    def add_task(self, name: str, description: str):
        start_time = time.time()
        if name not in self.tasks:
            self.tasks[name] = description
            logging.info("Tarea añadida: %s", name)
        else:
            logging.warning(
                f"Se ha tratado de añadir la tarea: {name}, que ya existe")
        logging.debug(f"Número de tareas agendadas: {len(self.tasks)}")    
        end_time = time.time()
        self._print_time(start_time, end_time)
        
    
    def delete_task(self, name: str):
        start_time = time.time()
        if name in self.tasks:
            del self.tasks[name]
            logging.info(f"Se ha eliminado la tarea: {name}")
        else:
            logging.error(
                f"se está intentando eliminar una tarea que no existe")
        logging.debug(f"Número de tareas restantes: {len(self.tasks)}")    
        end_time = time.time()
        self._print_time(start_time, end_time)
        
    
    def list_task(self):
        start_time = time.time()
        if self.tasks:
            logging.info(f"Se va a imprimir la lista de tareas")
            for name, description in self.tasks.items():
                print(f"{name} - {description}")
        else:
            logging.info(
                f"No hay tareas para mostrar")
        end_time = time.time()
        self._print_time(start_time, end_time)
                
        
    def _print_time(self, start_time, end_time):
        logging.debug(
            f"Tiempo de Ejecución: {end_time - start_time:.6f} segundos")   
                
    
task_manager = TaskManager()
task_manager.add_task("Pan", "Comprar 5 barras de pan" )
task_manager.add_task("Python", "Estudiar Python")
task_manager.list_task()
task_manager.delete_task("Python")
task_manager.list_task()
task_manager.add_task("Pan", "Comprar 5 barras de pan" )    
task_manager.delete_task("Python")    
                
                