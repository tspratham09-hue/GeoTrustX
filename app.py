import streamlit as st
import folium
import streamlit.components.v1 as components
import random

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION & SESSION STATE
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="GeoTrustX — Spatial Trust & Verification Layer",
    page_icon="🌍",
    layout="wide"
)

# Initialize Session States
if 'route_load' not in st.session_state:
    st.session_state.route_load = {'Route A': 0, 'Route B': 0}
if 'user_points' not in st.session_state:
    st.session_state.user_points = 0
if 'messages' not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "👋 Hello! I am the **GeoTrustX AI Copilot**. Ask me anything about real-time terrain hazards, Sentinel SAR satellite telemetry, or route reliability!"}
    ]

# -----------------------------------------------------------------------------
# 2. SIDEBAR NAVIGATION & CONTROLS
# -----------------------------------------------------------------------------
with st.sidebar:
    st.title("🌍 GeoTrustX")
    st.caption("🛡️ TRUST & VERIFICATION LAYER FOR SPATIAL DATA")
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
        index=7  # Defaults to Module 08 for quick demo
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
# MODULE 01: OVERVIEW
# -----------------------------------------------------------------------------
if selected_module == "🏢 01 Overview":
    st.markdown("#### 🏢 MODULE 01")
    st.title("SYSTEM OVERVIEW & DASHBOARD")
    st.write("Real-time operational status of the GeoTrustX spatial verification layer.")
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🛡️ Overall System Trust Index", "94.8 / 100", "+1.2%")
    col2.metric("📡 Active Telemetry Feeds", "1,248 Streamers", "Stable")
    col3.metric("⚠️ Detected Spatial Anomalies", "3 Active Hazards", "-2 Resolved")
    col4.metric("⚡ Average Pipeline Latency", "142 ms", "Optimal")
    
    st.markdown("---")
    st.markdown("### 📊 Live Network Verification Index")
    st.bar_chart({"Trust Index": [88, 92, 91, 95, 94, 96, 94.8]})
    
    st.success("✅ All core verification pipelines (Physics, Consistency, Bayesian Confidence) operating nominal.")

# -----------------------------------------------------------------------------
# MODULE 02: SOURCE INGESTION
# -----------------------------------------------------------------------------
elif selected_module == "📡 02 Source Ingestion":
    st.markdown("#### 📡 MODULE 02")
    st.title("MULTI-SOURCE DATA INGESTION ENGINE")
    st.write("Monitors and normalizes multi-spectral imagery, IoT ground sensors, and vehicle telemetry.")
    
    i1, i2, i3 = st.columns(3)
    i1.metric("🛰️ Sentinel-1 SAR", "CONNECTED", "12 min refresh")
    i2.metric("🌧️ IMD Doppler Radar", "ONLINE", "Real-time feed")
    i3.metric("🚘 Fleet Telemetry Stream", "ACTIVE", "10,000+ pings/sec")
    
    st.markdown("### 📥 Live Ingested Payload Stream")
    st.json({
        "timestamp": "2026-07-28T22:15:00Z",
        "sensor_id": "SAR-SENTINEL-1B",
        "location": {"lat": 13.0068, "lon": 76.1004},
        "soil_moisture_index": 0.82,
        "hazard_flag": "HIGH_LANDSLIDE_RISK",
        "confidence": 0.94
    })

# -----------------------------------------------------------------------------
# MODULE 03: CONSISTENCY ENGINE
# -----------------------------------------------------------------------------
elif selected_module == "🔄 03 Consistency Engine":
    st.markdown("#### 🔄 MODULE 03")
    st.title("SPATIAL CONSISTENCY ENGINE")
    st.write("Cross-checks satellite imagery against crowd-sourced pings to eliminate spoofed or conflicting telemetry.")
    
    st.warning("⚠️ Discrepancy Detected on Highway NH-75 (Western Ghats Corridor)")
    
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Satellite SAR Assessment")
        st.write("• Soil displacement: **14.2 cm**")
        st.write("• Rain accumulation: **180 mm/24h**")
        st.write("• Hazard Classification: **Blockage Likely**")
    
    with c2:
        st.subheader("Unverified Vehicle Pings")
        st.write("• Speed reported: **80 km/h (Physically Inconsistent)**")
        st.write("• Consistency Status: **REJECTED (Spoofed/Stale GPS Data)**")
    
    st.info("✅ GeoTrustX engine auto-adjusted local Trust Score for NH-75 down to **32/100** due to ground-truth discrepancy.")

# -----------------------------------------------------------------------------
# MODULE 04: CONFIDENCE ENGINE
# -----------------------------------------------------------------------------
elif selected_module == "🎯 04 Confidence Engine":
    st.markdown("#### 🎯 MODULE 04")
    st.title("BAYESIAN CONFIDENCE ENGINE")
    st.write("Calculates mathematical certainty for spatial route safety using dynamic noise filtering.")
    
    confidence_threshold = st.slider("Select System Confidence Cutoff (%)", 50, 99, 85)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Route A Confidence Level", "64%", "-21% (High Uncertainty)", delta_color="inverse")
        if 64 < confidence_threshold:
            st.error("❌ Route A filtered out (Below Confidence Threshold)")
    
    with col2:
        st.metric("Route B Confidence Level", "96%", "+2% (High Certainty)")
        if 96 >= confidence_threshold:
            st.success("✅ Route B Verified for Enterprise Dispatch")

