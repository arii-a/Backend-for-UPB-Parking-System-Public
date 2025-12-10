from ..database import connect_to_db
import psycopg2

def register_car(license_plate, color, model):
    conn = connect_to_db()
    cursor = conn.cursor()
    
    try:
        query = "INSERT INTO autos_registrados (placa, color, modelo) VALUES (%s, %s)"
        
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