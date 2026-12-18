import pymysql
from config import Config

def init_database():
    print("Connecting to MySQL to initialize database...")
    try:
        # First connect without specifying a DB to create it
        connection = pymysql.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD
        )
        cursor = connection.cursor()
        
        # Create database
        db_name = Config.MYSQL_DB
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        print(f"Database '{db_name}' created or already exists.")
        
        # Select the database
        cursor.execute(f"USE {db_name}")
        
        # Execute schema.sql
        print("Executing schema.sql...")
        with open('schema.sql', 'r') as f:
            sql_script = f.read()
            
        # pymysql doesn't support executing multiple statements at once easily without warnings,
        # so we split by semicolon and execute one by one
        sql_commands = sql_script.split(';')
        for command in sql_commands:
            if command.strip():
                cursor.execute(command)
        
        # Insert some initial data (admin user)
        # Note: In a real app, hash the password! We'll use a plain 'admin' or basic hash for simplicity here.
        # Let's insert a default admin
        cursor.execute("""
            INSERT IGNORE INTO users (username, password_hash, role, email) 
            VALUES ('admin', 'admin', 'admin', 'admin@smartbus.com')
        """)
        
        connection.commit()
        print("Database initialized successfully!")
        
    except pymysql.Error as e:
        print(f"Error initializing database: {e}")
    finally:
        if 'connection' in locals() and connection.open:
            cursor.close()
            connection.close()

if __name__ == '__main__':
    init_database()
