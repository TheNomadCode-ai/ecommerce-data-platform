

from db_connection import get_connection

try:
    conn = get_connection()
    print("Connection successfully established!")

except Exception as e:
    print(f"Connection failed: {e}")

finally:
    if "conn" in locals():
        conn.close()