# -----------------------------------------------------------------------------
# MODULE 05: PHYSICS VALIDATION
# -----------------------------------------------------------------------------
elif selected_module == "⚙️ 05 Physics Validation":
    st.markdown("#### ⚙️ MODULE 05")
    st.title("PHYSICS-INFORMED VALIDATION LAYER")
    st.write("Ensures spatial data obeys physical mechanics, slope dynamics, and hydrodynamics.")
    
    st.markdown("### 🔬 Active Physics Checks")
    st.write("1. **Slope vs Elevation Hydrodynamics:** Validates if flash floods physically flow along terrain gradients.")
    st.write("2. **Kinetic Friction Validation:** Checks if vehicle braking decelerations align with wet asphalt limits.")
    
    p1, p2 = st.columns(2)
    p1.metric("Terrain Slope Limit", "28° Gradient", "Validated")
    p2.metric("Adhesion Friction Coefficient", "0.32 µ (Wet)", "Physical Match")

# -----------------------------------------------------------------------------
# MODULE 06: TRUST & DECISION
# -----------------------------------------------------------------------------
elif selected_module == "⚖️ 06 Trust & Decision":
    st.markdown("#### ⚖️ MODULE 06")
    st.title("TRUST MATRIX & DECISION ENGINE")
    st.write("Translates raw verification outputs into automated dispatch and re-routing policies.")
    
    st.markdown("### 🎛️ Automated Action Rules")
    st.toggle("Auto-Reroute Fleet if Safety Score < 70", value=True)
    st.toggle("Issue Emergency Driver Push Notification", value=True)
    st.toggle("Trigger Municipal Hazard Alert API", value=False)
    
    st.success(" System automated policy set to **STRICT SAFETY MODE**.")

# -----------------------------------------------------------------------------
# MODULE 07: 3D TRUST MAP
# -----------------------------------------------------------------------------
elif selected_module == "🗺️ 07 3D Trust Map":
    st.markdown("#### 🗺️ MODULE 07")
    st.title("3D SPATIAL TRUST TERRAIN MAP")
    st.write("Visualizing spatial trust layers across topographically hazardous elevation zones.")
    
    # 3D Map view render via Folium
    m_3d = folium.Map(location=[12.9141, 74.8560], zoom_start=10, tiles="CartoDB dark_matter")
    folium.CircleMarker(
        location=[12.9141, 74.8560],
        radius=30,
        popup="High Risk Terrain Zone",
        color="crimson",
        fill=True,
        fill_color="crimson"
    ).add_to(m_3d)
    
    components.html(m_3d._repr_html_(), height=500)

# -----------------------------------------------------------------------------
# MODULE 08: SEARCH & DIRECTIONS (OUR PERFECTED LOAD BALANCING CODE)
# -----------------------------------------------------------------------------
elif selected_module == "🟢 08 Search & Directions":
    st.markdown("#### 🚀 MODULE 08")
    st.title("DYNAMIC SCENARIO ROUTING")
    st.write("Select a disaster scenario to see how GeoTrustX evaluates terrain hazards and reroutes safely.")

    col_scenario, col_telemetry = st.columns([1, 2])

    with col_scenario:
        st.selectbox("📍 SELECT SCENARIO", ["Scenario A: Landslide Risk (Mangaluru → Bengaluru)"])
        st.success("🟢 **GeoTrustX Evaluator Active** \n\n Optimized for safety score using Sentinel SAR landslide risk & weather telemetry.")

    # LOAD BALANCING LOGIC (DYNAMIC SCORE DECAY)
    base_score_A = 92  
    base_score_B = 88  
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
# MODULE 09: AI COPILOT
# -----------------------------------------------------------------------------
elif selected_module == "🤖 09 AI Copilot":
    st.markdown("#### 🤖 MODULE 09")
    st.title("GEOTRUSTX AI COPILOT")
    st.write("Ask natural language queries regarding spatial risk, weather hazards, and route verification.")
    
    # Render chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User Input
    if user_prompt := st.chat_input("Ask GeoTrustX AI (e.g., 'What is the landslide risk on NH-75?')..."):
        st.session_state.messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.markdown(user_prompt)

        # Generate response
        with st.chat_message("assistant"):
            if "nh-75" in user_prompt.lower() or "landslide" in user_prompt.lower() or "route" in user_prompt.lower():
                response = "🚨 **NH-75 Western Ghats Alert:** Sentinel SAR satellite telemetry indicates high ground saturation (82%). Route A trust score is downgraded to **60/100**. Recommend taking **Route B via Mysuru** (Trust Score: **88/100**)."
            else:
                response = f"🤖 **GeoTrustX Spatial Intelligence Engine:** Analyzing query for `{user_prompt}`. Ground verification score is optimal (94.2/100). All telemetry feeds consistent."
            
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
