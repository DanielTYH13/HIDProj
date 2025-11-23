from db_utils import fetch_table_data, dataTables, countRows, cursor

def iqrAnalysis(tableName, paramName, n=1):
    df = fetch_table_data(tableName, n)
    q1 = df[paramName].quantile(0.25)
    q3 = df[paramName].quantile(0.75)

    iqr = q3 - q1

    l_bound = q1 - 1.5 * iqr
    u_bound = q3 + 1.5 * iqr

    anomalies = df[(df['value'] < l_bound) | (df['value'] > u_bound)]['value'].values
    return anomalies

def analyzeTables(thresh):
    anomalyCount = 0

    for i in dataTables:
        anomalies = len(iqrAnalysis(i, 'value', countRows()))
        anomalyCount += anomalies

    if(anomalyCount > thresh):
        return [True, anomalyCount]

    return [False, anomalyCount]

def maxVal(table):
    cursor.execute(f"SELECT MAX(value) FROM {table}")
    count = cursor.fetchone()[0] 
    return count

def minVal(table):
    cursor.execute(f"SELECT MIN(value) FROM {table}")
    count = cursor.fetchone()[0] 
    return count

def meanVal(table):
    cursor.execute(f"SELECT AVG(value) FROM {table}")
    count = cursor.fetchone()[0] 
    return count

