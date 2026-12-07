import os
import time
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def get_db_connection():
    retries = 5
    while retries > 0:
        try:
            conn = psycopg2.connect(
                host=os.getenv("DB_HOST", "database"),
                port=os.getenv("DB_PORT", "5432"),
                database=os.getenv("POSTGRES_DB", "cyberguard"),
                user=os.getenv("POSTGRES_USER", "cyberadmin"),
                password=os.getenv("POSTGRES_PASSWORD", "changeme")
            )
            return conn
        except psycopg2.OperationalError:
            retries -= 1
            time.sleep(2)
    raise Exception("Could not connect to PostgreSQL database")

@app.route("/api/health", methods=["GET"])
def health_check():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({"status": "healthy", "database": "connected"}), 200
    except Exception as e:
        return jsonify({"status": "unhealthy", "error": str(e)}), 500

@app.route("/api/alerts", methods=["GET"])
def get_alerts():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM security_alerts ORDER BY created_at DESC;")
    alerts = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(alerts), 200

@app.route("/api/alerts", methods=["POST"])
def create_alert():
    data = request.get_json()
    if not data or not all(k in data for k in ("source_ip", "threat_type", "severity")):
        return jsonify({"error": "Missing required fields"}), 400

    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        """
        INSERT INTO security_alerts (source_ip, threat_type, severity)
        VALUES (%s, %s, %s)
        RETURNING *;
        """,
        (data["source_ip"], data["threat_type"], data["severity"])
    )
    new_alert = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return jsonify(new_alert), 201

@app.route("/api/alerts/<int:alert_id>/resolve", methods=["PATCH"])
def resolve_alert(alert_id):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        """
        UPDATE security_alerts
        SET status = 'Resolved'
        WHERE id = %s
        RETURNING *;
        """,
        (alert_id,)
    )
    updated_alert = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    if not updated_alert:
        return jsonify({"error": "Alert not found"}), 404
    return jsonify(updated_alert), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
