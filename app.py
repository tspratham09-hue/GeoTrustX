import streamlit as st
from datetime import datetime, timedelta

# Import your working backend logic
from geo_reliability_framework import DataSource, SourceType, GeoPoint, Observation, InsightEvaluator

# 1. Page Configuration (Dark Mode Default)
st.set_page_config(page_title="GeoTrustX Dashboard", page_icon="🌍", layout="wide")

st.title("🌍 GeoTrustX: AI Geospatial Verification")
st.markdown("### Problem Statement 07: Geospatial Insight Reliability Framework (GIRF)")
st.markdown("Current systems ask *what happened*. GeoTrustX asks **can you trust it?**")
st.divider()

# 2. Setup the Data (Same as your backend example)
now = datetime.utcnow()

sources = {
    "sentinel2": DataSource("sentinel2", "Sentinel-2 Optical", SourceType.SATELLITE, 10, 48, 0.9, 0.95, 18, 2),
    "drone_survey": DataSource("drone_survey", "Field Drone Survey", SourceType.DRONE_UAV, 0.2, 2, 0.95, 0.8, 8, 1),
    "crowd_reports": DataSource("crowd_reports", "Crowdsourced Reports", SourceType.CROWDSOURCED, 200, 0.5, 0.5, 0.3, 5, 5),
    "gov_gis": DataSource("gov_gis", "Municipal Flood Layer", SourceType.GOVERNMENT_GIS, 30, 24, 0.85, 0.9, 12, 3),
}

observations = [
    Observation("sentinel2", GeoPoint(12.914, 74.856), now - timedelta(hours=1), value=4.1, unit="sq_km"),
    Observation("drone_survey", GeoPoint(12.915, 74.857), now - timedelta(hours=0.5), value=4.4, unit="sq_km"),
    Observation("gov_gis", GeoPoint(12.913, 74.855), now - timedelta(hours=3), value=3.9, unit="sq_km"),
    Observation("crowd_reports", GeoPoint(12.920, 74.860), now - timedelta(hours=0.2), value=9.5, unit="sq_km"),
]

# 3. Run the Evaluator
evaluator = InsightEvaluator()
report = evaluator.evaluate("Flood extent near Mangaluru estuary", observations, sources)

# 4. Dashboard UI Layout
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="Overall Confidence Score", value=f"{report.confidence_score * 100:.1f}%", delta="Safe to Act" if report.confidence_score > 0.7 else "High Risk")

with col2:
    st.metric(label="Source Reliability", value=f"{report.reliability_score * 100:.1f}%")

with col3:
    st.metric(label="Evidence Consistency", value=f"{report.consistency_score * 100:.1f}%")

st.divider()

# 5. Detailed Breakdown
st.markdown("### 🔍 Evaluation Details")
st.info(f"**Insight Analyzed:** {report.insight}")
st.success(f"**AI Explanation:** {report.explanation}")

if report.flagged_outlier_sources:
    st.error(f"🚨 **Outliers Detected:** The system flagged **{', '.join(report.flagged_outlier_sources)}** for conflicting with the primary consensus.")
else:
    st.success("✅ **No Outliers Detected:** All aligned sources agree.")

st.divider()

# 6. Source Data Table (Replaced pandas with raw Markdown)
st.markdown("### 📊 Active Data Sources")

# Building a Markdown table directly to avoid Windows DLL blocks
markdown_table = "| Source Name | Type | Reported Value (sq km) | Trust Score |\n"
markdown_table += "|---|---|---|---|\n"

for obs in observations:
    s = sources[obs.source_id]
    markdown_table += f"| **{s.name}** | {s.type.value.upper()} | {obs.value} | {(s.track_record_accuracy * 100):.1f}% |\n"

st.markdown(markdown_table)