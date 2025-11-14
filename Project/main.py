"""
Agriculture Intelligence System - Main Application
Multi-interface farm management platform with AI-powered insights.

Supports:
- Streamlit Web UI
- FastAPI REST API
- Command Line Interface
"""

import sys
import argparse
from typing import Dict, Any
from config import settings
from utils import initialize_agriculture_database, setup_logger
from agents.orchestrator import AgricultureOrchestrator
from human_intervention import ApprovalManager, FeedbackHandler

logger = setup_logger(__name__)


# ===== SAMPLE DATA GENERATORS =====

def get_sample_farm_data(farm_id: str = "F001") -> Dict[str, Any]:
    """Generate sample farm data for demonstrations."""

    profiles = {
        "F001": {
            "id": 1,
            "farm_name": "Green Valley Farm",
            "owner_name": "Sarah Johnson",
            "email": "sarah@greenvalleyfarm.com",
            "phone": "(555) 123-4567",
            "farm_type": "mixed",
            "total_land_acres": 450,
            "owned_land_acres": 350,
            "leased_land_acres": 100,
            "location": "Iowa, Midwest USA",
            "climate_zone": "USDA Zone 5",
            "years_operation": 25,
            "years_in_family": 3,
            "farmer_age": 52,
            "farm_value": 3500000,
            "equipment_value": 450000,
            "land_breakdown": {
                "cropland": 300,
                "pasture": 80,
                "woodland": 50,
                "conservation": 15,
                "infrastructure": 5
            },
            "current_crops": [
                {"name": "Corn", "acres": 180},
                {"name": "Soybeans", "acres": 120}
            ],
            "annual_production": {
                "corn": {"amount": 27000, "unit": "bushels"},
                "soybeans": {"amount": 4800, "unit": "bushels"}
            },
            "livestock_count": {
                "beef_cattle": 50,
                "chickens": 100
            },
            "soil_type": "Silt loam",
            "soil_ph": 6.5,
            "soil_organic_matter": "3.5%",
            "soil_health_score": 7,
            "water_sources": "Well and pond",
            "irrigation_systems": "Center pivot on 60 acres",
            "irrigation_type": "Center pivot",
            "growing_season_days": 170,
            "water_availability": "Adequate",
            "tillage_method": "Reduced tillage",
            "cover_cropping": "Winter rye on 50 acres",
            "pest_management": "Integrated Pest Management (IPM)",
            "water_conservation_level": "Moderate",
            "energy_efficiency": "Standard",
            "biodiversity_level": "Medium",
            "infrastructure": "Machine shed, grain bins, barn",
            "equipment_list": "2 tractors, combine harvester, planter, sprayer",
            "labor_availability": "Family + 2 seasonal workers",
            "operating_budget": 180000,
            "primary_markets": ["Local cooperative", "Regional grain elevator"],
            "market_distance": "15 miles to cooperative",
            "storage_capacity": "15,000 bushels on-farm",
            "farm_goals": [
                {"name": "Increase corn yield by 10%", "target": "165 bushels/acre", "timeline": "3 years"},
                {"name": "Improve soil health score to 9", "target": "9/10", "timeline": "5 years"},
                {"name": "Reduce fertilizer costs by 15%", "target": "$15,000 savings", "timeline": "2 years"}
            ],
            "legacy_goals": [
                "Transfer farm to daughter successfully",
                "Establish conservation easement on woodland",
                "Build reputation for sustainable farming"
            ],
            "climate_challenges": ["Spring flooding", "Summer drought", "Early frost"],
            "environmental_concerns": ["Soil erosion on slopes", "Nutrient runoff to creek"],
            "sustainability_goals": ["Build soil organic matter", "Reduce chemical inputs", "Enhance biodiversity"],
            "succession_plan": "Informal discussions with daughter",
            "identified_successors": "Daughter (age 28, ag degree)",
            "next_gen_interest": "High - daughter working on farm",
            "successor_training": "5 years hands-on experience",
            "family_structure": "Married with 2 adult children",
            "community_involvement": "County Farm Bureau member",
            "educational_programs": "Host school farm tours annually",
            "conservation_interest": "Strong - 15 acres in CRP",
            "succession_concerns": ["Estate taxes", "Fair treatment of non-farming son"]
        },
        "F002": {
            "id": 2,
            "farm_name": "Riverside Organic Farm",
            "owner_name": "Michael Chen",
            "email": "michael@riversideorganicfarm.com",
            "phone": "(555) 987-6543",
            "farm_type": "organic",
            "total_land_acres": 120,
            "owned_land_acres": 120,
            "leased_land_acres": 0,
            "location": "California, Central Valley",
            "climate_zone": "USDA Zone 9",
            "years_operation": 12,
            "years_in_family": 1,
            "farmer_age": 38,
            "farm_value": 2800000,
            "equipment_value": 180000,
            "land_breakdown": {
                "cropland": 90,
                "orchard": 20,
                "conservation": 8,
                "infrastructure": 2
            },
            "current_crops": [
                {"name": "Organic Vegetables", "acres": 45},
                {"name": "Strawberries", "acres": 25},
                {"name": "Herbs", "acres": 20}
            ],
            "annual_production": {
                "vegetables": {"amount": 200, "unit": "tons"},
                "strawberries": {"amount": 50, "unit": "tons"},
                "herbs": {"amount": 15, "unit": "tons"}
            },
            "livestock_count": {},
            "soil_type": "Sandy loam",
            "soil_ph": 7.0,
            "soil_organic_matter": "5.2%",
            "soil_health_score": 9,
            "water_sources": "Irrigation district",
            "irrigation_systems": "Drip irrigation on all cropland",
            "irrigation_type": "Drip irrigation",
            "growing_season_days": 280,
            "water_availability": "Limited - allocated",
            "tillage_method": "No-till",
            "cover_cropping": "Year-round cover crops",
            "pest_management": "Organic - beneficial insects",
            "water_conservation_level": "High",
            "energy_efficiency": "High - solar panels",
            "biodiversity_level": "High",
            "infrastructure": "Greenhouse, packing shed, cold storage",
            "equipment_list": "Small tractor, transplanter, drip system",
            "labor_availability": "Family + 8 year-round workers",
            "operating_budget": 320000,
            "primary_markets": ["Farmers markets", "CSA", "Restaurants"],
            "market_distance": "20 miles to farmers markets",
            "storage_capacity": "Cold storage for 20 tons",
            "farm_goals": [
                {"name": "Expand CSA membership by 50%", "target": "300 members", "timeline": "2 years"},
                {"name": "Achieve carbon neutrality", "target": "Net zero emissions", "timeline": "4 years"},
                {"name": "Add value-added products", "target": "$50,000 revenue", "timeline": "3 years"}
            ],
            "legacy_goals": [
                "Build model for sustainable organic farming",
                "Create educational farm program",
                "Preserve farmland from development"
            ],
            "climate_challenges": ["Drought", "Water restrictions", "Heat waves"],
            "environmental_concerns": ["Water scarcity", "Soil salinity"],
            "sustainability_goals": ["Zero waste operation", "Renewable energy", "Water recycling"],
            "succession_plan": "Open to employee ownership model",
            "identified_successors": "None - first generation",
            "next_gen_interest": "None - no children yet",
            "successor_training": "Training key employees",
            "family_structure": "Married, no children",
            "community_involvement": "Organic farming association board",
            "educational_programs": "Monthly farm workshops",
            "conservation_interest": "Very strong - organic certified",
            "succession_concerns": ["No family successor", "Preserving organic practices"]
        }
    }

    return profiles.get(farm_id, profiles["F001"])


