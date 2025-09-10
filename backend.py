import os
import psycopg2
from flask import Flask, jsonify
from flask_cors import CORS

# Initialize Flask App
app = Flask(__name__)
# Enable CORS for cross-origin requests from the frontend
CORS(app)

# --- Database Connection ---
def get_db_connection():
    """Establishes a connection to the PostgreSQL database."""
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="fitness",  # <-- Replace with your DB name
            user="your_username",      # <-- Replace with your username
            password="NAVEEN2302"   # <-- Replace with your password
        )
        return conn
    except psycopg2.OperationalError as e:
        # A real application should have more robust error handling
        print(f"Could not connect to the database: {e}")
        return None

# --- API Endpoint ---
@app.route('/api/sales/2023')
def get_2023_sales():
    """API endpoint to fetch sales data for the year 2023."""
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        # Use a cursor to execute the query
        cur = conn.cursor()

        # The refactored and optimized SQL query
        query = """
            SELECT
                c.customer_name,
                p.product_name,
                s.quantity,
                s.price,
                (s.quantity * s.price) AS total_sales
            FROM
                sales AS s
            INNER JOIN
                customers AS c ON s.customer_id = c.customer_id
            INNER JOIN
                products AS p ON s.product_id = p.product_id
            WHERE
                s.order_date >= '2023-01-01' AND s.order_date < '2024-01-01'
            ORDER BY
                total_sales DESC;
        """
        cur.execute(query)
        
        # Fetch all rows and column names
        rows = cur.fetchall()
        column_names = [desc[0] for desc in cur.description]
        
        # Format the result as a list of dictionaries
        sales_data = [dict(zip(column_names, row)) for row in rows]
        
        # Close the cursor and connection
        cur.close()
        conn.close()
        
        return jsonify(sales_data)

    except Exception as e:
        # Clean up connection on error
        if conn:
            conn.close()
        return jsonify({"error": str(e)}), 500

# --- Run the App ---
if __name__ == '__main__':
    # Runs the Flask server on http://127.0.0.1:5000
    app.run(debug=True)