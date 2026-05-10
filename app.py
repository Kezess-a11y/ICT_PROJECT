import streamlit as st
import pandas as pd
import numpy as np

# --- PAGE CONFIG ---
st.set_page_config(page_title="ICT in Transportation", layout="wide")

# --- HEADER SECTION ---
st.title("🌐 ICT in Transportation Web App")
st.markdown(f"""
### **Developer Information**
* **Name:** Shah Muhammad  
* **Roll Number:** 25-ME-140  
---
""")

# --- SIDEBAR NAVIGATION ---
st.sidebar.header("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Intelligent Transport Systems", "Smart Traffic Management", "GPS & Fleet Tracking"])

# --- PAGE: HOME ---
if page == "Home":
    st.header("Welcome to the ICT Transportation Portal")
    st.write("""
    Information and Communication Technology (ICT) is revolutionizing how we move people and goods. 
    This app explores the core technologies driving modern transport efficiency.
    """)
    st.image("https://upload.wikimedia.org/wikipedia/commons/4/4b/Intelligent_Transportation_Systems.jpg", caption="Intelligent Transport Infrastructure")

# --- PAGE: ITS ---
elif page == "Intelligent Transport Systems":
    st.header("Intelligent Transport Systems (ITS)")
    st.write("ITS uses sensors and communication to improve safety and mobility.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Key Components")
        st.markdown("""
        * **Sensors:** Radar, LiDAR, and Inductive loops.
        * **Communication:** V2X (Vehicle-to-Everything).
        * **Data Processing:** Real-time cloud computing.
        """)
    with col2:
        st.info("💡 **Benefit:** Reduces traffic congestion by up to 20% through optimized signal timings.")

# --- PAGE: SMART TRAFFIC ---
elif page == "Smart Traffic Management":
    st.header("Smart Traffic Flow Simulation")
    st.write("Analyze how ICT-controlled signals affect traffic density.")
    
    traffic_load = st.slider("Select Traffic Density (Vehicles/km)", 0, 100, 50)
    
    # Mock data for visualization
    chart_data = pd.DataFrame({
        'Manual Signal': np.random.randn(20).cumsum() + traffic_load,
        'ICT-Optimized Signal': np.random.randn(20).cumsum() + (traffic_load * 0.6)
    })
    
    st.line_chart(chart_data)
    st.caption("Lower values indicate better flow/less delay.")

# --- PAGE: GPS & FLEET ---
elif page == "GPS & Fleet Tracking":
    st.header("GPS & Fleet Management")
    st.write("Real-time location tracking using satellite data.")
    
    # Mock map data (Center of a sample city)
    map_data = pd.DataFrame(
        np.random.randn(5, 2) / [50, 50] + [33.748, 72.787], # Coordinates roughly near Taxila area
        columns=['lat', 'lon']
    )
    
    st.map(map_data)
    st.success("Monitoring 5 active transport units.")

# --- FOOTER ---
st.markdown("---")
st.caption("Project Assignment - 2026")
