import streamlit as st
import folium
import streamlit.components.v1 as components

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION & SESSION STATE
# -----------------------------------------------------------------------------
st.set_page_config(page_title="GeoTrustX — Trust & Verification Layer", page_icon="🌍", layout="wide")

# Initialize session state for Load Balancing and Gamification
if 'route_load' not in st.session_state:
    st.session_state.route_load = {'Route A': 0, 'Route B': 0}
if 'user_points' not in st.session_state:
    st.session_state.user_points = 0

# -----------------------------------------------------------------------------
# 2. SIDEBAR NAVIGATION & CONTROLS
# -----------------------------------------------------------------------------
with st.sidebar:
    st.title("🌍 GeoTrustX")
    st.caption("🛡️ TRUST & VERIFICATION LAYER")
    st.markdown("---")
    
    selected_module = st.radio(
        "NAVIGATION MODULES",
        [
            "🏢 01 Overview",
            "📡 02 Source Ingestion",
            "🔄 03 Consistency Engine",
            "🎯 04 Confidence Engine",
            "⚙️ 05 Physics Validation",
            "⚖️ 06 Trust & Decision",
            "🗺️ 07 3D Trust Map",
            "🟢 08 Search & Directions",
            "🤖 09 AI Copilot"
        ],
        index=7  # Defaults to Module 08
    )
    
    st.markdown("---")
    # Enterprise Mode Toggle
    enterprise_mode = st.toggle("🏢 ENTERPRISE FLEET MODE", value=False)
    
    st.markdown("---")
    st.metric("🏆 GeoTrustX Points", f"{st.session_state.user_points} PTS")
    
    st.markdown("---")
    if st.button("🔄 Reset Demo Data"):
        st.session_state.route_load = {'Route A': 0, 'Route B': 0}
        st.session_state.user_points = 0
        st.rerun()

