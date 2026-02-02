import psycopg2

conn=psycopg2.connect(
      host=postgres.railway.internal",
      port=:5432,
      user="postgre",
      password="bLLeNNPMUfhezHECPOdUyZDkiiMOJzML",
    database="railway"
)

if conn:
    print("connected successfully")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS test_table (
            id INT PRIMARY KEY,
            name VARCHAR(50),
            age INT
        );
    """)

    conn.commit()
    print("table created successfully")

    cursor.close()
    conn.close()
