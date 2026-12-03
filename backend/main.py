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
app.config["SESSION_COOKIE_SAMESITE"] = "None"
app.config["SESSION_COOKIE_SECURE"] = True
#os.getenv("FLASK_ENV") == "production"

CORS(app, resources={r"/api/*": {"origins": "*"}}, supports_credentials=True)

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

@app.route("/api/dashboard", methods=["GET", "POST"])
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

@app.route("/api/inventory", methods=["GET", "POST"])
def inventory():
    if request.method == "POST":
        data = request.get_json() or {}

        conn = None
        try:
            conn = get_db_connection()
            cur = conn.cursor(cursor_factory=RealDictCursor)
            
            cur.execute("""
                INSERT INTO inventory_items (name, sku_or_asset_id, category, item_type, available_qty, low_stock_threshold, rental_state, cost_price, selling_or_rental_price) VALUES
                (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (data.get("name"), data.get("sku_or_asset_id"), data.get("category"), data.get("item_type"), data.get("available_qty"), data.get("low_stock_threshold"),
            data.get("rental_state"), data.get("cost_price"), data.get("selling_or_rental_price")))
            conn.commit()

            cur.close()
        except psycopg2.Error as e:
            print(f"Database error [{e.pgcode}]: {e.pgerror}")
            return jsonify({"error": "Database error"}), 500
        finally:
            if conn:
                conn.close()


        return jsonify(
            {
                "message": "Request successful."
            }
        ), 200
    else:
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

@app.route("/api/calendar", methods=["GET", "POST"])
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

@app.route("/api/orders", methods=["GET", "POST"])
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

@app.route("/api/customers", methods=["GET", "POST"])
def customers():
    if request.method == "POST":
        data = request.get_json() or {}

        conn = None
        try:
            conn = get_db_connection()
            cur = conn.cursor(cursor_factory=RealDictCursor)
            
            cur.execute("""
                INSERT INTO customers (full_name, address, phone_number, status) VALUES
                (%s, %s, %s, %s)
            """, (data.get("full_name"), data.get("address"), data.get("phone_number"), data.get("status")))
            conn.commit()

            cur.close()
        except psycopg2.Error as e:
            print(f"Database error [{e.pgcode}]: {e.pgerror}")
            return jsonify({"error": "Database error"}), 500
        finally:
            if conn:
                conn.close()

        return jsonify(
            {
                "message": "Request successful."
            }
        ), 200
    else: 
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

@app.route("/api/reports", methods=["GET", "POST"])
def reports():
    user_id = session.get("user_id")
    user_name = session.get("user_name")
    user_role = session.get("user_role")

    if not user_id or not user_name:
        return jsonify({"error": "Authentication required."}), 401

    conn = None
    total_sales = 0
    total_cost = 0
    gross_profit = 0
    completed_transactions = 0
    revenue_distribution = []
    top_selling = []
    dress_percentage = 0 
    rental_percentage = 0
    accessories_percentage = 0
    others_percentage = 0
    reports
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)

        cur.execute("SELECT COUNT(*) FROM orders WHERE status = 'Completed'")
        total_sales = cur.fetchone()

        cur.execute("SELECT SUM(unit_cost * quantity) FROM order_items")
        total_cost = cur.fetchone()

        cur.execute("SELECT SUM(unit_price * quantity) - SUM(unit_cost * quantity) FROM order_items")
        gross_profit = cur.fetchone()

        cur.execute("SELECT COUNT(*) FROM appointments WHERE status = 'Completed'")
        completed_transactions = cur.fetchone()

        cur.execute("""
            SELECT
                i.category,
                SUM(oi.quantity * oi.unit_price) AS category_revenue,
                ROUND(
                    (SUM(oi.quantity * oi.unit_price)::NUMERIC / NULLIF(SUM(SUM(oi.quantity * oi.unit_price)) OVER (), 0)) * 100,
                    2
                ) AS revenue_percentage
            FROM order_items AS oi
            JOIN inventory_items AS i
                ON oi.inventory_item_id = i.id
            GROUP BY i.category
            ORDER BY category_revenue DESC;
        """)
        revenue_distribution = cur.fetchall()

        cur.execute("""
            SELECT SUM(oi.quantity), i.name FROM order_items AS oi
            JOIN inventory_items AS i ON oi.inventory_item_id = i.id 
            GROUP BY i.id ORDER BY i.id DESC LIMIT 10;
        """)
        top_selling = cur.fetchall()
            
        cur.close()
    except psycopg2.Error as e:
        print(f"Database error [{e.pgcode}]: {e.pgerror}")
        return jsonify({"error": "Database error"}), 500
    finally:
        if conn:
            conn.close()


    rental_percentage = revenue_distribution[0]['revenue_percentage']
    dress_percentage = revenue_distribution[1]['revenue_percentage']
    accessories_percentage = revenue_distribution[2]['revenue_percentage']
    others_percentage = revenue_distribution[3]['revenue_percentage']

    return jsonify({
        "message": "Request successful.",
        "user": {
                "id": user_id,
                "name": user_name,
                "role": user_role
            },
        "metrics": {
            "total_sales": total_sales['count'],
            "total_cost": total_cost,
            "gross_profit": gross_profit,
            "completed_transactions": completed_transactions['count']
        },
        "reports": {
            "rental": rental_percentage,
            "dress": dress_percentage,
            "accessories": accessories_percentage,
            "others": others_percentage,
            "top_selling": top_selling
        }
    }), 200

if __name__ == "__main__":
    app.run(debug=True)
