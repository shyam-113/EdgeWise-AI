import sqlite3

def create_database():
    conn = sqlite3.connect("edgewise.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        machine_type TEXT,
        health_score TEXT,
        failure_chance TEXT,
        risk_level TEXT,
        rul TEXT,
        recommendation TEXT,
        status TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()
def save_prediction(result, machine_type):

    conn = sqlite3.connect("edgewise.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO predictions
    (
    machine_type,
    health_score,
    failure_chance,
    risk_level,
    rul,
    recommendation,
    status
    )
    VALUES (?,?,?,?,?,?,?)
    """, (

        str(machine_type),
        result["Health Score"],
        result["Failure Chance"],
        result["Risk Level"],
        result["Remaining Useful Life"],
        result["Recommendation"],
        result["Status"]

    ))

    conn.commit()
    conn.close()

def get_history():

    conn = sqlite3.connect("edgewise.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
    machine_type,
    health_score,
    failure_chance,
    risk_level,
    rul,
    status,
    timestamp
    FROM predictions
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows

if __name__ == "__main__":
    create_database()
    print("Database Created Successfully!")