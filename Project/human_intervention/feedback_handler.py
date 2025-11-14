"""
Feedback Handler - Collects and processes farmer feedback on recommendations.
Enables continuous improvement through farmer input and satisfaction tracking.
"""

from typing import Dict, Any, List, Optional
from datetime import datetime
from utils.logger import setup_logger
from utils.database import execute_query, execute_insert, execute_update

logger = setup_logger(__name__)


class FeedbackHandler:
    """
    Manages farmer feedback collection and processing for farm recommendations.
    Tracks satisfaction, implementation outcomes, and continuous improvement.
    """

    def __init__(self):
        """Initialize the feedback handler."""
        logger.info("Feedback Handler initialized")
        self._initialize_feedback_tables()

    def _initialize_feedback_tables(self):
        """Create feedback tracking tables if they don't exist."""
        from utils.database import get_db_connection, close_db_connection

        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            # Farmer feedback table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS farmer_feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    farm_id INTEGER NOT NULL,
                    recommendation_id INTEGER,
                    feedback_type TEXT NOT NULL,
                    rating INTEGER,
                    content TEXT,
                    sentiment TEXT,
                    status TEXT DEFAULT 'received',
                    submitted_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    responded_date TIMESTAMP,
                    FOREIGN KEY (farm_id) REFERENCES farms(id)
                )
            """)

            # Implementation tracking table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS recommendation_implementation (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    farm_id INTEGER NOT NULL,
                    recommendation_id INTEGER,
                    recommendation_type TEXT NOT NULL,
                    implementation_status TEXT DEFAULT 'not_started',
                    started_date DATE,
                    completed_date DATE,
                    outcome_notes TEXT,
                    actual_yield_impact REAL,
                    lessons_learned TEXT,
                    FOREIGN KEY (farm_id) REFERENCES farms(id)
                )
            """)

            conn.commit()
            logger.debug("Feedback tables initialized")

        except Exception as e:
            logger.error(f"Error initializing feedback tables: {e}")
            if conn:
                conn.rollback()
        finally:
            if conn:
                close_db_connection(conn)

    def submit_feedback(
        self,
        farm_id: int,
        feedback_type: str,
        content: str,
        recommendation_id: int = None,
        rating: int = None
    ) -> Optional[int]:
        """
        Submit farmer feedback on a recommendation or service.

        Args:
            farm_id: Farm ID
            feedback_type: Type (general, recommendation, service, complaint)
            content: Feedback content
            recommendation_id: Related recommendation ID (optional)
            rating: Rating 1-5 (optional)

        Returns:
            Feedback ID if successful, None otherwise
        """
        logger.info(f"Submitting feedback from farm {farm_id}, type: {feedback_type}")

        # Validate rating if provided
        if rating is not None and (rating < 1 or rating > 5):
            logger.error("Invalid rating: must be between 1 and 5")
            return None

        # Determine sentiment based on rating
        sentiment = None
        if rating:
            if rating >= 4:
                sentiment = 'positive'
            elif rating == 3:
                sentiment = 'neutral'
            else:
                sentiment = 'negative'

        query = """
            INSERT INTO farmer_feedback
            (farm_id, recommendation_id, feedback_type, rating, content, sentiment)
            VALUES (?, ?, ?, ?, ?, ?)
        """

        params = (farm_id, recommendation_id, feedback_type, rating, content, sentiment)

        try:
            feedback_id = execute_insert(query, params)
            if feedback_id:
                logger.info(f"Feedback submitted successfully: ID {feedback_id}")
            return feedback_id
        except Exception as e:
            logger.error(f"Error submitting feedback: {e}")
            return None
