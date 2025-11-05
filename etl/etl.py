import psycopg2
import time
import requests
import os
from datetime import datetime, timedelta
import random

def connect_db():
    """Connect to PostgreSQL database"""
    try:
        host = os.getenv('DB_HOST', 'postgres')
        database = os.getenv('DB_NAME', 'mydb')
        user = os.getenv('DB_USER', 'myuser')
        password = os.getenv('DB_PASSWORD', 'mypassword')
        
        conn = psycopg2.connect(
            host=host,
            database=database,
            user=user,
            password=password,
            port=5432
        )
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

def fetch_random_user():
    """Get random user data from randomuser.me API """
    try:
        # Use the free Random User API
        response = requests.get('https://randomuser.me/api/')
        
        if response.status_code == 200:
            data = response.json()
            user = data['results'][0]
            
            # Extract the required information
            employee_data = {
                'employee_id': f"EMP{random.randint(1000, 9999)}",
                'first_name': user['name']['first'].title(),
                'last_name': user['name']['last'].title(),
                'email': user['email'],
                'department': random.choice(['Engineering', 'Marketing', 'Sales', 'HR', 'Finance', 'Operations']),
                'position': random.choice(['Manager', 'Senior Engineer', 'Engineer', 'Analyst', 'Specialist', 'Coordinator']),
                'salary': round(random.uniform(50000, 150000), 2),
                'hire_date': (datetime.now() - timedelta(days=random.randint(30, 1825))).strftime('%Y-%m-%d'),
                'country': user['location']['country']
            }
            
            return employee_data
        else:
            print(f"API request failed with status: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"Error fetching user data: {e}")
        return None

def insert_employee(employee_data):
    """Insert employee data into database"""
    conn = connect_db()
    if not conn:
        return False
    
    try:
        cur = conn.cursor()
        
        # Check if employee_id already exist
        cur.execute("SELECT id FROM employees WHERE employee_id = %s", (employee_data['employee_id'],))
        if cur.fetchone():
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ⚠ Employee {employee_data['employee_id']} already exists, skipping...")
            cur.close()
            conn.close()
            return False
        
        # Insert new employee
        cur.execute("""
            INSERT INTO employees 
            (employee_id, first_name, last_name, email, department, position, salary, hire_date, country) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            employee_data['employee_id'],
            employee_data['first_name'],
            employee_data['last_name'],
            employee_data['email'],
            employee_data['department'],
            employee_data['position'],
            employee_data['salary'],
            employee_data['hire_date'],
            employee_data['country']
        ))
        
        conn.commit()
        cur.close()
        conn.close()
        
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ✓ Added: {employee_data['first_name']} {employee_data['last_name']} ({employee_data['department']} - {employee_data['position']})")
        return True
        
    except Exception as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ✗ Error: {e}")
        if conn:
            conn.close()
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("Employee Data ETL Process Started")
    print("Fetching employee data from Random User API")
    print("=" * 60)
    print("")
    
    # Waiting for database to be ready
    print("Waiting for database to be ready...")
    time.sleep(10)
    
    print("Starting data collection (every 30 seconds)...")
    print("")
    
    while True:
        try:
            # fetch random user data
            employee_data = fetch_random_user()
            
            if employee_data:
                # Insert to database
                insert_employee(employee_data)
            else:
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ⚠ Failed to fetch employee data")
            
            # Wait 30 seconds
            time.sleep(30)
            
        except KeyboardInterrupt:
            print("\n\nETL Process Stopped")
            break
        except Exception as e:
            print(f"Error in main loop: {e}")
            time.sleep(10)
