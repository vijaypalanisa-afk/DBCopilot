# =============================================
# DBCopilot Database Service
# Handles all inventory DB queries
# =============================================

import psycopg2
import psycopg2.extras
from config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD


def get_connection():
    """Create connection to inventory DB"""
    return psycopg2.connect(
        host     = DB_HOST,
        port     = DB_PORT,
        dbname   = DB_NAME,
        user     = DB_USER,
        password = DB_PASSWORD
    )


def get_inventory_summary():
    """Get count of all databases by type"""
    conn = get_connection()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT * FROM v_inventory_summary;")
    result = cur.fetchall()
    cur.close()
    conn.close()
    return result


def get_all_servers():
    """Get full list of all servers"""
    conn = get_connection()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT * FROM v_full_inventory;")
    result = cur.fetchall()
    cur.close()
    conn.close()
    return result


def get_servers_by_tier(tier: int):
    """Get servers filtered by tier"""
    conn = get_connection()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute(
        "SELECT * FROM v_full_inventory WHERE tier = %s;",
        (tier,)
    )
    result = cur.fetchall()
    cur.close()
    conn.close()
    return result


def get_servers_by_type(db_type: str):
    """Get servers filtered by DB type"""
    conn = get_connection()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute(
        "SELECT * FROM v_full_inventory WHERE db_type = %s;",
        (db_type,)
    )
    result = cur.fetchall()
    cur.close()
    conn.close()
    return result


def get_last_discovery():
    """Get last discovery run timestamp"""
    conn = get_connection()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute(
        "SELECT * FROM discovery_log ORDER BY run_at DESC LIMIT 1;"
    )
    result = cur.fetchone()
    cur.close()
    conn.close()
    return result
	