# ===== STREAMLIT WEB INTERFACE =====

def render_streamlit_ui():
    """Launch the Streamlit web interface."""
    try:
        import streamlit as st
        import pandas as pd
        import plotly.express as px
    except ImportError:
        logger.error("Streamlit or visualization libraries not installed")
        print("Error: Please install streamlit, pandas, and plotly")
        print("Run: pip install -r requirements.txt")
        return

    # Page configuration
    st.set_page_config(
        page_title="Agriculture Intelligence System",
        page_icon="🌾",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Custom CSS
    st.markdown("""
        <style>
        .main-header {
            font-size: 2.5rem;
            font-weight: bold;
            background: linear-gradient(135deg, #43a047 0%, #66bb6a 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 1rem;
        }
        .metric-card {
            background: linear-gradient(135deg, #43a047 0%, #66bb6a 100%);
            padding: 1.5rem;
            border-radius: 10px;
            color: white;
            text-align: center;
        }
        </style>
    """, unsafe_allow_html=True)

    # Sidebar navigation
    st.sidebar.markdown("<h1 style='text-align: center;'>🌾 Agriculture Intelligence</h1>", unsafe_allow_html=True)
    st.sidebar.markdown("---")

    page = st.sidebar.selectbox(
        "Navigate",
        ["Dashboard", "Farm Assessment", "Crop Strategy", "Sustainability Planning",
         "Legacy Planning", "Comprehensive Review", "Farm Management", "Settings"]
    )

    # Farm selector
    farm_id = st.sidebar.selectbox(
        "Select Farm",
        ["F001 - Green Valley Farm", "F002 - Riverside Organic Farm"],
        key="farm_selector"
    )
    farm_code = farm_id.split(" - ")[0]

    # Initialize components
    if 'orchestrator' not in st.session_state:
        st.session_state.orchestrator = AgricultureOrchestrator()
        st.session_state.approval_mgr = ApprovalManager()
        st.session_state.feedback_handler = FeedbackHandler()

    orchestrator = st.session_state.orchestrator
    farm_data = get_sample_farm_data(farm_code)

    # ===== PAGE: DASHBOARD =====
    if page == "Dashboard":
        st.markdown("<div class='main-header'>Agriculture Intelligence Dashboard</div>", unsafe_allow_html=True)

        # Farm overview
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Land", f"{farm_data['total_land_acres']} acres")
        with col2:
            st.metric("Farm Value", f"${farm_data['farm_value']:,.0f}")
        with col3:
            st.metric("Soil Health", f"{farm_data['soil_health_score']}/10")
        with col4:
            st.metric("Farm Type", farm_data['farm_type'].title())

        st.markdown("---")

        # Land use and production charts
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Land Use Distribution")
            land_df = pd.DataFrame([
                {"Land Use": k.replace('_', ' ').title(), "Acres": v}
                for k, v in farm_data['land_breakdown'].items()
            ])
            fig = px.pie(land_df, values='Acres', names='Land Use',
                        title='Land Allocation', hole=0.4)
            st.plotly_chart(fig, width='stretch')

        with col2:
            st.subheader("Current Crops")
            crops_df = pd.DataFrame(farm_data['current_crops'])
            fig = px.bar(crops_df, x='acres', y='name', orientation='h',
                        title='Crop Acreage', labels={'acres': 'Acres', 'name': 'Crop'})
            st.plotly_chart(fig, width='stretch')

        # Farm goals progress
        st.subheader("Farm Goals Progress")
        for goal in farm_data['farm_goals']:
            st.write(f"**{goal['name']}** - Target: {goal['target']} by {goal['timeline']}")
            st.progress(0.6)  # Demo progress

    # ===== PAGE: FARM ASSESSMENT =====
    elif page == "Farm Assessment":
        st.markdown("<div class='main-header'>Comprehensive Farm Assessment</div>", unsafe_allow_html=True)

        st.info(f"**Farm:** {farm_data['farm_name']} | **Total Acres:** {farm_data['total_land_acres']}")

        if st.button("🔍 Generate Farm Assessment", type="primary"):
            with st.spinner("AI agents analyzing your farm operations..."):
                assessment = orchestrator.assess_farm(farm_data)
                st.markdown("### AI-Powered Farm Assessment")
                st.markdown(assessment)

    # ===== PAGE: CROP STRATEGY =====
    elif page == "Crop Strategy":
        st.markdown("<div class='main-header'>Crop Planning & Strategy</div>", unsafe_allow_html=True)

        st.info(f"**Farm:** {farm_data['farm_name']} | **Cropland:** {farm_data['land_breakdown'].get('cropland', 0)} acres")

        if st.button("📈 Develop Crop Strategy", type="primary"):
            with st.spinner("AI strategist developing customized crop plan..."):
                strategy = orchestrator.develop_crop_strategy(farm_data)
                st.markdown("### Personalized Crop Strategy")
                st.markdown(strategy)

                # Approval workflow
                st.markdown("---")
                st.subheader("Advisor Approval Required")
                if st.button("📋 Submit for Advisor Review"):
                    approval_id = st.session_state.approval_mgr.submit_for_approval(
                        farm_id=farm_data['id'],
                        request_type="crop_strategy",
                        recommendation_summary="AI-generated crop planning strategy",
                        full_recommendation=strategy,
                        priority="high"
                    )
                    if approval_id:
                        st.success(f"Submitted for approval! Tracking ID: {approval_id}")

    # ===== PAGE: SUSTAINABILITY PLANNING =====
    elif page == "Sustainability Planning":
        st.markdown("<div class='main-header'>Sustainability & Conservation Planning</div>", unsafe_allow_html=True)

        st.info(f"**Farm:** {farm_data['farm_name']} | **Current Soil Health:** {farm_data['soil_health_score']}/10")

        if st.button("🌱 Analyze Sustainability", type="primary"):
            with st.spinner("AI specialist analyzing sustainability opportunities..."):
                sustainability = orchestrator.analyze_sustainability(farm_data)
                st.markdown("### Sustainability Strategy")
                st.markdown(sustainability)

        # Display current concerns
        st.markdown("---")
        st.subheader("Environmental Concerns")
        for concern in farm_data.get('environmental_concerns', []):
            st.warning(f"⚠️ {concern}")

    # ===== PAGE: LEGACY PLANNING =====
    elif page == "Legacy Planning":
        st.markdown("<div class='main-header'>Farm Succession & Legacy Planning</div>", unsafe_allow_html=True)

        st.info(f"**Farm:** {farm_data['farm_name']} | **Farm Value:** ${farm_data['farm_value']:,.0f}")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Years in Family", farm_data.get('years_in_family', 'First generation'))
        with col2:
            st.metric("Succession Plan", farm_data.get('succession_plan', 'None'))

        if st.button("🏛️ Create Legacy Plan", type="primary"):
            with st.spinner("AI architect designing comprehensive legacy plan..."):
                legacy = orchestrator.create_legacy_plan(farm_data)
                st.markdown("### Comprehensive Legacy Plan")
                st.markdown(legacy)

    # ===== PAGE: COMPREHENSIVE REVIEW =====
    elif page == "Comprehensive Review":
        st.markdown("<div class='main-header'>Comprehensive Farm Review</div>", unsafe_allow_html=True)

        st.warning("⏱️ This process uses all 4 AI agents and may take several minutes.")

        if st.button("🚀 Launch Full Farm Review", type="primary"):
            progress_bar = st.progress(0)
            status_text = st.empty()

            status_text.text("Assessing farm operations...")
            progress_bar.progress(25)
            assessment = orchestrator.assess_farm(farm_data)

            status_text.text("Developing crop strategy...")
            progress_bar.progress(50)
            strategy = orchestrator.develop_crop_strategy(farm_data)

            status_text.text("Analyzing sustainability...")
            progress_bar.progress(75)
            sustainability = orchestrator.analyze_sustainability(farm_data)

            status_text.text("Creating legacy plan...")
            progress_bar.progress(90)
            legacy = orchestrator.create_legacy_plan(farm_data)

            progress_bar.progress(100)
            status_text.text("Review complete!")

            # Display all results
            tabs = st.tabs(["Assessment", "Strategy", "Sustainability", "Legacy"])

            with tabs[0]:
                st.markdown(assessment)

            with tabs[1]:
                st.markdown(strategy)

            with tabs[2]:
                st.markdown(sustainability)

            with tabs[3]:
                st.markdown(legacy)

    # ===== PAGE: FARM MANAGEMENT =====
    elif page == "Farm Management":
        st.markdown("<div class='main-header'>Farm Management Tools</div>", unsafe_allow_html=True)

        st.info(f"Managing: {farm_data['farm_name']}")

        st.subheader("Livestock")
        st.write(farm_data.get("livestock_count", {}))

        st.subheader("Equipment List")
        st.write(farm_data.get("equipment_list", "No equipment listed."))

        st.subheader("Labor Availability")
        st.write(farm_data.get("labor_availability", "Not provided."))

        st.subheader("Storage Capacity")
        st.write(farm_data.get("storage_capacity", "Unknown"))

        st.markdown("---")
        st.subheader("AI Farm Management Suggestions")

        if st.button("⚙️ Generate Management Recommendations", type="primary"):
            with st.spinner("AI analyzing farm management operations..."):
                recommendations = orchestrator.manage_farm_operations(farm_data)
                st.markdown("### AI Farm Management Recommendations")
                st.markdown(recommendations)

    # ===== PAGE: SETTINGS =====
    elif page == "Settings":
        st.markdown("<div class='main-header'>System Settings</div>", unsafe_allow_html=True)

        st.subheader("Configuration")
        st.write(f"**Application:** {settings.APP_NAME}")
        st.write(f"**Version:** {settings.APP_VERSION}")
        st.write(f"**AI Model:** {settings.AGENT_MODEL}")

        st.markdown("---")
        st.subheader("Database Management")
        if st.button("Initialize Database"):
            if initialize_agriculture_database():
                st.success("Database initialized successfully!")
            else:
                st.error("Database initialization failed")


# ===== FASTAPI REST API =====

def run_api_server():
    """Launch the FastAPI REST API server."""
    try:
        from fastapi import FastAPI, HTTPException
        from pydantic import BaseModel
        import uvicorn
    except ImportError:
        logger.error("FastAPI or uvicorn not installed")
        print("Error: Please install FastAPI and uvicorn")
        return

    app = FastAPI(title="Agriculture Intelligence API", version=settings.APP_VERSION)

    # Request models
    class FarmAssessmentRequest(BaseModel):
        farm_id: str

    @app.get("/")
    async def root():
        return {"message": "Agriculture Intelligence API", "version": settings.APP_VERSION}

    @app.post("/assess-farm")
    async def assess_farm(request: FarmAssessmentRequest):
        try:
            farm_data = get_sample_farm_data(request.farm_id)
            orchestrator = AgricultureOrchestrator()
            result = orchestrator.assess_farm(farm_data)
            return {"farm_id": request.farm_id, "assessment": result}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    logger.info(f"Starting API server on {settings.API_HOST}:{settings.API_PORT}")
    uvicorn.run(app, host=settings.API_HOST, port=settings.API_PORT)


# ===== COMMAND LINE INTERFACE =====

def run_cli():
    """Launch the command-line interface."""
    print("\n" + "="*60)
    print("🌾 AGRICULTURE INTELLIGENCE SYSTEM - CLI")
    print("="*60 + "\n")

    # Initialize database
    print("Initializing database...")
    if initialize_agriculture_database():
        print("✅ Database ready\n")
    else:
        print("❌ Database initialization failed\n")

    orchestrator = AgricultureOrchestrator()

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Farm Assessment")
        print("2. Crop Strategy")
        print("3. Sustainability Analysis")
        print("4. Legacy Planning")
        print("5. Comprehensive Review")
        print("6. Exit")

        choice = input("\nSelect option (1-6): ").strip()

        if choice == "6":
            print("\nThank you for using Agriculture Intelligence System!")
            break

        farm_id = input("Enter farm ID (F001/F002) [F001]: ").strip() or "F001"
        farm_data = get_sample_farm_data(farm_id)

        print(f"\nFarm: {farm_data['farm_name']}")
        print(f"Total Acres: {farm_data['total_land_acres']}\n")

        if choice == "1":
            print("Generating farm assessment...\n")
            result = orchestrator.assess_farm(farm_data)
            print(result)
        elif choice == "2":
            print("Developing crop strategy...\n")
            result = orchestrator.develop_crop_strategy(farm_data)
            print(result)
        elif choice == "3":
            print("Analyzing sustainability...\n")
            result = orchestrator.analyze_sustainability(farm_data)
            print(result)
        elif choice == "4":
            print("Creating legacy plan...\n")
            result = orchestrator.create_legacy_plan(farm_data)
            print(result)
        elif choice == "5":
            print("Running comprehensive review (this may take a few minutes)...\n")
            results = orchestrator.comprehensive_farm_review(farm_data)
            print("\n=== ASSESSMENT ===")
            print(results['assessment'])
            print("\n=== STRATEGY ===")
            print(results['strategy'])
            print("\n=== SUSTAINABILITY ===")
            print(results['sustainability'])
            print("\n=== LEGACY ===")
            print(results['legacy'])
        else:
            print("Invalid option")

        input("\nPress Enter to continue...")


# ===== MAIN ENTRY POINT =====

def main():
    """Main entry point for the Agriculture Intelligence System."""
    parser = argparse.ArgumentParser(description="Agriculture Intelligence System")
    parser.add_argument("--mode", choices=["web", "api", "cli"], default="web",
                      help="Launch mode: web (Streamlit), api (FastAPI), or cli")

    args = parser.parse_args()

    logger.info(f"Starting Agriculture Intelligence System in {args.mode} mode")

    if args.mode == "web":
        render_streamlit_ui()
    elif args.mode == "api":
        run_api_server()
    elif args.mode == "cli":
        run_cli()


if __name__ == "__main__":
    # When run via streamlit, it doesn't use command line args
    if "streamlit" in sys.modules:
        render_streamlit_ui()
    else:
        main()
