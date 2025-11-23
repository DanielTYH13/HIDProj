import sqlite3
import time
import pandas as pd

conn = sqlite3.connect("data.db", check_same_thread=False)
cursor = conn.cursor()

dataTables = ['heartRate', 'SPO2', 'magnitude', 'delta', 'jerk']

conn.execute("PRAGMA journal_mode=WAL;")
conn.execute("PRAGMA synchronous=NORMAL;")

for i in dataTables:
    query = f"""
        CREATE TABLE IF NOT EXISTS {i} (
            time_signature DATETIME DEFAULT CURRENT_TIMESTAMP,
            value REAL
    )
    """
    cursor.execute(query)

conn.commit()

def fetch_table_data(table, n=0):
    query = f"""
        SELECT *
        FROM {table}
        ORDER BY time_signature DESC
        LIMIT {n}
    """
    df = pd.read_sql_query(query, conn)
    return df

def insertRow(row):
    if len(row) != len(dataTables):
        raise Exception("The number of collumns in the given row and in the db do not match.", str(len(row)))

    for i in range(len(dataTables)):
        time_signature = time.time()
        cursor.execute(f"INSERT INTO {dataTables[i]} (time_signature, value) VALUES (?, ?)", (time_signature, row[i]))
        conn.commit()

def deleteRow():
    for i in dataTables:
        query = f"""
            DELETE FROM {i}
            WHERE time_signature = (SELECT time_signature FROM {i} ORDER BY time_signature ASC LIMIT 1)
        """
        cursor.execute(query)
        conn.commit()

def countRows():
    cursor.execute(f"SELECT COUNT(*) FROM {dataTables[1]}")
    count = cursor.fetchone()[0] 
    return count
