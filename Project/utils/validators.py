"""
Input validation utilities for the Agriculture Intelligence System.
Ensures data integrity and prevents invalid data from entering the system.
"""

import re
from typing import Dict, Any, Tuple
from datetime import datetime
from .logger import setup_logger

logger = setup_logger(__name__)


def validate_email(email: str) -> Tuple[bool, str]:
    """
    Validate email address format.

    Args:
        email: Email address to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not email:
        return False, "Email is required"

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        return False, "Invalid email format"

    return True, ""


def validate_farm_data(farm_data: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Validate farm profile data.

    Args:
        farm_data: Dictionary containing farm information

    Returns:
        Tuple of (is_valid, error_message)
    """
    required_fields = ['farm_name', 'owner_name', 'email']

    # Check required fields
    for field in required_fields:
        if field not in farm_data or not farm_data[field]:
            return False, f"Missing required field: {field}"

    # Validate email
    is_valid, error = validate_email(farm_data['email'])
    if not is_valid:
        return False, error

    # Validate farm type
    valid_types = ['crop', 'livestock', 'dairy', 'mixed', 'organic', 'specialty']
    if 'farm_type' in farm_data:
        if farm_data['farm_type'] not in valid_types:
            return False, f"Invalid farm_type. Must be one of: {', '.join(valid_types)}"

    # Validate total acres if provided
    if 'total_acres' in farm_data:
        is_valid, error = validate_numeric(farm_data['total_acres'], min_val=0)
        if not is_valid:
            return False, f"Invalid total_acres: {error}"

    return True, ""


