import os
import psycopg2

from dotenv import load_dotenv
from flask import Flask, jsonify, request, session
from flask_cors import CORS
from psycopg2.extras import RealDictCursor
from datetime import timedelta
from werkzeug.security import check_password_hash

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=14)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = False
#os.getenv("FLASK_ENV") == "production"

CORS(
    app, 
    resources={r"/api/*": {"origins": ["http://localhost:5173", "http://127.0.0.1:5173"]}},
    supports_credentials=True
)

def get_db_connection():
    database_url = os.getenv("DATABASE_URL")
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
        cur.execute("SELECT id, username, password_hash, role FROM users WHERE LOWER(username) = %s", (identifier,))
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

    session.clear()
    session.permanent = remember_me
    session["user_id"] = user["id"]
    session["user_name"] = user["username"]
    session["user_role"] = user["role"]

    return jsonify({
        "message": "Login successful.",
        "user": {
            "id": user["id"],
            "name": user["username"],
            "role": user["role"]
        },
    }), 200

@app.get("/api/dashboard")
def dashboard():
    user_id = session.get("user_id")
    user_name = session.get("user_name")
    user_role = session.get("user_role")

    if not user_id or not user_name:
        return jsonify({"error": "Authentication required."}), 401
    
    conn = None
    retail_sales_today = 0
    active_rentals = 0
    low_stock_items = 0
    pending_orders = 0
    attention_list = []
    activity_list = []
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        cur.execute("""
            SELECT 
            SUM(total_amount) 
            FROM orders 
            WHERE order_type = 'retail' AND DATE(created_at) = CURRENT_DATE;
        """)
        retail_sales_today = cur.fetchone()

        cur.execute("SELECT COUNT(*) FROM orders WHERE status = 'Active Rental'")
        active_rentals = cur.fetchone()

        cur.execute("SELECT COUNT(*) FROM inventory_items WHERE available_qty <= low_stock_threshold")
        low_stock_items = cur.fetchone()

        cur.execute("SELECT COUNT(*) FROM orders WHERE status = 'Pending'")
        pending_orders = cur.fetchone()

        cur.execute("""
            SELECT 
                i.name, 
                os.status, 
                os.reference_code, 
                os.created_at 
            FROM order_items AS oi
            JOIN orders AS os ON oi.inventory_item_id = os.id
            JOIN inventory_items AS i ON oi.inventory_item_id = i.id
            WHERE i.available_qty <= i.low_stock_threshold AND os.status = 'Overdue';
        """)
        attention_list = cur.fetchall()

        cur.execute("""
            SELECT 
                os.reference_code, 
                os.order_type, 
                c.full_name, 
                os.due_date, 
                os.total_amount 
            FROM orders AS os
            JOIN customers AS c ON os.customer_id = c.id;
        """)
        activity_list = cur.fetchall()

        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()

    return jsonify({
        "message": "Request successful.",
        "metrics": {
            "retail_sales_today": retail_sales_today['sum'],
            "active_rentals": active_rentals['count'],
            "low_stock_items": low_stock_items['count'],
            "pending_orders": pending_orders['count']
        },
        "user": {
            "id": user_id,
            "name": user_name,
            "role": user_role
        },
        "attention": attention_list,
        "activities": activity_list
    }), 200

@app.get("/api/inventory")
def inventory():
    user_id = session.get("user_id")
    user_name = session.get("user_name")
    user_role = session.get("user_role")

    if not user_id or not user_name:
        return jsonify({"error": "Authentication required."}), 401

    conn = None
    items = []
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT * FROM inventory_items")
        items = cur.fetchall()
        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()
    
    return jsonify(
        {
            "message": "Request successful.",
            "user": {
                "id": user_id,
                "name": user_name,
                "role": user_role
            },
            "list": items
        }
    ), 200