# -----------------------------------------------------------------------------
# 3. MODULE 08: SEARCH & DIRECTIONS (CORE LOGIC)
# -----------------------------------------------------------------------------
if selected_module == "🟢 08 Search & Directions":
    st.markdown("#### 🚀 MODULE 08")
    st.title("DYNAMIC SCENARIO ROUTING")
    st.write("Select a disaster scenario to see how GeoTrustX evaluates terrain hazards and reroutes safely.")

    col_scenario, col_telemetry = st.columns([1, 2])

    with col_scenario:
        st.selectbox("📍 SELECT SCENARIO", ["Scenario A: Landslide Risk (Mangaluru → Bengaluru)"])
        st.success("🟢 **GeoTrustX Evaluator Active** \n\n Optimized for safety score using Sentinel SAR landslide risk & weather telemetry.")

    # LOAD BALANCING LOGIC (DYNAMIC SCORE DECAY)
    base_score_A = 92  # Shortest, but getting crowded
    base_score_B = 88  # Alternative, safer, less crowded
    penalty = 2 

    score_A = base_score_A - (st.session_state.route_load['Route A'] * penalty)
    score_B = base_score_B - (st.session_state.route_load['Route B'] * (penalty * 0.5))

    # ENTERPRISE VS CONSUMER UI LOGIC
    if enterprise_mode:
        st.info("🏢 **ENTERPRISE MODE ACTIVE: FLEET DISPATCH DASHBOARD**")
        st.write("Automatically distributing 1,000 delivery vehicles to maintain optimal network Trust Scores and prevent Herding Effect.")
        
        route_a_count = 400 + (st.session_state.route_load['Route A'] * 10)
        route_b_count = 600 + (st.session_state.route_load['Route B'] * 10)
        total_vehicles = route_a_count + route_b_count
        
        pct_a = int((route_a_count / total_vehicles) * 100)
        pct_b = int((route_b_count / total_vehicles) * 100)
        
        m1, m2, m3 = st.columns(3)
        m1.metric("🚛 Total Active Fleet", f"{total_vehicles:,} Vehicles")
        m2.metric("🔴 Route A Load", f"{route_a_count} Vehicles ({pct_a}%)", delta="-Congestion Penalty", delta_color="inverse")
        m3.metric("🟢 Route B Load", f"{route_b_count} Vehicles ({pct_b}%)", delta="+Optimal Flow", delta_color="normal")
        
        st.markdown("#### 📊 Real-Time Network Traffic Load")
        st.write(f"**Route A (Fast / High Risk):** {pct_a}% Capacity")
        st.progress(pct_a / 100)
        
        st.write(f"**Route B (Safe / Balanced):** {pct_b}% Capacity")
        st.progress(pct_b / 100)
        
        col_btn, col_msg = st.columns([1, 2])
        with col_btn:
            if st.button("🚀 Dispatch Batch (50 Vehicles)"):
                st.session_state.route_load['Route B'] += 5
                st.rerun()
        with col_msg:
            st.success("✅ **Automated Load Balancing:** Dispatches dynamically favor Route B to maintain grid safety.")

    else:
        # CONSUMER UI (Psychological Nudges & Gamification)
        with col_telemetry:
            c1, c2, c3 = st.columns(3)
            c1.metric("📏 DISTANCE", "362.7 km")
            c2.metric("⏱️ DURATION", "4.8 hrs")
            c3.metric("⭐ TRUST SCORE", f"{score_B} / 100")
        
        st.markdown("### Choose Your Route")
        col_route1, col_route2 = st.columns(2)
        
        with col_route1:
            st.warning(f"⚠️ **Route A: Fast Shortest Route** \n\n 🔴 High risk of future congestion. ETA unreliable.")
            st.metric(label="Dynamic Trust Score", value=score_A, delta=f"{-1 * st.session_state.route_load['Route A'] * penalty} (Congestion Penalty)")
            if st.button("Navigate via Route A"):
                st.session_state.route_load['Route A'] += 1
                st.error("Route selected. Warning: Expect heavy traffic delays.")
                st.rerun()

        with col_route2:
            st.success(f"🌱 **Route B: Safest Path (Avoids Ghats)** \n\n 🟢 Guaranteed smooth flow & highest safety.")
            st.metric(label="Dynamic Trust Score", value=score_B, delta="Stable Data")
            if st.button("Navigate via Route B (+50 Pts)"):
                st.session_state.route_load['Route B'] += 1
                st.session_state.user_points += 50
                st.success("Great choice! You balanced city traffic and earned 50 GeoTrustX Points! 🎉")
                st.rerun()

    # INTERACTIVE MAP (Folium Native HTML Render)
    st.markdown("### 🗺️ GEOTRUSTX INTERACTIVE ROUTE MAP")

    start_coords = [12.9141, 74.8560]
    end_coords = [12.9716, 77.5946]

    route_a_coords = [start_coords, [13.0068, 76.1004], end_coords]
    route_b_coords = [start_coords, [12.2958, 76.6394], end_coords]

    m = folium.Map(location=[12.6, 76.2], zoom_start=8, tiles="CartoDB dark_matter")

    folium.Marker(start_coords, tooltip="Start: Mangaluru", icon=folium.Icon(color="green")).add_to(m)
    folium.Marker(end_coords, tooltip="End: Bengaluru", icon=folium.Icon(color="green")).add_to(m)
    folium.Marker([13.0068, 76.1004], tooltip="Landslide/Congestion Risk", icon=folium.Icon(color="red", icon="info-sign")).add_to(m)

    folium.PolyLine(route_a_coords, color="red", weight=4, opacity=0.8, dash_array="10").add_to(m)
    folium.PolyLine(route_b_coords, color="green", weight=5, opacity=0.9).add_to(m)

    components.html(m._repr_html_(), height=520)

# -----------------------------------------------------------------------------
# 4. PLACEHOLDERS FOR OTHER MODULES
# -----------------------------------------------------------------------------
else:
    st.title(selected_module)
    st.info("ℹ️ Module loaded successfully. Select **08 Search & Directions** from the sidebar to view the live Load Balancing demonstration.")