def validate_crop_data(crop_data: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Validate crop planting data.

    Args:
        crop_data: Dictionary containing crop information

    Returns:
        Tuple of (is_valid, error_message)
    """
    required_fields = ['farm_id', 'crop_name', 'acres_planted']

    # Check required fields
    for field in required_fields:
        if field not in crop_data or crop_data[field] is None:
            return False, f"Missing required field: {field}"

    # Validate acres planted
    is_valid, error = validate_numeric(crop_data['acres_planted'], min_val=0)
    if not is_valid:
        return False, f"Invalid acres_planted: {error}"

    # Validate crop status
    valid_statuses = ['planned', 'planted', 'growing', 'harvested', 'failed']
    if 'crop_status' in crop_data:
        if crop_data['crop_status'] not in valid_statuses:
            return False, f"Invalid crop_status. Must be one of: {', '.join(valid_statuses)}"

    # Validate yield values if provided
    if 'expected_yield' in crop_data and crop_data['expected_yield'] is not None:
        is_valid, error = validate_numeric(crop_data['expected_yield'], min_val=0)
        if not is_valid:
            return False, f"Invalid expected_yield: {error}"

    if 'actual_yield' in crop_data and crop_data['actual_yield'] is not None:
        is_valid, error = validate_numeric(crop_data['actual_yield'], min_val=0)
        if not is_valid:
            return False, f"Invalid actual_yield: {error}"

    return True, ""


def validate_land_parcel(parcel_data: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Validate land parcel data.

    Args:
        parcel_data: Dictionary containing land parcel information

    Returns:
        Tuple of (is_valid, error_message)
    """
    required_fields = ['farm_id', 'parcel_name', 'acreage', 'land_use']

    # Check required fields
    for field in required_fields:
        if field not in parcel_data or parcel_data[field] is None:
            return False, f"Missing required field: {field}"

    # Validate acreage
    is_valid, error = validate_numeric(parcel_data['acreage'], min_val=0)
    if not is_valid:
        return False, f"Invalid acreage: {error}"

    # Validate land use
    valid_uses = [
        'cropland', 'pasture', 'woodland', 'fallow', 'conservation',
        'infrastructure', 'orchard', 'vineyard', 'greenhouse'
    ]
    if parcel_data['land_use'] not in valid_uses:
        return False, f"Invalid land_use. Must be one of: {', '.join(valid_uses)}"

    # Validate soil pH if provided
    if 'soil_ph' in parcel_data and parcel_data['soil_ph'] is not None:
        is_valid, error = validate_numeric(parcel_data['soil_ph'], min_val=0, max_val=14)
        if not is_valid:
            return False, f"Invalid soil_ph: {error}"

    # Validate organic matter percent if provided
    if 'organic_matter_percent' in parcel_data and parcel_data['organic_matter_percent'] is not None:
        is_valid, error = validate_numeric(parcel_data['organic_matter_percent'], min_val=0, max_val=100)
        if not is_valid:
            return False, f"Invalid organic_matter_percent: {error}"

    return True, ""


def validate_livestock_data(livestock_data: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Validate livestock inventory data.

    Args:
        livestock_data: Dictionary containing livestock information

    Returns:
        Tuple of (is_valid, error_message)
    """
    required_fields = ['farm_id', 'animal_type', 'head_count']

    # Check required fields
    for field in required_fields:
        if field not in livestock_data or livestock_data[field] is None:
            return False, f"Missing required field: {field}"

    # Validate head count
    is_valid, error = validate_numeric(livestock_data['head_count'], min_val=0)
    if not is_valid:
        return False, f"Invalid head_count: {error}"

    # Validate animal type
    valid_types = [
        'cattle', 'beef_cattle', 'dairy_cattle', 'pigs', 'chickens',
        'sheep', 'goats', 'horses', 'turkeys', 'ducks'
    ]
    if livestock_data['animal_type'] not in valid_types:
        return False, f"Invalid animal_type. Must be one of: {', '.join(valid_types)}"

    # Validate average weight if provided
    if 'average_weight' in livestock_data and livestock_data['average_weight'] is not None:
        is_valid, error = validate_numeric(livestock_data['average_weight'], min_val=0)
        if not is_valid:
            return False, f"Invalid average_weight: {error}"

    return True, ""


def validate_farm_goal(goal_data: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Validate farm goal data.

    Args:
        goal_data: Dictionary containing farm goal information

    Returns:
        Tuple of (is_valid, error_message)
    """
    required_fields = ['farm_id', 'goal_name', 'target_metric', 'target_value']

    # Check required fields
    for field in required_fields:
        if field not in goal_data or not goal_data[field]:
            return False, f"Missing required field: {field}"

    # Validate target value
    is_valid, error = validate_numeric(goal_data['target_value'], min_val=0)
    if not is_valid:
        return False, f"Invalid target_value: {error}"

    # Validate current value if provided
    if 'current_value' in goal_data and goal_data['current_value'] is not None:
        is_valid, error = validate_numeric(goal_data['current_value'], min_val=0)
        if not is_valid:
            return False, f"Invalid current_value: {error}"

    # Validate goal category
    valid_categories = [
        'production', 'sustainability', 'profitability', 'soil_health',
        'water_conservation', 'biodiversity', 'carbon_sequestration', 'succession'
    ]
    if 'goal_category' in goal_data:
        if goal_data['goal_category'] not in valid_categories:
            return False, f"Invalid goal_category. Must be one of: {', '.join(valid_categories)}"

    # Validate priority
    valid_priorities = ['low', 'medium', 'high', 'critical']
    if 'priority' in goal_data:
        if goal_data['priority'] not in valid_priorities:
            return False, f"Invalid priority. Must be one of: {', '.join(valid_priorities)}"

    return True, ""


def validate_numeric(
    value: Any,
    min_val: float = None,
    max_val: float = None
) -> Tuple[bool, str]:
    """
    Validate numeric value and range.

    Args:
        value: Value to validate
        min_val: Minimum allowed value (optional)
        max_val: Maximum allowed value (optional)

    Returns:
        Tuple of (is_valid, error_message)
    """
    try:
        num_value = float(value)
    except (ValueError, TypeError):
        return False, "Value must be numeric"

    if min_val is not None and num_value < min_val:
        return False, f"Value must be >= {min_val}"

    if max_val is not None and num_value > max_val:
        return False, f"Value must be <= {max_val}"

    return True, ""


def validate_date(date_str: str) -> Tuple[bool, str]:
    """
    Validate date string format (YYYY-MM-DD).

    Args:
        date_str: Date string to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not date_str:
        return False, "Date is required"

    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True, ""
    except ValueError:
        return False, "Invalid date format. Use YYYY-MM-DD"
