import pymysql
import random
from config import Config

def seed_database():
    print("Connecting to MySQL to seed database...")
    try:
        connection = pymysql.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DB
        )
        cursor = connection.cursor()

        # Check if routes exist
        cursor.execute("SELECT COUNT(*) FROM routes")
        if cursor.fetchone()[0] == 0:
            print("Inserting dummy routes...")
            routes = [
                ('Route 1: City Center to University', 'City Center', 'University Main Campus', 8.5),
                ('Route 2: Station to Tech Park', 'Central Station', 'Tech Park', 12.0),
                ('Route 3: Mall to Suburbs', 'Grand Mall', 'West Suburbs', 15.2),
                ('Route 4: Airport Express', 'City Center', 'International Airport', 25.0),
                ('Route 5: North to South Loop', 'North Gate', 'South Gate', 18.5)
            ]
            for r in routes:
                cursor.execute(
                    "INSERT INTO routes (route_name, start_point, end_point, distance_km) VALUES (%s, %s, %s, %s)",
                    r
                )
            connection.commit()
            print("Inserted 5 routes.")
        
        # Check if buses exist
        cursor.execute("SELECT COUNT(*) FROM buses")
        if cursor.fetchone()[0] == 0:
            print("Inserting dummy buses...")
            # Assuming route IDs are 1 to 5
            for i in range(1, 11):
                bus_number = f"BUS-{100 + i}"
                route_id = random.randint(1, 5)
                cursor.execute(
                    "INSERT INTO buses (bus_number, capacity, route_id, status) VALUES (%s, %s, %s, %s)",
                    (bus_number, 50, route_id, 'active')
                )
            connection.commit()
            print("Inserted 10 buses.")

        # Check if passengers exist
        cursor.execute("SELECT COUNT(*) FROM users WHERE role='passenger'")
        if cursor.fetchone()[0] == 0:
            print("Inserting dummy passengers...")
            for i in range(1, 51):
                username = f"passenger{i}"
                cursor.execute(
                    "INSERT INTO users (username, password_hash, role, email) VALUES (%s, %s, %s, %s)",
                    (username, 'password123', 'passenger', f"{username}@smartbus.com")
                )
            connection.commit()
            print("Inserted 50 passengers.")
            
        print("Database seeded successfully!")

    except pymysql.Error as e:
        print(f"Error seeding database: {e}")
    finally:
        if 'connection' in locals() and connection.open:
            cursor.close()
            connection.close()

if __name__ == '__main__':
    seed_database()
