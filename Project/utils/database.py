"""
Database utilities for the Agriculture Intelligence System.
Manages SQLite database operations for farm management data.
"""

import sqlite3
import os
from typing import Optional, List, Dict, Any, Tuple
from config import settings
from .logger import setup_logger

logger = setup_logger(__name__)


def get_db_connection() -> sqlite3.Connection:
    """
    Establish and return a database connection with row factory.

    Returns:
        sqlite3.Connection: Active database connection
    """
    try:
        conn = sqlite3.connect(settings.DB_FILE)
        conn.row_factory = sqlite3.Row
        logger.debug(f"Database connection established: {settings.DB_FILE}")
        return conn
    except sqlite3.Error as e:
        logger.error(f"Database connection error: {e}")
        raise


def close_db_connection(connection: sqlite3.Connection) -> None:
    """
    Safely close a database connection.

    Args:
        connection: Database connection to close
    """
    if connection:
        connection.close()
        logger.debug("Database connection closed")


def initialize_agriculture_database() -> bool:
    """
    Initialize the agriculture management database with required schema.

    Creates tables for:
    - Farms (farm profiles and owner information)
    - Land Parcels (land holdings, soil types, acreage)
    - Crops (crop types, planting schedules, yields)
    - Livestock (animal inventory and production)
    - Equipment (machinery and tools)
    - Farm Goals (production targets, sustainability goals)
    - Sustainability Metrics (soil health, water usage, biodiversity)

    Returns:
        bool: True if successful, False otherwise
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Farms table - Farm profiles and owners
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS farms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farm_name TEXT NOT NULL,
                owner_name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                phone TEXT,
                farm_type TEXT DEFAULT 'mixed',
                total_acres REAL DEFAULT 0,
                location TEXT,
                climate_zone TEXT,
                date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Land Parcels - Detailed land holdings
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS land_parcels (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farm_id INTEGER NOT NULL,
                parcel_name TEXT NOT NULL,
                acreage REAL NOT NULL,
                land_use TEXT NOT NULL,
                soil_type TEXT,
                soil_ph REAL,
                organic_matter_percent REAL,
                drainage TEXT,
                irrigation_available BOOLEAN DEFAULT 0,
                last_soil_test_date DATE,
                date_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (farm_id) REFERENCES farms(id)
            )
        """)

        # Crops - Crop planning and production
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS crops (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farm_id INTEGER NOT NULL,
                parcel_id INTEGER,
                crop_name TEXT NOT NULL,
                variety TEXT,
                acres_planted REAL NOT NULL,
                planting_date DATE,
                expected_harvest_date DATE,
                actual_harvest_date DATE,
                expected_yield REAL,
                actual_yield REAL,
                yield_unit TEXT DEFAULT 'bushels',
                crop_status TEXT DEFAULT 'planned',
                notes TEXT,
                date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (farm_id) REFERENCES farms(id),
                FOREIGN KEY (parcel_id) REFERENCES land_parcels(id)
            )
        """)

        # Livestock - Animal inventory and production
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS livestock (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farm_id INTEGER NOT NULL,
                animal_type TEXT NOT NULL,
                breed TEXT,
                head_count INTEGER NOT NULL,
                purpose TEXT,
                average_weight REAL,
                production_metric TEXT,
                production_amount REAL,
                health_status TEXT DEFAULT 'healthy',
                notes TEXT,
                date_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (farm_id) REFERENCES farms(id)
            )
        """)

        # Equipment - Farm machinery and tools
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS equipment (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farm_id INTEGER NOT NULL,
                equipment_name TEXT NOT NULL,
                equipment_type TEXT NOT NULL,
                make_model TEXT,
                year_acquired INTEGER,
                purchase_price REAL,
                current_value REAL,
                condition TEXT DEFAULT 'good',
                maintenance_schedule TEXT,
                last_maintenance_date DATE,
                notes TEXT,
                date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (farm_id) REFERENCES farms(id)
            )
        """)

        # Farm Goals - Production and sustainability targets
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS farm_goals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farm_id INTEGER NOT NULL,
                goal_name TEXT NOT NULL,
                goal_category TEXT,
                target_metric TEXT NOT NULL,
                target_value REAL NOT NULL,
                current_value REAL DEFAULT 0,
                target_date DATE,
                priority TEXT DEFAULT 'medium',
                status TEXT DEFAULT 'active',
                notes TEXT,
                date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (farm_id) REFERENCES farms(id)
            )
        """)

        # Sustainability Metrics - Environmental tracking
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sustainability_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farm_id INTEGER NOT NULL,
                metric_type TEXT NOT NULL,
                metric_value REAL NOT NULL,
                metric_unit TEXT,
                measurement_date DATE NOT NULL,
                notes TEXT,
                date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (farm_id) REFERENCES farms(id)
            )
        """)

        # Financial Records - Farm income and expenses
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS financial_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farm_id INTEGER NOT NULL,
                record_type TEXT NOT NULL,
                category TEXT,
                amount REAL NOT NULL,
                description TEXT,
                transaction_date DATE NOT NULL,
                payment_method TEXT,
                date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (farm_id) REFERENCES farms(id)
            )
        """)

        # Advisors - Agricultural advisors and consultants
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS advisors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                organization TEXT,
                specialization TEXT,
                email TEXT,
                phone TEXT,
                date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Farm-Advisor Relationships
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS farm_advisors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farm_id INTEGER NOT NULL,
                advisor_id INTEGER NOT NULL,
                relationship_type TEXT,
                start_date DATE,
                status TEXT DEFAULT 'active',
                FOREIGN KEY (farm_id) REFERENCES farms(id),
                FOREIGN KEY (advisor_id) REFERENCES advisors(id)
            )
        """)

        conn.commit()
        logger.info("Agriculture database initialized successfully")
        return True

    except sqlite3.Error as e:
        logger.error(f"Database initialization error: {e}")
        if conn:
            conn.rollback()
        return False

    finally:
        close_db_connection(conn)


def execute_query(query: str, params: Optional[Tuple] = None) -> List[Dict[str, Any]]:
    """
    Execute a SELECT query and return results as list of dictionaries.

    Args:
        query: SQL SELECT query
        params: Query parameters (optional)

    Returns:
        List of dictionaries containing query results
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)

        rows = cursor.fetchall()
        results = [dict(row) for row in rows]

        logger.debug(f"Query executed: {len(results)} rows returned")
        return results

    except sqlite3.Error as e:
        logger.error(f"Query execution error: {e}")
        return []

    finally:
        close_db_connection(conn)


def execute_insert(query: str, params: Optional[Tuple] = None) -> Optional[int]:
    """
    Execute an INSERT query and return the last inserted row ID.

    Args:
        query: SQL INSERT query
        params: Query parameters (optional)

    Returns:
        Last inserted row ID or None if failed
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)

        conn.commit()
        lastrowid = cursor.lastrowid

        logger.debug(f"Insert executed: row ID {lastrowid}")
        return lastrowid

    except sqlite3.Error as e:
        logger.error(f"Insert execution error: {e}")
        if conn:
            conn.rollback()
        return None

    finally:
        close_db_connection(conn)


def execute_update(query: str, params: Optional[Tuple] = None) -> int:
    """
    Execute an UPDATE or DELETE query and return affected rows count.

    Args:
        query: SQL UPDATE/DELETE query
        params: Query parameters (optional)

    Returns:
        Number of affected rows
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)

        conn.commit()
        affected_rows = cursor.rowcount

        logger.debug(f"Update executed: {affected_rows} rows affected")
        return affected_rows

    except sqlite3.Error as e:
        logger.error(f"Update execution error: {e}")
        if conn:
            conn.rollback()
        return 0

    finally:
        close_db_connection(conn)
