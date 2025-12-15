import pyodbc

# Define your connection details
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=localhost;'   
    'DATABASE=master;'            
    'UID=sa;'             
    'PWD=Dantedmc@3;'
    'TrustServerCertificate=yes;'
)

cursor = conn.cursor()

# Run a simple query
cursor.execute("SELECT @@VERSION;")
row = cursor.fetchone()

print("Connected successfully!")
print(row[0])

cursor.close()
conn.close()
