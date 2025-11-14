"""
Test suite for Agriculture Intelligence System
Tests core functionality, database operations, and agent interactions.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'Project'))

import pytest
from utils.validators import validate_email, validate_farm_data, validate_crop_data, validate_numeric
from utils.database import initialize_agriculture_database, get_db_connection, close_db_connection


class TestValidators:
    """Test validation utilities."""

    def test_validate_email_valid(self):
        """Test email validation with valid emails."""
        is_valid, error = validate_email("farmer@example.com")
        assert is_valid is True
        assert error == ""

    def test_validate_email_invalid(self):
        """Test email validation with invalid emails."""
        is_valid, error = validate_email("invalid-email")
        assert is_valid is False
        assert "Invalid email format" in error

    def test_validate_email_empty(self):
        """Test email validation with empty email."""
        is_valid, error = validate_email("")
        assert is_valid is False
        assert "required" in error

    def test_validate_numeric_valid(self):
        """Test numeric validation with valid numbers."""
        is_valid, error = validate_numeric(100, min_val=0, max_val=1000)
        assert is_valid is True

    def test_validate_numeric_out_of_range(self):
        """Test numeric validation with out of range value."""
        is_valid, error = validate_numeric(1500, min_val=0, max_val=1000)
        assert is_valid is False

    def test_validate_farm_data_valid(self):
        """Test farm data validation with valid data."""
        farm_data = {
            "farm_name": "Test Farm",
            "owner_name": "John Doe",
            "email": "john@testfarm.com",
            "farm_type": "mixed",
            "total_acres": 100
        }
        is_valid, error = validate_farm_data(farm_data)
        assert is_valid is True

    def test_validate_farm_data_missing_field(self):
        """Test farm data validation with missing required field."""
        farm_data = {
            "farm_name": "Test Farm",
            "owner_name": "John Doe"
            # Missing email
        }
        is_valid, error = validate_farm_data(farm_data)
        assert is_valid is False
        assert "email" in error.lower()

    def test_validate_crop_data_valid(self):
        """Test crop data validation with valid data."""
        crop_data = {
            "farm_id": 1,
            "crop_name": "Corn",
            "acres_planted": 50,
            "crop_status": "planted"
        }
        is_valid, error = validate_crop_data(crop_data)
        assert is_valid is True

    def test_validate_crop_data_negative_acres(self):
        """Test crop data validation with negative acres."""
        crop_data = {
            "farm_id": 1,
            "crop_name": "Corn",
            "acres_planted": -10
        }
        is_valid, error = validate_crop_data(crop_data)
        assert is_valid is False


class TestDatabase:
    """Test database operations."""

    def test_database_initialization(self):
        """Test database initialization."""
        # Clean up any existing test database
        test_db = "test_agriculture.db"
        if os.path.exists(test_db):
            os.remove(test_db)

        # Override settings for testing
        from config import settings
        original_db = settings.DB_FILE
        settings.DB_FILE = test_db

        try:
            result = initialize_agriculture_database()
            assert result is True
            assert os.path.exists(test_db)
        finally:
            # Restore original settings
            settings.DB_FILE = original_db
            if os.path.exists(test_db):
                os.remove(test_db)

    def test_database_connection(self):
        """Test database connection."""
        test_db = "test_agriculture.db"
        if os.path.exists(test_db):
            os.remove(test_db)

        from config import settings
        original_db = settings.DB_FILE
        settings.DB_FILE = test_db

        try:
            initialize_agriculture_database()
            conn = get_db_connection()
            assert conn is not None
            close_db_connection(conn)
        finally:
            settings.DB_FILE = original_db
            if os.path.exists(test_db):
                os.remove(test_db)


class TestAgents:
    """Test AI agents."""

    def test_orchestrator_initialization(self):
        """Test that orchestrator initializes properly."""
        from agents import AgricultureOrchestrator

        orchestrator = AgricultureOrchestrator()
        assert orchestrator is not None
        assert orchestrator.assessment_agent is not None
        assert orchestrator.strategy_agent is not None
        assert orchestrator.sustainability_agent is not None
        assert orchestrator.legacy_agent is not None


class TestHumanIntervention:
    """Test human intervention components."""

    def test_approval_manager_initialization(self):
        """Test approval manager initialization."""
        from human_intervention import ApprovalManager

        test_db = "test_agriculture.db"
        if os.path.exists(test_db):
            os.remove(test_db)

        from config import settings
        original_db = settings.DB_FILE
        settings.DB_FILE = test_db

        try:
            initialize_agriculture_database()
            manager = ApprovalManager()
            assert manager is not None
        finally:
            settings.DB_FILE = original_db
            if os.path.exists(test_db):
                os.remove(test_db)

    def test_feedback_handler_initialization(self):
        """Test feedback handler initialization."""
        from human_intervention import FeedbackHandler

        test_db = "test_agriculture.db"
        if os.path.exists(test_db):
            os.remove(test_db)

        from config import settings
        original_db = settings.DB_FILE
        settings.DB_FILE = test_db

        try:
            initialize_agriculture_database()
            handler = FeedbackHandler()
            assert handler is not None
        finally:
            settings.DB_FILE = original_db
            if os.path.exists(test_db):
                os.remove(test_db)


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--html=test_report.html"])