@app.get("/api/calendar")
def calendar():
    user_id = session.get("user_id")
    user_name = session.get("user_name")
    user_role = session.get("user_role")

    if not user_id or not user_name:
        return jsonify({"error": "Authentication required."}), 401
    
    conn = None
    appointments = []
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("""
            SELECT 
                cs.full_name, 
                i.name, 
                ap.appointment_date, 
                ap.status 
            FROM appointments AS ap
            JOIN customers AS cs ON ap.customer_id = cs.id
            JOIN inventory_items AS i ON ap.inventory_item_id = i.id;
        """)
        appointments = cur.fetchall()
        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()

    return jsonify({
        "message": "Request successful.",
        "user": {
            "id": user_id,
            "name": user_name,
            "role": user_role
        },
        "appointments": appointments
    }), 200

@app.get("/api/orders")
def orders():
    user_id = session.get("user_id")
    user_name = session.get("user_name")
    user_role = session.get("user_role")

    if not user_id or not user_name:
        return jsonify({"error": "Authentication required."}), 401
    
    conn = None
    orders = []
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("""
            SELECT os.reference_code, cs.full_name, i.name, os.order_type, os.due_date, os.status FROM order_items AS oi
            JOIN inventory_items AS i ON oi.inventory_item_id = i.id
            JOIN orders AS os ON oi.order_id = os.id
            JOIN customers AS cs ON os.customer_id = cs.id;
        """)
        orders = cur.fetchall()
        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()

    return jsonify({
        "message": "Request successful.",
        "user": {
            "id": user_id,
            "name": user_name,
            "role": user_role
        },
        "orders": orders
    }), 200

@app.get("/api/customers")
def customers():
    user_id = session.get("user_id")
    user_name = session.get("user_name")
    user_role = session.get("user_role")

    if not user_id or not user_name:
        return jsonify({"error": "Authentication required."}), 401

    conn = None
    customers = []
    total_customers = 0
    new_this_month = 0
    repeat_customers = 0
    top_customer = ""
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("""
            SELECT cs.full_name, cs.address, cs.phone_number, os.total_amount, cs.status FROM orders AS os
            JOIN customers AS cs ON os.customer_id = cs.id;
        """)
        customers = cur.fetchall()

        cur.execute("SELECT COUNT(*) FROM customers")
        total_customers = cur.fetchone()

        cur.execute("""
            SELECT COUNT(*) 
            FROM customers
            WHERE DATE_TRUNC('month', created_at) = DATE_TRUNC('month', CURRENT_DATE);
        """)
        new_this_month = cur.fetchone()

        cur.execute("""
            SELECT COUNT(*) 
            FROM (
                SELECT customer_id
                FROM orders
                WHERE customer_id IS NOT NULL
                AND status != 'Cancelled'
                GROUP BY customer_id
                HAVING COUNT(id) > 1
            );
        """)
        repeat_customers = cur.fetchone()

        cur.execute("""
            SELECT cs.full_name, os.total_amount FROM orders AS os
            JOIN customers AS cs ON os.customer_id = cs.id ORDER BY os.total_amount DESC;
        """)
        top_customer = cur.fetchone()

        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()
                
    return jsonify({
        "message": "Request successful.",
        "user": {
            "id": user_id,
            "name": user_name,
            "role": user_role
        },
        "metrics": {
            "total_customers": total_customers['count'],
            "new_this_month": new_this_month['count'],
            "repeat_customer": repeat_customers['count'],
            "top_customer": top_customer
        },
        "customers": customers
    }), 200

@app.get("/api/reports")
def reports():
    user_id = session.get("user_id")
    user_name = session.get("user_name")
    user_role = session.get("user_role")

    if not user_id or not user_name:
        return jsonify({"error": "Authentication required."}), 401
    
    return jsonify({
        "message": "Request successful.",
        "user": {
                "id": user_id,
                "name": user_name,
                "role": user_role
            },
    }), 200

if __name__ == "__main__":
    app.run(debug=True)
