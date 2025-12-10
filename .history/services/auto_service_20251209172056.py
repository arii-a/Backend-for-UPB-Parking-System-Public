from repositories.registerCar import register_car
from datetime import datetime

def procesar_placa(placa, color, modelo):
    try:
        register_car(placa, color, modelo)
        print(f"Car with license plate {placa} registered successfully.")
    except Exception as e:
        print(f"Failed to register car with license plate {placa}: {e}")