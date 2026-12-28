import sqlite3
from datetime import datetime, timezone

DB_NAME = "database/sentinelshield.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            request_data TEXT NOT NULL,
            source_ip TEXT,
            status TEXT NOT NULL,
            attack_type TEXT,
            timestamp TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_log(request_data, source_ip, status, attack_type):
    conn = get_connection()
    cursor = conn.cursor()

    timestamp = datetime.now(timezone.utc).isoformat()

    cursor.execute("""
        INSERT INTO security_logs
        (request_data, source_ip, status, attack_type, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (request_data, source_ip, status, attack_type, timestamp))

    conn.commit()
    conn.close()


def get_statistics():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM security_logs")
    total_requests = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM security_logs
        WHERE status = 'BLOCKED'
    """)
    threats_detected = cursor.fetchone()[0]

    conn.close()

    return {
        "total_requests": total_requests,
        "threats_detected": threats_detected,
        "blocked_requests": threats_detected
    }


def get_attack_summary():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT attack_type, COUNT(*)
        FROM security_logs
        WHERE status = 'BLOCKED'
          AND attack_type IS NOT NULL
          AND attack_type != ''
          AND attack_type != 'None'
        GROUP BY attack_type
    """)

    rows = cursor.fetchall()
    conn.close()

    summary = {}

    for attack_type, count in rows:
        for individual_type in attack_type.split(", "):
            summary[individual_type] = (
                summary.get(individual_type, 0) + count
            )

    return [
        {"attack_type": name, "count": count}
        for name, count in sorted(
            summary.items(),
            key=lambda item: item[1],
            reverse=True
        )
    ]


def get_all_logs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, request_data, source_ip, status,
               attack_type, timestamp
        FROM security_logs
        ORDER BY id DESC
    """)

    logs = cursor.fetchall()
    conn.close()

    return logs


if __name__ == "__main__":
    initialize_database()
    print("SentinelShield Database Initialized Successfully!")
    print("Statistics:", get_statistics())
    print("Attack Summary:", get_attack_summary())
