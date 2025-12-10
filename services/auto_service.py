from repositories.auto_repositorio import register_car, get_registered_car
from datetime import datetime

def procesar_placa(placa, color, modelo):
    try:
        car = get_registered_car(placa)
        if car:
            print(f"Car with license plate {placa} is already registered.")
            return
        
        register_car(placa, color, modelo)
        print(f"Car with license plate {placa} registered successfully.")
    except Exception as e:
        print(f"Failed to register car with license plate {placa}: {e}")