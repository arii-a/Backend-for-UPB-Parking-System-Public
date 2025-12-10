from ..database import connect_to_db
import psycopg2

def register_car(license_plate, color, model):
    conn = connect_to_db()
    cursor = conn.cursor()
    
    try:
        query = "INSERT INTO autos_registrados (placa, color, modelo) VALUES (%s, %s, %s)"
        
        cursor.execute(query, (license_plate, color, model))
        conn.commit()
    except Exception as e:
        print("Error registering car:", e)
        conn.rollback()
    except psycopg2.Error as e:
        print("Database error:", e)
        pass        
    finally:
        cursor.close()
        conn.close()    
        
def get_registered_cars():
    conn = connect_to_db()
    cursor = conn.cursor()
    cars = []
    
    try:
        query = "SELECT placa, color, modelo FROM autos_registrados"
        cursor.execute(query)
        cars = cursor.fetchall()
    except Exception as e:
        print("Error fetching registered cars:", e)
    except psycopg2.Error as e:
        print("Database error:", e)
        pass        
    finally:
        cursor.close()
        conn.close()
    
    return cars      

def get_registered_car(license_plate):
    conn = connect_to_db()
    cursor = conn.cursor()
    car = None
    
    try:
        query = "SELECT placa, color, modelo FROM autos_registrados WHERE placa = %s"
        cursor.execute(query, (license_plate,))
        car = cursor.fetchone()
    except Exception as e:
        print("Error fetching car:", e)
    except psycopg2.Error as e:
        print("Database error:", e)
        pass        
    finally:
        cursor.close()
        conn.close()
    
    return car