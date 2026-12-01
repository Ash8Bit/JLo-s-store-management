import os
import psycopg2

from dotenv import load_dotenv
from flask import Flask, jsonify, request, session
from flask_cors import CORS
from psycopg2.extras import RealDictCursor
from werkzeug.security import check_password_hash

load_dotenv()
app = Flask(__name__)
app.secret_key = os.urandom(24)

CORS(
    app, 
    resources={r"/api/*": {"origins": ["http://localhost:5173", "http://127.0.0.1:5173"]}},
    supports_credentials=True
)

def get_db_connection():
    database_url = os.getenv("DATABASE_URL")
    print(database_url)
    if not database_url:
        raise RuntimeError("DATABASE_URL is not set!")
    return psycopg2.connect(database_url)

@app.post("/api/login")
def login():
    data = request.get_json(silent=True) or {}
    identifier = (data.get("identifier") or "").strip().lower()
    password = data.get("password") or ""
    remember_me = bool(data.get("remember_me", False))

    if not identifier or not password:
        return jsonify({"error": "Email/username and password are required."}), 400
    
    conn = None
    user = []
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT user_id, name, password_hash FROM users WHERE LOWER(name) = %s", (identifier,))
        user = cur.fetchone()
        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()

    if not user or not check_password_hash(user["password_hash"], password):
        return jsonify({"error": "Invalid username or password."}), 401

    session.permanent = remember_me
    session["user_id"] = user["user_id"]
    session["user_name"] = user["name"]

    return jsonify({
        "message": "Login successful.",
        "user": {
            "id": user["user_id"],
            "name": user["name"],
        },
    }), 200

@app.route("/api/inventory")
def inventory():
    conn = None
    items = []
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT name, item_type, stock_qty, rental_state, channel_status FROM inventory")
        items = cur.fetchall()
        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()
    return jsonify(items), 200

@app.route("/api/calendar")
def calendar():
    conn = None
    appointments = []
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("""
            SELECT a.id AS appointment_id,
                a.scheduled_at,
                a.appointment_type,
                a.status,
                c.full_name AS customer_name,
                c.phone AS customer_phone,
                i.name AS item_name,
                i.asset_code
            FROM appointments AS a
            JOIN customers AS c ON a.customer_id = c.id
            LEFT JOIN inventory AS i ON a.inventory_item_id = i.id
            ORDER BY a.scheduled_at ASC;
        """)
        appointments = cur.fetchall()
        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()
    return jsonify(appointments), 200

@app.route("/api/orders")
def orders():
    conn = None
    orders = []
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(""" 
            SELECT
                os.reference_code,
                os.order_type,
                os.due_date,
                os.status,
                co.full_name,
                i.name
            FROM order_items AS oi
            JOIN orders AS os ON oi.order_id = os.id
            JOIN customers AS co ON os.customer_id = co.id
            JOIN inventory as i ON oi.inventory_item_id = i.id;
        """)
        orders = cur.fetchall()
        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()
    return jsonify(orders), 200

@app.route("/api/customers")
def customers():
    conn = None
    clients = []
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT created_at, full_name, phone, email, status FROM customers")
        clients = cur.fetchall()
        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()
    clients.append(({"total_customers": len(clients)}))
    for client in clients:
        print(client)
    return jsonify(clients), 200

if __name__ == "__main__":
    app.run(debug=True)
