import psycopg2
def get_connection():
    try:
        connection = psycopg2.connect(
            host="localhost",
            database="vehicle_analytics",
            user="postgres",
            password="root05",
            port="5432"
        )
        return connection
    except Exception as e:
        print("Database Connection Error:", e)
        return None

def save_vehicle(vehicle_id, vehicle_type, color, direction):
    connection = get_connection()
    if connection:
        try:
            cursor = connection.cursor()
            query = """
                INSERT INTO vehicle_detections
                (vehicle_id, vehicle_type, color, direction)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(
                query,
                (vehicle_id, vehicle_type, color, direction)
            )
            connection.commit()
            print("Vehicle Data Saved Successfully!")
            cursor.close()
            connection.close()
        except Exception as e:
            print("Data Insert Error:", e)
            connection.rollback()
            connection.close()

def get_all_vehicles():
    connection = get_connection()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute(
                "SELECT * FROM vehicle_detections ORDER BY id DESC"
            )
            records = cursor.fetchall()
            cursor.close()
            connection.close()
            return records
        except Exception as e:
            print("Data Fetch Error:", e)
            connection.close()
            return []

def update_vehicle_direction(vehicle_id, direction):
    connection = get_connection()
    if connection:
        try:
            cursor = connection.cursor()
            query = """
                UPDATE vehicle_detections
                SET direction = %s
                WHERE id = (
                    SELECT MAX(id)
                    FROM vehicle_detections
                    WHERE vehicle_id = %s
                )
            """
            cursor.execute(query, (direction, vehicle_id))
            connection.commit()
            cursor.close()
            connection.close()
            print("Vehicle Direction Updated:", direction)
        except Exception as e:
            print("Direction Update Error:", e)
            connection.rollback()
            connection.close()

if __name__ == "__main__":
    vehicles = get_all_vehicles()
    print("Vehicle Records:", vehicles)