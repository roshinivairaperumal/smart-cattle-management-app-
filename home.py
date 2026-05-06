import streamlit as st
import time

# Set page config FIRST
st.set_page_config(
    page_title="CattleTrack | Herd Intelligence Platform",
    page_icon="🐄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS with animations
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;700;800&family=Poppins:wght@300;500;600&display=swap');
    
    :root {
        --primary: #3a7d44;
        --secondary: #254d32;
        --accent: #ff914d;
        --light: #f8f9fa;
        --dark: #212529;
    }
    
    html, body, .stApp {
        margin: 0;
        padding: 0;
        font-family: 'Montserrat', sans-serif;
        background: var(--light);
        overflow-x: hidden;
        scroll-behavior: smooth;
    }
    
    /* Main container padding */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 0;
    }
    
    /* Headers styling */
    h1, h2, h3, h4, h5, h6 {
        font-weight: 700 !important;
        line-height: 1.2 !important;
    }
    
    /* Animated grass background */
    .grass-bg {
        position: fixed;
        bottom: 0;
        width: 100%;
        height: 120px;
        background: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 120" preserveAspectRatio="none"><path d="M0,0V46.29c47.79,22.2,103.59,32.17,158,28,70.36-5.37,136.33-33.31,206.8-37.5C438.64,32.43,512.34,53.67,583,72.05c69.27,18,138.3,24.88,209.4,13.08,36.15-6,69.85-17.84,104.45-29.34C989.49,25,1113-14.29,1200,52.47V0Z" opacity=".25" fill="%233a7d44"/><path d="M0,0V15.81C13,36.92,27.64,56.86,47.69,72.05,99.41,111.27,165,111,224.58,91.58c31.15-10.15,60.09-26.07,89.67-39.8,40.92-19,84.73-46,130.83-49.67,36.26-2.85,70.9,9.42,98.6,31.56,31.77,25.39,62.32,62,103.63,73,40.44,10.79,81.35-6.69,119.13-24.28s75.16-39,116.92-43.05c59.73-5.85,113.28,22.88,168.9,38.84,30.2,8.66,59,6.17,87.09-7.5,22.43-10.89,48-26.93,60.65-49.24V0Z" opacity=".5" fill="%233a7d44"/><path d="M0,0V5.63C149.93,59,314.09,71.32,475.83,42.57c43-7.64,84.23-20.12,127.61-26.46,59-8.63,112.48,12.24,165.56,35.4C827.93,77.22,886,95.24,951.2,90c86.53-7,172.46-45.71,248.8-84.81V0Z" fill="%23254d32"/></svg>');
        background-size: cover;
        z-index: -1;
        animation: wave 15s linear infinite;
    }
    
    @keyframes wave {
        0% { background-position-x: 0; }
        100% { background-position-x: 1200px; }
    }
    
    /* Cow animation */
    .cow-float {
        animation: floating 6s ease-in-out infinite;
        filter: drop-shadow(0 5px 5px rgba(0,0,0,0.1));
    }
    
    @keyframes floating {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-15px); }
        100% { transform: translateY(0px); }
    }
    
    /* Card hover effect */
    .feature-card {
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05) !important;
        height: 100%;
        display: flex;
        flex-direction: column;
        border-radius: 16px !important;
        border: 1px solid rgba(0,0,0,0.1) !important;
    }
    
    .feature-card:hover {
        transform: translateY(-10px) scale(1.02);
        box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1), 0 10px 10px -5px rgba(0,0,0,0.04) !important;
    }
    
    /* Custom button */
    .stButton>button {
        border-radius: 12px !important;
        padding: 12px 24px !important;
        transition: all 0.3s ease !important;
    }
    
    .primary-btn {
        background: linear-gradient(135deg, var(--primary), var(--secondary)) !important;
        border: none !important;
        font-weight: 600 !important;
        letter-spacing: 0.5px !important;
        position: relative;
        overflow: hidden;
        color: white !important;
        font-size: 1.1rem !important;
    }
    
    .primary-btn:hover {
        box-shadow: 0 5px 15px rgba(58, 125, 68, 0.4) !important;
        transform: translateY(-2px);
    }
    
    /* Feature icons */
    .feature-icon {
        font-size: 2.5rem !important;
        margin-bottom: 1rem !important;
        background: linear-gradient(135deg, var(--primary), var(--secondary));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    /* Testimonial styling */
    .testimonial-card {
        background: white;
        border-radius: 16px;
        position: relative;
        overflow: hidden;
        box-shadow: 0 10px 30px rgba(0,0,0,0.05);
        border: 1px solid rgba(0,0,0,0.1);
    }
    
    /* Back button styling */
    .back-button {
        position: absolute;
        top: 20px;
        left: 20px;
        z-index: 1000;
        background: rgba(255,255,255,0.8);
        border-radius: 50%;
        width: 40px;
        height: 40px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        cursor: pointer;
        transition: all 0.3s;
    }
    
    .back-button:hover {
        background: white;
        transform: scale(1.1);
    }
    
    /* Enhanced card styling */
    .enhanced-card {
        border-radius: 16px !important;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08) !important;
        transition: all 0.3s ease !important;
        border: none !important;
    }
    
    .enhanced-card:hover {
        box-shadow: 0 8px 30px rgba(0,0,0,0.12) !important;
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .hero-text h1 {
            font-size: 2.5rem !important;
        }
        
        .feature-card {
            margin-bottom: 1rem !important;
        }
        
        .back-button {
            top: 10px;
            left: 10px;
        }
    }
