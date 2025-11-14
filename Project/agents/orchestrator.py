print("\nUSING ORCHESTRATOR FILE:", __file__, "\n")

"""
Agriculture Orchestrator - Coordinates multiple AI agents for comprehensive farm management.
Manages workflow between farm assessment, crop strategy, sustainability, and legacy planning agents.
"""

from typing import Dict, Any, Optional
from .farm_assessment_agent import farm_assessment_agent
from .crop_strategy_agent import crop_strategy_agent
from .sustainability_planning_agent import sustainability_planning_agent
from .agricultural_legacy_agent import agricultural_legacy_agent
from utils.logger import setup_logger

logger = setup_logger(__name__)


class AgricultureOrchestrator:
    """
    Orchestrates multiple AI agents to provide comprehensive farm management insights.
    Coordinates workflow between assessment, strategy, sustainability, and legacy planning.
    """

    def __init__(self):
        """Initialize the agriculture orchestrator with all specialized agents."""
        self.assessment_agent = farm_assessment_agent
        self.strategy_agent = crop_strategy_agent
        self.sustainability_agent = sustainability_planning_agent
        self.legacy_agent = agricultural_legacy_agent
        logger.info("Agriculture Orchestrator initialized with 4 specialized agents")

    def assess_farm(self, farm_data: Dict[str, Any]) -> str:
        """
        Perform comprehensive farm assessment using the Farm Assessment Agent.

        Args:
            farm_data: Dictionary containing farm information including:
                - total_land_acres: Total farm acreage
                - land_breakdown: Dictionary of land use by type
                - equipment_value: Total equipment value
                - livestock_count: Livestock inventory
                - annual_production: Production metrics

        Returns:
            Comprehensive farm assessment report
        """
        logger.info("Starting farm assessment")

        prompt = f"""
        Conduct a comprehensive farm assessment for a farm with the following profile:

        **Farm Overview:**
        - Total Land: {farm_data.get('total_land_acres', 0):,.2f} acres
        - Farm Type: {farm_data.get('farm_type', 'Mixed farming')}
        - Location/Region: {farm_data.get('location', 'Not specified')}
        - Years in Operation: {farm_data.get('years_operation', 'Not specified')}

        **Land Use Breakdown:**
        {self._format_land_breakdown(farm_data.get('land_breakdown', {}))}

        **Assets & Infrastructure:**
        - Equipment Value: ${farm_data.get('equipment_value', 0):,.2f}
        - Buildings/Infrastructure: {farm_data.get('infrastructure', 'Not specified')}
        - Irrigation Systems: {farm_data.get('irrigation_systems', 'Not specified')}

        **Production Capacity:**
        {self._format_production(farm_data.get('annual_production', {}))}

        **Livestock (if applicable):**
        {self._format_livestock(farm_data.get('livestock_count', {}))}

        **Soil & Environmental:**
        - Soil Type: {farm_data.get('soil_type', 'Not specified')}
        - Water Sources: {farm_data.get('water_sources', 'Not specified')}
        - Climate Zone: {farm_data.get('climate_zone', 'Not specified')}

        Please provide a detailed assessment including:
        1. Overall farm composition and resource analysis
        2. Land use efficiency and productivity assessment
        3. Asset condition and modernization needs
        4. Production capacity and yield evaluation
        5. Key strengths and areas for improvement
        6. Immediate recommendations for enhancement
        """

        try:
            response = self.assessment_agent.run(prompt)
            logger.info("Farm assessment completed successfully")
            return response.content
        except Exception as e:
            logger.error(f"Error in farm assessment: {e}")
            return f"Error performing farm assessment: {str(e)}"
    
    def manage_farm_operations(self, farm_data: Dict[str, Any]) -> str:
        """
        Provide AI-generated operational management recommendations.
        Covers labor, equipment, scheduling, storage, logistics, livestock, etc.
        """
        logger.info("Generating farm management recommendations")

        prompt = f"""
            You are a professional Farm Operations Manager.

            Analyze the following farm and provide **practical, actionable farm management recommendations**.

            Farm Name: {farm_data.get('farm_name')}
            Farm Type: {farm_data.get('farm_type')}
            Total Acres: {farm_data.get('total_land_acres')}
            Current Crops: {self._format_current_crops(farm_data.get('current_crops', []))}
            Equipment List: {farm_data.get('equipment_list')}
            Labor Availability: {farm_data.get('labor_availability')}
            Storage Capacity: {farm_data.get('storage_capacity')}
            Livestock: {self._format_livestock(farm_data.get('livestock_count', {}))}

            Provide:
            1. Equipment maintenance & scheduling recommendations  
            2. Labor allocation improvements  
            3. Machinery, irrigation & operations efficiency  
            4. Livestock feeding, rotation, or health management (if applicable)  
            5. Supply chain & harvest logistics  
            6. Cost-saving opportunities  
            7. A 30-day operations plan  
            """

        try:
            # Use the same crop strategy agent for now (or create a dedicated agent later)
            response = self.strategy_agent.run(prompt)
            return response.content
        except Exception as e:
            logger.error(f"Error in manage_farm_operations: {e}")
            return f"Error generating farm management recommendations: {str(e)}"


    def develop_crop_strategy(self, farm_data: Dict[str, Any]) -> str:
        """
        Develop personalized crop planning and optimization strategy.

        Args:
            farm_data: Dictionary containing farm information including:
                - current_crops: Current crop mix
                - farm_goals: Production and financial goals
                - market_access: Available markets
                - soil_health: Soil test results

        Returns:
            Comprehensive crop strategy recommendations
        """
        logger.info("Developing crop strategy")

        prompt = f"""
        Develop a comprehensive crop strategy for a farm with the following profile:

        **Farm Profile:**
        - Farm Size: {farm_data.get('total_land_acres', 0):,.2f} acres
        - Climate Zone: {farm_data.get('climate_zone', 'Not specified')}
        - Growing Season: {farm_data.get('growing_season_days', 'Not specified')} days
        - Soil Type: {farm_data.get('soil_type', 'Not specified')}
        - Water Availability: {farm_data.get('water_availability', 'Adequate')}

        **Current Crops:**
        {self._format_current_crops(farm_data.get('current_crops', []))}

        **Farm Goals:**
        {self._format_goals(farm_data.get('farm_goals', []))}

        **Market Access:**
        - Primary Markets: {', '.join(farm_data.get('primary_markets', ['Local wholesale']))}
        - Market Distance: {farm_data.get('market_distance', 'Not specified')}
        - Storage Capacity: {farm_data.get('storage_capacity', 'Not specified')}

        **Soil Health:**
        - Organic Matter: {farm_data.get('soil_organic_matter', 'Not tested')}
        - pH Level: {farm_data.get('soil_ph', 'Not tested')}
        - Nutrient Levels: {farm_data.get('soil_nutrients', 'Not tested')}

        **Resources:**
        - Equipment: {farm_data.get('equipment_list', 'Standard farm equipment')}
        - Labor: {farm_data.get('labor_availability', 'Family labor')}
        - Budget: ${farm_data.get('operating_budget', 0):,.2f}

        Please provide:
        1. Optimal crop selection and diversification recommendations
        2. Multi-year crop rotation plan
        3. Planting and harvest schedule optimization
        4. Input optimization (seeds, fertilizer, irrigation)
        5. Market timing and revenue optimization strategies
        6. Technology and precision agriculture recommendations
        7. Implementation roadmap with priorities and timelines
        """

        try:
            response = self.strategy_agent.run(prompt)
            logger.info("Crop strategy developed successfully")
            return response.content
        except Exception as e:
            logger.error(f"Error developing crop strategy: {e}")
            return f"Error developing crop strategy: {str(e)}"

    def analyze_sustainability(self, farm_data: Dict[str, Any]) -> str:
        """
        Analyze farm sustainability and environmental stewardship needs.

        Args:
            farm_data: Dictionary containing farm and environmental information

        Returns:
            Sustainability recommendations and conservation strategies
        """
        logger.info("Analyzing farm sustainability")

        prompt = f"""
        Analyze sustainability needs for a farm with the following profile:

        **Farm Information:**
        - Farm Size: {farm_data.get('total_land_acres', 0):,.2f} acres
        - Farm Type: {farm_data.get('farm_type', 'Mixed farming')}
        - Region: {farm_data.get('location', 'Not specified')}
        - Climate Challenges: {', '.join(farm_data.get('climate_challenges', ['Drought']))}

        **Current Practices:**
        - Tillage Method: {farm_data.get('tillage_method', 'Conventional tillage')}
        - Cover Cropping: {farm_data.get('cover_cropping', 'None')}
        - Irrigation Type: {farm_data.get('irrigation_type', 'None')}
        - Pest Management: {farm_data.get('pest_management', 'Conventional')}

        **Resource Status:**
        - Soil Health Score: {farm_data.get('soil_health_score', 'Not assessed')}/10
        - Water Conservation: {farm_data.get('water_conservation_level', 'Basic')}
        - Energy Efficiency: {farm_data.get('energy_efficiency', 'Standard')}
        - Biodiversity Level: {farm_data.get('biodiversity_level', 'Low')}

        **Environmental Concerns:**
        {self._format_list(farm_data.get('environmental_concerns', ['Soil erosion', 'Water scarcity']))}

        **Sustainability Goals:**
        {self._format_list(farm_data.get('sustainability_goals', ['Improve soil health']))}

        Please provide:
        1. Soil health improvement and conservation strategies
        2. Water resource management and efficiency recommendations
        3. Biodiversity and ecosystem enhancement plans
        4. Climate resilience and adaptation strategies
        5. Energy efficiency and renewable energy opportunities
        6. Financial sustainability and risk management
        7. Certification opportunities and market access for sustainable products
        8. Measurable sustainability metrics and monitoring plan
        """

        try:
            response = self.sustainability_agent.run(prompt)
            logger.info("Sustainability analysis completed successfully")
            return response.content
        except Exception as e:
            logger.error(f"Error analyzing sustainability: {e}")
            return f"Error analyzing sustainability: {str(e)}"

    def create_legacy_plan(self, farm_data: Dict[str, Any]) -> str:
        """
        Create comprehensive farm succession and legacy planning strategy.

        Args:
            farm_data: Dictionary containing farm and family information

        Returns:
            Legacy planning recommendations including succession and asset transfer
        """
        logger.info("Creating farm legacy plan")

        prompt = f"""
        Develop a comprehensive legacy plan for a farm with the following profile:

        **Farm & Family Information:**
        - Farmer Age: {farm_data.get('farmer_age', 'Not specified')}
        - Farm Value: ${farm_data.get('farm_value', 0):,.2f}
        - Years in Family: {farm_data.get('years_in_family', 'First generation')}
        - Family Structure: {farm_data.get('family_structure', 'Not specified')}

        **Succession Status:**
        - Current Succession Plan: {farm_data.get('succession_plan', 'None')}
        - Identified Successors: {farm_data.get('identified_successors', 'None')}
        - Next Generation Interest: {farm_data.get('next_gen_interest', 'Unknown')}
        - Training in Place: {farm_data.get('successor_training', 'None')}

        **Farm Assets:**
        - Owned Land: {farm_data.get('owned_land_acres', 0):,.2f} acres
        - Leased Land: {farm_data.get('leased_land_acres', 0):,.2f} acres
        - Equipment Value: ${farm_data.get('equipment_value', 0):,.2f}
        - Livestock Value: ${farm_data.get('livestock_value', 0):,.2f}
        - Infrastructure: {farm_data.get('infrastructure_value', 'Not specified')}

        **Legacy Goals:**
        {self._format_goals(farm_data.get('legacy_goals', []))}

        **Community Role:**
        - Community Involvement: {farm_data.get('community_involvement', 'Not specified')}
        - Educational Programs: {farm_data.get('educational_programs', 'None')}
        - Conservation Interest: {farm_data.get('conservation_interest', 'Not specified')}

        **Concerns:**
        {self._format_list(farm_data.get('succession_concerns', ['Estate taxes', 'Family conflict']))}

        Please provide:
        1. Farm succession planning roadmap and timeline
        2. Tax-efficient farm transfer strategies
        3. Family governance and conflict resolution frameworks
        4. Land and asset protection mechanisms
        5. Knowledge and skill transfer programs
        6. Financial planning for retirement and transition
        7. Community legacy and conservation opportunities
        8. Alternative succession models (if no family successor)
        9. Professional advisor team requirements
        10. Implementation steps with priority actions
        """

        try:
            response = self.legacy_agent.run(prompt)
            logger.info("Legacy plan created successfully")
            return response.content
        except Exception as e:
            logger.error(f"Error creating legacy plan: {e}")
            return f"Error creating legacy plan: {str(e)}"

    def comprehensive_farm_review(self, farm_data: Dict[str, Any]) -> Dict[str, str]:
        """
        Perform a complete farm review using all four agents.

        Args:
            farm_data: Comprehensive farm and family data

        Returns:
            Dictionary with results from all four agents
        """
        logger.info("Starting comprehensive farm review")

        results = {
            'assessment': self.assess_farm(farm_data),
            'strategy': self.develop_crop_strategy(farm_data),
            'sustainability': self.analyze_sustainability(farm_data),
            'legacy': self.create_legacy_plan(farm_data)
        }

        logger.info("Comprehensive farm review completed")
        return results

    # Helper methods for formatting data

    def _format_land_breakdown(self, land_breakdown: Dict[str, float]) -> str:
        """Format land use breakdown for display."""
        if not land_breakdown:
            return "No land breakdown provided"

        lines = []
        for use_type, acres in land_breakdown.items():
            lines.append(f"- {use_type.replace('_', ' ').title()}: {acres:,.2f} acres")
        return '\n'.join(lines)

    def _format_production(self, production: Dict[str, Any]) -> str:
        """Format annual production for display."""
        if not production:
            return "No production data provided"

        lines = []
        for crop, data in production.items():
            if isinstance(data, dict):
                amount = data.get('amount', 0)
                unit = data.get('unit', 'units')
                lines.append(f"- {crop.title()}: {amount:,.2f} {unit}")
            else:
                lines.append(f"- {crop.title()}: {data}")
        return '\n'.join(lines)

    def _format_livestock(self, livestock: Dict[str, int]) -> str:
        """Format livestock inventory for display."""
        if not livestock:
            return "No livestock"

        lines = []
        for animal_type, count in livestock.items():
            lines.append(f"- {animal_type.replace('_', ' ').title()}: {count} head")
        return '\n'.join(lines)

    def _format_current_crops(self, crops: list) -> str:
        """Format current crops for display."""
        if not crops:
            return "No current crops specified"

        lines = []
        for crop in crops:
            if isinstance(crop, dict):
                name = crop.get('name', 'Unknown')
                acres = crop.get('acres', 0)
                lines.append(f"- {name}: {acres:,.2f} acres")
            else:
                lines.append(f"- {crop}")
        return '\n'.join(lines)

    def _format_goals(self, goals: list) -> str:
        """Format goals for display."""
        if not goals:
            return "No specific goals provided"

        lines = []
        for goal in goals:
            if isinstance(goal, dict):
                name = goal.get('name', 'Unnamed goal')
                target = goal.get('target', '')
                timeline = goal.get('timeline', 'No timeline')
                lines.append(f"- {name}: {target} by {timeline}")
            else:
                lines.append(f"- {goal}")
        return '\n'.join(lines)

    def _format_list(self, items: list) -> str:
        """Format a simple list for display."""
        if not items:
            return "None specified"
        return '\n'.join([f"- {item}" for item in items])


# Create singleton instance
agriculture_orchestrator = AgricultureOrchestrator()
