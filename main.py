# main.py
import streamlit as st
import pandas as pd
import plotly.express as px

# Set page configuration
st.set_page_config(
    page_title="Smart Cow Management System",
    page_icon="🐮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #2E8B57;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #4682B4;
        margin-bottom: 1rem;
    }
    .feature-card {
        padding: 1.5rem;
        border-radius: 10px;
        background-color: #f8f9fa;
        border-left: 4px solid #2E8B57;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .stats-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin: 0.5rem;
    }
    .nav-btn {
        width: 100%;
        margin: 0.5rem 0;
        text-align: left;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for navigation
if 'current_page' not in st.session_state:
    st.session_state.current_page = "Home"

# Navigation function
def navigate_to(page):
    st.session_state.current_page = page

# Sidebar navigation
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3293/3293466.png", width=100)
    st.title("🐮 SmartCow Manager")
    
    # Navigation buttons
    if st.button("🏠 Home", key="nav_home", use_container_width=True):
        navigate_to("Home")
    
    if st.button("📊 Dashboard", key="nav_dashboard", use_container_width=True):
        navigate_to("Dashboard")
    
    if st.button("🤖 Chatbot", key="nav_chatbot", use_container_width=True):
        navigate_to("Chatbot")
    
    if st.button("🩺 Disease Prediction", key="nav_disease", use_container_width=True):
        navigate_to("Disease Prediction")
    
    if st.button("🛒 Marketplace", key="nav_marketplace", use_container_width=True):
        navigate_to("Marketplace")
    
    if st.button("📝 Cow Register", key="nav_register", use_container_width=True):
        navigate_to("Cow Register")
    
    if st.button("👨‍⚕️ Connect Doctor", key="nav_doctor", use_container_width=True):
        navigate_to("Connect Doctor")

# Home Page
if st.session_state.current_page == "Home":
    # Header Section
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<h1 class="main-header">🐮 SmartCow Management System</h1>', unsafe_allow_html=True)
        st.markdown("### Revolutionizing Dairy Farm Management with AI Technology")
    
    # Stats Overview
    st.markdown("---")
    st.markdown('<h2 class="sub-header">📊 Farm Overview</h2>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="stats-card"><h3>🐄 124</h3><p>Total Cows</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="stats-card"><h3>🥛 245L</h3><p>Daily Production</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="stats-card"><h3>📈 92%</h3><p>Health Score</p></div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="stats-card"><h3>⏰ 3</h3><p>Pending Tasks</p></div>', unsafe_allow_html=True)
    
    # Features Section
    st.markdown("---")
    st.markdown('<h2 class="sub-header">🚀 Key Features</h2>', unsafe_allow_html=True)
    
    features = [
        {
            "title": "🤖 AI Chatbot Assistant",
            "description": "Get instant answers to your dairy farming questions in multiple languages",
            "action": lambda: navigate_to("Chatbot")
        },
        {
            "title": "🩺 Disease Prediction",
            "description": "AI-powered disease detection and prevention for your cattle",
            "action": lambda: navigate_to("Disease Prediction")
        },
        {
            "title": "📊 Smart Dashboard",
            "description": "Comprehensive analytics and monitoring of your farm operations",
            "action": lambda: navigate_to("Dashboard")
        },
        {
            "title": "🛒 Marketplace",
            "description": "Buy and sell cattle, equipment, and dairy products",
            "action": lambda: navigate_to("Marketplace")
        },
        {
            "title": "📝 Cow Registration",
            "description": "Manage your cattle inventory with detailed profiles",
            "action": lambda: navigate_to("Cow Register")
        },
        {
            "title": "👨‍⚕️ Connect with Veterinarians",
            "description": "Get expert advice and consultations from veterinary professionals",
            "action": lambda: navigate_to("Connect Doctor")
        }
    ]
    
    for i, feature in enumerate(features):
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f'''
            <div class="feature-card">
                <h4>{feature["title"]}</h4>
                <p>{feature["description"]}</p>
            </div>
            ''', unsafe_allow_html=True)
        with col2:
            if st.button("Explore →", key=f"btn_{i}"):
                feature["action"]()
    
    # Recent Activity
    st.markdown("---")
    st.markdown('<h2 class="sub-header">📋 Recent Activity</h2>', unsafe_allow_html=True)
    
    activity_data = {
        "Time": ["2 hours ago", "5 hours ago", "1 day ago", "2 days ago"],
        "Activity": ["New cow registered", "Milk production recorded", "Health check completed", "Veterinarian consultation"],
        "Status": ["✅ Completed", "✅ Completed", "⚠️ Pending", "✅ Completed"]
    }
    
    st.dataframe(pd.DataFrame(activity_data), use_container_width=True)

# Dashboard Page
elif st.session_state.current_page == "Dashboard":
    st.title("📊 Farm Dashboard")
    st.write("Comprehensive overview of your farm operations")
    
    # Sample charts
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Milk Production Trend")
        production_data = pd.DataFrame({
            'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            'Liters': [230, 245, 240, 255, 260, 250, 245]
        })
        fig = px.line(production_data, x='Day', y='Liters', title='Weekly Milk Production')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Cattle Health Distribution")
        health_data = pd.DataFrame({
            'Status': ['Excellent', 'Good', 'Fair', 'Needs Attention'],
            'Count': [45, 60, 15, 4]
        })
        fig = px.pie(health_data, values='Count', names='Status', title='Health Status')
        st.plotly_chart(fig, use_container_width=True)

