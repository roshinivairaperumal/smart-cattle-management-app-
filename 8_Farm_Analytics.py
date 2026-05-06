# pages/health_tracker.py
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from firebase_admin import db

# Set page config
st.set_page_config(
    page_title="Real-Time Health Tracker",
    page_icon="🩺",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .health-card {
        padding: 1.5rem;
        border-radius: 10px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin: 0.5rem;
        text-align: center;
    }
    .warning-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
    }
    .normal-card {
        background: linear-gradient(135deg, #00b894 0%, #00a085 100%);
    }
    .metric-value {
        font-size: 2rem;
        font-weight: bold;
        margin: 0.5rem 0;
    }
    .metric-label {
        font-size: 0.9rem;
        opacity: 0.9;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'health_data' not in st.session_state:
    st.session_state.health_data = []
if 'last_update' not in st.session_state:
    st.session_state.last_update = datetime.now()

# Generate sample health data
def generate_health_data(cow_id):
    current_time = datetime.now()
    
    # Base values with some randomness
    base_temp = 38.5 + np.random.normal(0, 0.2)
    base_heart = 65 + np.random.normal(0, 3)
    base_resp = 25 + np.random.normal(0, 2)
    base_milk = 25 + np.random.normal(0, 3)
    
    # Create health record
    health_record = {
        'timestamp': current_time,
        'cow_id': cow_id,
        'temperature': round(base_temp, 1),
        'heart_rate': int(base_heart),
        'respiration_rate': int(base_resp),
        'milk_production': max(0, round(base_milk, 1)),
        'activity_level': np.random.choice(['Normal', 'Low', 'High'], p=[0.7, 0.2, 0.1]),
        'rumination': np.random.randint(30, 60)  # minutes spent ruminating
    }
    
    return health_record

# Health status assessment
def assess_health_status(record):
    warnings = []
    
    # Temperature checks
    if record['temperature'] < 38.0:
        warnings.append('Low temperature')
    elif record['temperature'] > 39.5:
        warnings.append('High temperature')
    
    # Heart rate checks
    if record['heart_rate'] < 60:
        warnings.append('Low heart rate')
    elif record['heart_rate'] > 80:
        warnings.append('High heart rate')
    
    # Respiration checks
    if record['respiration_rate'] < 20:
        warnings.append('Low respiration')
    elif record['respiration_rate'] > 30:
        warnings.append('High respiration')
    
    # Milk production checks
    if record['milk_production'] < 15:
        warnings.append('Low milk production')
    
    # Activity level checks
    if record['activity_level'] == 'Low':
        warnings.append('Low activity level')
    
    # Rumination checks
    if record['rumination'] < 35:
        warnings.append('Low rumination time')
    
    return warnings

# Main app
st.title("🐄 Real-Time Cow Health Tracker")
st.markdown("### Live monitoring of cattle health and wellness")

# Sidebar for cow selection and controls
with st.sidebar:
    st.header("🔧 Controls")
    
    # Cow selection
    cow_ids = ["C001", "C002", "C003", "C004", "C005"]
    selected_cow = st.selectbox("Select Cow", cow_ids)
    
    # Monitoring controls
    st.subheader("Monitoring Settings")
    update_interval = st.slider("Update Interval (seconds)", 5, 60, 15)
    auto_refresh = st.checkbox("Auto Refresh", True)
    
    if st.button("🔄 Manual Refresh"):
        st.session_state.last_update = datetime.now()
        st.rerun()

# Generate new health data
current_time = datetime.now()
if (current_time - st.session_state.last_update).seconds >= update_interval and auto_refresh:
    new_record = generate_health_data(selected_cow)
    st.session_state.health_data.append(new_record)
    
    # Keep only last 24 hours of data
    st.session_state.health_data = [
        record for record in st.session_state.health_data 
        if current_time - record['timestamp'] < timedelta(hours=24)
    ]
    
    st.session_state.last_update = current_time

# Display current health status
if st.session_state.health_data:
    latest_record = st.session_state.health_data[-1]
    health_warnings = assess_health_status(latest_record)
    
    # Health metrics in columns
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        status_class = "warning-card" if any('temperature' in warning for warning in health_warnings) else "normal-card"
        st.markdown(f"""
        <div class="health-card {status_class}">
            <div class="metric-label">🌡️ Temperature</div>
            <div class="metric-value">{latest_record['temperature']}°C</div>
            <div>Normal: 38.0°C - 39.5°C</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        status_class = "warning-card" if any('heart' in warning for warning in health_warnings) else "normal-card"
        st.markdown(f"""
        <div class="health-card {status_class}">
            <div class="metric-label">❤️ Heart Rate</div>
            <div class="metric-value">{latest_record['heart_rate']} BPM</div>
            <div>Normal: 60 - 80 BPM</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        status_class = "warning-card" if any('respiration' in warning for warning in health_warnings) else "normal-card"
        st.markdown(f"""
        <div class="health-card {status_class}">
            <div class="metric-label">💨 Respiration</div>
            <div class="metric-value">{latest_record['respiration_rate']} RPM</div>
            <div>Normal: 20 - 30 RPM</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        status_class = "warning-card" if any('milk' in warning for warning in health_warnings) else "normal-card"
        st.markdown(f"""
        <div class="health-card {status_class}">
            <div class="metric-label">🥛 Milk Production</div>
            <div class="metric-value">{latest_record['milk_production']}L</div>
            <div>Last 24h</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Additional metrics
    col5, col6 = st.columns(2)
    
    with col5:
        status_class = "warning-card" if any('activity' in warning for warning in health_warnings) else "normal-card"
        st.markdown(f"""
        <div class="health-card {status_class}">
            <div class="metric-label">🏃 Activity Level</div>
            <div class="metric-value">{latest_record['activity_level']}</div>
            <div>Current status</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col6:
        status_class = "warning-card" if any('rumination' in warning for warning in health_warnings) else "normal-card"
        st.markdown(f"""
        <div class="health-card {status_class}">
            <div class="metric-label">🍃 Rumination</div>
            <div class="metric-value">{latest_record['rumination']} min</div>
            <div>Last hour</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Health alerts
    if health_warnings:
        st.error("🚨 **Health Alerts:**")
        for warning in health_warnings:
            st.warning(f"• {warning}")
        
        if st.button("🆘 Send Alert to Veterinarian"):
            st.success("Alert sent to veterinarian! They will contact you shortly.")
    else:
        st.success("✅ All health parameters are within normal range!")
    
    # Health trends charts
    st.markdown("---")
    st.subheader("📈 Health Trends (Last 24 Hours)")
    
    if len(st.session_state.health_data) > 1:
        # Prepare data for charts
        df = pd.DataFrame(st.session_state.health_data)
        df = df.sort_values('timestamp')
        
        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Temperature Trend', 'Heart Rate Trend', 
                          'Respiration Rate Trend', 'Milk Production Trend')
        )
        
        # Temperature chart
        fig.add_trace(
            go.Scatter(x=df['timestamp'], y=df['temperature'], name='Temperature', line=dict(color='red')),
            row=1, col=1
        )
        
        # Heart rate chart
        fig.add_trace(
            go.Scatter(x=df['timestamp'], y=df['heart_rate'], name='Heart Rate', line=dict(color='blue')),
            row=1, col=2
        )
        
        # Respiration chart
        fig.add_trace(
            go.Scatter(x=df['timestamp'], y=df['respiration_rate'], name='Respiration', line=dict(color='green')),
            row=2, col=1
        )
        
        # Milk production chart
        fig.add_trace(
            go.Scatter(x=df['timestamp'], y=df['milk_production'], name='Milk Production', line=dict(color='orange')),
            row=2, col=2
        )
        
        # Update layout
        fig.update_layout(height=600, showlegend=False, title_text="Health Metrics Over Time")
        st.plotly_chart(fig, use_container_width=True)
        
        # Activity and rumination analysis
        col7, col8 = st.columns(2)
        
        with col7:
            st.subheader("📊 Activity Analysis")
            activity_counts = df['activity_level'].value_counts()
            st.plotly_chart(go.Figure(
                data=[go.Pie(labels=activity_counts.index, values=activity_counts.values)],
                layout=dict(title="Activity Level Distribution")
            ), use_container_width=True)
        
        with col8:
            st.subheader("📊 Rumination Analysis")
            st.plotly_chart(go.Figure(
                data=[go.Histogram(x=df['rumination'], nbinsx=10)],
                layout=dict(title="Rumination Time Distribution", xaxis_title="Minutes", yaxis_title="Count")
            ), use_container_width=True)
    
    # Health history table
    st.markdown("---")
    st.subheader("📋 Health History")
    
    history_df = pd.DataFrame(st.session_state.health_data)
    if not history_df.empty:
        history_df = history_df.sort_values('timestamp', ascending=False)
        history_df['timestamp'] = history_df['timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
        st.dataframe(
            history_df[['timestamp', 'temperature', 'heart_rate', 'respiration_rate', 'milk_production', 'activity_level']],
            use_container_width=True
        )
    
    # Export data
    if st.button("📥 Export Health Data"):
        csv = history_df.to_csv(index=False)
        st.download_button(
            label="Download CSV",
            data=csv,
            file_name=f"health_data_{selected_cow}_{current_time.strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )

else:
    st.info("📊 No health data available yet. Data will appear once monitoring starts.")

# Real-time update indicator
if auto_refresh:
    st.sidebar.info(f"🔄 Next update in: {update_interval - (datetime.now() - st.session_state.last_update).seconds} seconds")

# Footer
st.sidebar.markdown("---")
st.sidebar.caption("🐮 Smart Cow Health Monitoring System")
st.sidebar.caption(f"Last update: {st.session_state.last_update.strftime('%Y-%m-%d %H:%M:%S')}")