</style>
""", unsafe_allow_html=True)

# Grass background element
st.markdown('<div class="grass-bg"></div>', unsafe_allow_html=True)

# Back button functionality
def back_button():
    if st.button("←", key="back_button", help="Go back to homepage"):
        st.switch_page("app.py")

# Check if we're on a feature page (not the main page) - UPDATED to use st.query_params
current_page = st.query_params.get("page", [""])[0]
if current_page and current_page != "app":
    back_button()

def main():
    # Hero Section
    col1, col2 = st.columns([1.2, 1], gap="large")
    with col1:
        st.markdown("""
        <div class="hero-text" style="margin-top: -10px;">
            <h1 style="font-size: 4rem; font-weight: 800; color: var(--secondary); line-height: 1.1; margin-bottom: 1rem;">
            <span style="color: var(--primary);">CATTLE</span>TRACK
            </h1>
            <p style="font-size: 1.8rem; color: #555; font-family: 'Poppins', sans-serif; margin-bottom: 2rem;">
            Herd Intelligence Platform
            </p>
            <div style="border-left: 4px solid var(--accent); padding-left: 1.5rem; margin: 2.5rem 0;">
                <p style="font-size: 1.2rem; color: #555; line-height: 1.6;">
                Advanced livestock analytics powered by computer vision and machine learning to optimize your herd's health and productivity.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # CTA Buttons
        btn_col1, btn_col2 = st.columns([1, 1.5], gap="medium")
        with btn_col1:
            if st.button("🚜 Access Dashboard", key="login_btn", 
                        help="Secure login for farm managers", use_container_width=True):
                with st.spinner("Connecting to your herd..."):
                    time.sleep(1.2)
                    st.switch_page("pages/1_login.py")
        
        with btn_col2:
            if st.button("📞 Request Demo", key="demo_btn", 
                        help="Schedule a personalized demo", use_container_width=True):
                st.session_state.demo_requested = True
                st.toast("Demo requested! We'll contact you shortly.", icon="📞")
        
        # Stats
        st.markdown("""
        <div style="margin-top: 3rem; display: flex; gap: 1rem; text-align: center;">
            <div style="flex: 1; background: white; border-radius: 12px; padding: 1.5rem; box-shadow: 0 4px 12px rgba(0,0,0,0.05);" class="enhanced-card">
                <div style="font-size: 2rem; font-weight: 700; color: var(--primary);">35%</div>
                <div style="font-weight: 600; color: var(--dark);">Cost Reduction</div>
            </div>
            <div style="flex: 1; background: white; border-radius: 12px; padding: 1.5rem; box-shadow: 0 4px 12px rgba(0,0,0,0.05);" class="enhanced-card">
                <div style="font-size: 2rem; font-weight: 700; color: var(--primary);">18%</div>
                <div style="font-weight: 600; color: var(--dark);">Yield Increase</div>
            </div>
            <div style="flex: 1; background: white; border-radius: 12px; padding: 1.5rem; box-shadow: 0 4px 12px rgba(0,0,0,0.05);" class="enhanced-card">
                <div style="font-size: 2rem; font-weight: 700; color: var(--primary);">24/7</div>
                <div style="font-weight: 600; color: var(--dark);">Monitoring</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="position: relative; height: 100%; min-height: 500px;">
            <img src="https://cdn-icons-png.flaticon.com/512/6856/6856039.png" 
                 class="cow-float" 
                 style="width: 220px; position: absolute; top: 30px; left: 30px;">
            <img src="https://cdn-icons-png.flaticon.com/512/3069/3069172.png" 
                 class="cow-float" 
                 style="width: 200px; position: absolute; top: 120px; right: 40px; animation-delay: 0.5s;">
            <img src="https://cdn-icons-png.flaticon.com/512/3069/3069197.png" 
                 class="cow-float" 
                 style="width: 240px; position: absolute; bottom: 30px; left: 35%; animation-delay: 1s;">
            <div style="position: absolute; width: 400px; height: 400px; border-radius: 50%; background: linear-gradient(135deg, rgba(58,125,68,0.1), rgba(255,145,77,0.1)); top: 50%; left: 50%; transform: translate(-50%, -50%); z-index: -1;"></div>
        </div>
        """, unsafe_allow_html=True)

    # Features Section
    st.markdown("""
    <div style="margin: 6rem 0 4rem;">
        <h2 style="text-align: center; color: var(--secondary); font-size: 2.5rem; position: relative; margin-bottom: 3rem;">
        Precision Livestock Features
        </h2>
    </div>
    """, unsafe_allow_html=True)
    
    features = [
        {
            "icon": "👁️", 
            "title": "DISEASE PREDICTION", 
            "desc": "Real-time cattle monitoring with facial recognition and early disease detection with 92% accuracy", 
            "color": "#3a7d44",
            "page": "pages/4_Disease_Prediction.py"
        },
        {
            "icon": "🤖", 
            "title": "AI CHATBOT", 
            "desc": "Get instant answers to your livestock management questions with our 24/7 AI assistant", 
            "color": "#2b5876",
            "page": "pages/5_Chatbot.py"
        },
        {
            "icon": "📈", 
            "title": "MILK OPTIMIZATION", 
            "desc": "Yield prediction and feeding recommendations to maximize your dairy production", 
            "color": "#3a7d44",
            "page": "pages/7_Milk_Optimization.py"
        },
        {
            "icon": "👩🏻‍⚕️", 
            "title": "VET CONSULTATION", 
            "desc": "Connect directly with veterinary specialists for expert advice on herd health", 
            "color": "#ff914d",
            "page": "pages/3_connect_with_doctor.py"
        },
        {
            "icon": "🌽", 
            "title": "MARKETPLACE", 
            "desc": "Buy and sell livestock and products through our trusted agricultural network", 
            "color": "#254d32",
            "page": "pages/6_Marketplace.py"
        },
        {
            "icon": "📊", 
            "title": "REAL TIME HEALTH TRACKER", 
            "desc": "Comprehensive dashboards with key performance indicators for your entire operation", 
            "color": "#5a3d5c",
            "page": "pages/8_Farm_Analytics.py"
        }
    ]

    # Create 2 rows of 3 columns each for features
    for row in range(0, len(features), 3):
        cols = st.columns(3, gap="large")
        for i in range(3):
            if row + i < len(features):
                feature = features[row + i]
                with cols[i]:
                    container = st.container(border=True)
                    container.markdown(f"""
                    <div style="padding: 1.5rem;">
                        <div class="feature-icon" style="font-size: 2.5rem; margin-bottom: 1rem;">{feature['icon']}</div>
                        <h3 style="margin: 0 0 1rem; color: {feature['color']};">{feature['title']}</h3>
                        <p style="color: #555; margin-bottom: 1.5rem;">{feature['desc']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Use st.link_button for better navigation
                    if container.button("Learn More →", key=f"feature_{row+i}_btn", 
                                       use_container_width=True,
                                       help=f"Go to {feature['title']} page"):
                        st.switch_page(feature['page'])

    # Testimonial Section
    st.markdown("""
    <div style="margin: 6rem 0 4rem;">
        <h2 style="text-align: center; color: var(--secondary); font-size: 2.5rem; position: relative; margin-bottom: 3rem;">
        Trusted by Dairy Farms
        </h2>
    </div>
    """, unsafe_allow_html=True)
    
    testimonial_col1, testimonial_col2 = st.columns([1, 1], gap="large")
    
    with testimonial_col1:
        st.markdown("""
        <div class="testimonial-card" style="padding: 2.5rem;">
            <div style="display: flex; align-items: center; margin-bottom: 1.5rem;">
                <div style="width: 60px; height: 60px; border-radius: 50%; background-color: #f0f0f0; display: flex; align-items: center; justify-content: center; margin-right: 1rem; font-size: 1.5rem;">🏆</div>
                <div>
                    <div style="font-weight: 700; font-size: 1.2rem;">feature</div>
                    <div style="color: var(--primary); font-size: 0.9rem;"></div>
                </div>
            </div>
            <p style="font-size: 1.1rem; line-height: 1.6; color: #555; font-style: italic; margin-bottom: 1.5rem;">
            "SmartCow reduced our veterinary costs by 35% and increased milk yield by 18% in the first year. The disease prediction system caught three cases of mastitis early, saving us thousands."
            </p>
            <div style="display: flex; gap: 0.5rem;">
                <span style="color: gold;">★</span>
                <span style="color: gold;">★</span>
                <span style="color: gold;">★</span>
                <span style="color: gold;">★</span>
                <span style="color: gold;">★</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with testimonial_col2:
        st.markdown("""
        <div class="testimonial-card" style="padding: 2.5rem;">
            <div style="display: flex; align-items: center; margin-bottom: 1.5rem;">
                <div style="width: 60px; height: 60px; border-radius: 50%; background-color: #f0f0f0; display: flex; align-items: center; justify-content: center; margin-right: 1rem; font-size: 1.5rem;">🌎</div>
                <div>
                    <div style="font-weight: 700; font-size: 1.2rem;">feature</div>
                    <div style="color: var(--primary); font-size: 0.9rem;"></div>
                </div>
            </div>
            <p style="font-size: 1.1rem; line-height: 1.6; color: #555; font-style: italic; margin-bottom: 1.5rem;">
            "The milk optimization features helped us reduce feed costs by 22% while maintaining yield. The 24/7 monitoring gives us peace of mind knowing our herd is always cared for."
            </p>
            <div style="display: flex; gap: 0.5rem;">
                <span style="color: gold;">★</span>
                <span style="color: gold;">★</span>
                <span style="color: gold;">★</span>
                <span style="color: gold;">★</span>
                <span style="color: gold;">★</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # CTA Section
    st.markdown("""
    <div style="margin: 6rem 0; text-align: center; padding: 4rem 2rem; background: linear-gradient(135deg, var(--primary), var(--secondary)); border-radius: 16px; color: white;">
        <h2 style="font-size: 2.5rem; margin-bottom: 1.5rem;">Ready to Transform Your Herd Management?</h2>
        <p style="font-size: 1.2rem; margin-bottom: 2.5rem; max-width: 700px; margin-left: auto; margin-right: auto;">
        Join hundreds of farms using SmartCow to optimize their livestock operations with AI-powered insights.
        </p>
        <button onclick="window.location.href='pages/1_login.py'" style="background: white; color: var(--primary); border: none; padding: 12px 32px; border-radius: 12px; font-weight: 600; font-size: 1.1rem; cursor: pointer; transition: all 0.3s;">
            Get Started Today
        </button>
    </div>
    """, unsafe_allow_html=True)

    # Footer
    st.markdown("""
    <div style="margin-top: 4rem; background: white; padding: 3rem 0; border-top: 1px solid #eee;">
        <div style="max-width: 1200px; margin: 0 auto; padding: 0 2rem;">
            <div style="display: flex; flex-wrap: wrap; gap: 3rem; margin-bottom: 3rem;">
                <div style="flex: 1; min-width: 200px;">
                    <h3 style="color: var(--secondary); margin-bottom: 1.5rem;">SmartCow</h3>
                    <p style="color: #666; line-height: 1.6;">
                    Advanced livestock analytics powered by computer vision and machine learning.
                    </p>
                </div>
                <div style="flex: 1; min-width: 200px;">
                    <h4 style="color: var(--secondary); margin-bottom: 1.5rem;">Features</h4>
                    <ul style="list-style: none; padding: 0; color: #666; line-height: 2;">
                        <li>Disease Prediction</li>
                        <li>Milk Optimization</li>
                        <li>Vet Consultation</li>
                        <li>Farm Analytics</li>
                    </ul>
                </div>
                <div style="flex: 1; min-width: 200px;">
                    <h4 style="color: var(--secondary); margin-bottom: 1.5rem;">Company</h4>
                    <ul style="list-style: none; padding: 0; color: #666; line-height: 2;">
                        <li>About Us</li>
                        <li>Careers</li>
                        <li>Contact</li>
                        <li>Blog</li>
                    </ul>
                </div>
                <div style="flex: 1; min-width: 200px;">
                    <h4 style="color: var(--secondary); margin-bottom: 1.5rem;">Contact</h4>
                    <ul style="list-style: none; padding: 0; color: #666; line-height: 2;">
                        <li>smartcow@gmail.com</li>
                        <li>+91 9786290001</li>
                        <li>...........</li>
                    </ul>
                </div>
            </div>
            <div style="border-top: 1px solid #eee; padding-top: 2rem; text-align: center; color: #888; font-size: 0.9rem;">
                © 2023 SmartCow Technologies. All rights reserved.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()