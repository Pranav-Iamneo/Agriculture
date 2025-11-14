"""
Approval Manager - Handles advisor approval workflows for farm recommendations.
Ensures human oversight for critical farm management decisions.
"""

from typing import Dict, Any, List, Optional
from datetime import datetime
from utils.logger import setup_logger
from utils.database import execute_query, execute_insert, execute_update

logger = setup_logger(__name__)


class ApprovalManager:
    """
    Manages approval workflows for farm management recommendations.
    Ensures advisor oversight before implementing significant farm strategies.
    """

    def __init__(self):
        """Initialize the approval manager."""
        logger.info("Approval Manager initialized")
        self._initialize_approval_tables()

    def _initialize_approval_tables(self):
        """Create approval tracking tables if they don't exist."""
        from utils.database import get_db_connection, close_db_connection

        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            # Approval requests table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS approval_requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    farm_id INTEGER NOT NULL,
                    advisor_id INTEGER,
                    request_type TEXT NOT NULL,
                    recommendation_summary TEXT NOT NULL,
                    full_recommendation TEXT,
                    estimated_investment REAL,
                    priority TEXT DEFAULT 'medium',
                    status TEXT DEFAULT 'pending',
                    submitted_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    reviewed_date TIMESTAMP,
                    reviewer_notes TEXT,
                    FOREIGN KEY (farm_id) REFERENCES farms(id),
                    FOREIGN KEY (advisor_id) REFERENCES advisors(id)
                )
            """)

            conn.commit()
            logger.debug("Approval tables initialized")

        except Exception as e:
            logger.error(f"Error initializing approval tables: {e}")
            if conn:
                conn.rollback()
        finally:
            if conn:
                close_db_connection(conn)

    def submit_for_approval(
        self,
        farm_id: int,
        request_type: str,
        recommendation_summary: str,
        full_recommendation: str = None,
        estimated_investment: float = None,
        priority: str = 'medium',
        advisor_id: int = None
    ) -> Optional[int]:
        """
        Submit a farm recommendation for advisor approval.

        Args:
            farm_id: Farm ID
            request_type: Type of recommendation (crop_strategy, sustainability, legacy, etc.)
            recommendation_summary: Brief summary of the recommendation
            full_recommendation: Complete recommendation details
            estimated_investment: Estimated financial investment required
            priority: Priority level (low, medium, high, critical)
            advisor_id: Specific advisor to route to (optional)

        Returns:
            Approval request ID if successful, None otherwise
        """
        logger.info(f"Submitting approval request for farm {farm_id}, type: {request_type}")

        query = """
            INSERT INTO approval_requests
            (farm_id, advisor_id, request_type, recommendation_summary,
             full_recommendation, estimated_investment, priority, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, 'pending')
        """

        params = (
            farm_id,
            advisor_id,
            request_type,
            recommendation_summary,
            full_recommendation,
            estimated_investment,
            priority
        )

        try:
            approval_id = execute_insert(query, params)
            if approval_id:
                logger.info(f"Approval request submitted successfully: ID {approval_id}")
            return approval_id
        except Exception as e:
            logger.error(f"Error submitting approval request: {e}")
            return None

    def approve_recommendation(
        self,
        approval_id: int,
        advisor_id: int,
        notes: str = None
    ) -> bool:
        """Approve a farm recommendation."""
        logger.info(f"Approving recommendation {approval_id} by advisor {advisor_id}")

        query = """
            UPDATE approval_requests
            SET status = 'approved',
                advisor_id = ?,
                reviewed_date = CURRENT_TIMESTAMP,
                reviewer_notes = ?
            WHERE id = ? AND status = 'pending'
        """

        params = (advisor_id, notes, approval_id)

        try:
            affected_rows = execute_update(query, params)
            if affected_rows > 0:
                logger.info(f"Recommendation {approval_id} approved successfully")
                return True
            else:
                logger.warning(f"No pending recommendation found with ID {approval_id}")
                return False
        except Exception as e:
            logger.error(f"Error approving recommendation: {e}")
            return False

    def get_pending_approvals(
        self,
        advisor_id: int = None,
        priority: str = None
    ) -> List[Dict[str, Any]]:
        """Retrieve pending approval requests."""
        logger.info("Retrieving pending approvals")

        conditions = ["status = 'pending'"]
        params = []

        if advisor_id:
            conditions.append("advisor_id = ?")
            params.append(advisor_id)

        if priority:
            conditions.append("priority = ?")
            params.append(priority)

        where_clause = " AND ".join(conditions)
        query = f"""
            SELECT * FROM approval_requests
            WHERE {where_clause}
            ORDER BY
                CASE priority
                    WHEN 'critical' THEN 1
                    WHEN 'high' THEN 2
                    WHEN 'medium' THEN 3
                    WHEN 'low' THEN 4
                END,
                submitted_date ASC
        """

        try:
            results = execute_query(query, tuple(params) if params else None)
            logger.info(f"Retrieved {len(results)} pending approvals")
            return results
        except Exception as e:
            logger.error(f"Error retrieving pending approvals: {e}")
            return []