# Chatbot Page
elif st.session_state.current_page == "Chatbot":
    st.title("🤖 Dairy Assistant Chatbot")
    st.info("Ask me anything about dairy farming in multiple languages!")
    
    # Simple chat implementation
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = [
            {"role": "assistant", "content": "Hello! I'm your dairy farming assistant. How can I help you today?"}
        ]
    
    # Display chat messages
    for msg in st.session_state.chat_messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask about dairy farming..."):
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        
        # Simple response logic
        responses = [
            "For dairy farming, ensure proper nutrition and regular health checks.",
            "Optimal milk production requires balanced feed and comfortable housing.",
            "Common dairy breeds include Holstein, Jersey, and Guernsey.",
            "Regular veterinary check-ups are essential for herd health management."
        ]
        import random
        response = random.choice(responses)
        
        st.session_state.chat_messages.append({"role": "assistant", "content": response})
        st.rerun()

# Disease Prediction Page
elif st.session_state.current_page == "Disease Prediction":
    st.title("🩺 Disease Prediction")
    st.write("Upload images or enter symptoms to predict cattle diseases")
    
    tab1, tab2 = st.tabs(["Image Upload", "Symptom Checker"])
    
    with tab1:
        st.subheader("Upload Cattle Image")
        uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'png', 'jpeg'])
        if uploaded_file:
            st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)
            if st.button("Analyze Image"):
                st.success("Analysis complete! No diseases detected.")
                st.info("Recommended: Regular health monitoring and balanced nutrition")
    
    with tab2:
        st.subheader("Symptom Checker")
        symptoms = st.multiselect(
            "Select observed symptoms:",
            ["Fever", "Loss of appetite", "Weight loss", "Coughing", 
             "Lameness", "Reduced milk production", "Skin lesions", "Swelling"]
        )
        if symptoms:
            st.warning("Based on symptoms, consult a veterinarian for proper diagnosis")
            st.write("Observed symptoms:", ", ".join(symptoms))

# Marketplace Page
elif st.session_state.current_page == "Marketplace":
    st.title("🛒 Marketplace")
    st.write("Buy and sell cattle, equipment, and dairy products")
    
    tab1, tab2, tab3 = st.tabs(["Cattle", "Equipment", "Products"])
    
    with tab1:
        st.subheader("Available Cattle")
        cattle_data = {
            "Breed": ["Holstein", "Jersey", "Guernsey", "Sahiwal"],
            "Age": ["2 years", "3 years", "4 years", "5 years"],
            "Price": ["$1,200", "$1,500", "$1,800", "$2,000"],
            "Location": ["Texas", "California", "Wisconsin", "New York"]
        }
        st.dataframe(pd.DataFrame(cattle_data), use_container_width=True)
    
    with tab2:
        st.subheader("Farming Equipment")
        st.write("Milking machines, feeders, and other equipment available")
    
    with tab3:
        st.subheader("Dairy Products")
        st.write("Milk, cheese, yogurt, and other dairy products")

# Cow Register Page
elif st.session_state.current_page == "Cow Register":
    st.title("📝 Cow Registration")
    st.write("Manage your cattle inventory")
    
    with st.form("cow_registration"):
        col1, col2 = st.columns(2)
        with col1:
            cow_id = st.text_input("Cow ID")
            breed = st.selectbox("Breed", ["Holstein", "Jersey", "Guernsey", "Sahiwal", "Other"])
            age = st.number_input("Age (years)", min_value=0, max_value=20)
        with col2:
            weight = st.number_input("Weight (kg)", min_value=0)
            health_status = st.select_slider("Health Status", options=["Poor", "Fair", "Good", "Excellent"])
            last_checkup = st.date_input("Last Health Check")
        
        if st.form_submit_button("Register Cow"):
            st.success(f"Cow {cow_id} registered successfully!")

# Connect Doctor Page
elif st.session_state.current_page == "Connect Doctor":
    st.title("👨‍⚕️ Connect with Veterinarians")
    st.write("Get expert advice from veterinary professionals")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Available Veterinarians")
        vets = [
            {"name": "Dr. Smith", "specialty": "Dairy Cattle", "rating": "⭐4.8"},
            {"name": "Dr. Johnson", "specialty": "Nutrition", "rating": "⭐4.7"},
            {"name": "Dr. Williams", "specialty": "Reproduction", "rating": "⭐4.9"}
        ]
        for vet in vets:
            with st.expander(f"{vet['name']} - {vet['specialty']} {vet['rating']}"):
                st.write("Available for consultation")
                if st.button("Schedule Appointment", key=vet["name"]):
                    st.info("Appointment request sent!")
    
    with col2:
        st.subheader("Emergency Contact")
        st.warning("For emergencies, call: 1-800-VET-HELP")
        st.write("24/7 emergency veterinary services available")

# Footer
st.markdown("---")
footer_col1, footer_col2, footer_col3 = st.columns(3)
with footer_col1:
    st.write("**SmartCow Management System**")
    st.write("© 2024 All rights reserved")
with footer_col2:
    st.write("**Contact:** support@smartcow.com")
    st.write("**Phone:** +1 (555) 123-4567")
with footer_col3:
    st.write("**Address:** 123 Farm Road, Agriculture City")