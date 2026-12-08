import sqlite3

connection = sqlite3.connect('company.db')

cursor = connection.cursor()

cursor.execute(""" 
CREATE TABLE IF NOT EXISTS employees  (
    id INTEGER PRIMARY KEY ,
    name TEXT ,
    age INTEGER,
    department_id INTEGER,
    salary INTEGER
);
""")

cursor.execute('DELETE FROM employees')

cursor.execute("""
    INSERT INTO employees VALUES
    (1, 'John Doe', 30, 1, 50000),
    (2, 'Jane Smith', 25, 2, 60000),
    (3, 'Mike Johnson', 35, 1, 70000),
    (4, 'Emily Davis', 28, 3, 55000),
    (5, 'David Wilson', 32, 2, 45000),
    (6, 'Sarah Brown', 27, 1, 65000),
    (7, 'Chris Lee', 35, 3, 75000),
    (8, 'Amy Taylor', 26, 2, 58000),
    (9, 'Daniel Anderson', 29, 1, 52000),
    (10, 'Olivia Martinez', 31, 1, 60000)

""")

connection.commit()

connection.close()  

print("Database created successfully!")