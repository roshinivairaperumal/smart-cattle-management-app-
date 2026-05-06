import streamlit as st
from firebase_admin import credentials, initialize_app, db
import firebase_admin
import re
import hashlib

# Firebase Setup
if not firebase_admin._apps:
    try:
        cred = credentials.Certificate("/Users/anusha/Desktop/smart cow management app/firebase_config.json")
        initialize_app(cred, {
            'databaseURL': 'https://smart-cow-management-app-default-rtdb.firebaseio.com/'
        })
    except Exception as e:
        st.error(f"Firebase initialization error: {e}")

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #2E8B57;
        margin-bottom: 2rem;
    }
    .auth-container {
        max-width: 400px;
        margin: 0 auto;
        padding: 2rem;
        border-radius: 10px;
        background-color: #f8f9fa;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .btn-primary {
        background-color: #2E8B57;
        color: white;
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 5px;
        width: 100%;
        cursor: pointer;
        font-size: 1rem;
    }
    .btn-primary:hover {
        background-color: #26734d;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'auth_tab' not in st.session_state:
    st.session_state.auth_tab = "signin"
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user' not in st.session_state:
    st.session_state.user = None

# Simple password hashing
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Email validation function
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Password validation function
def is_valid_password(password):
    if len(password) < 6:
        return False, "Password must be at least 6 characters long"
    return True, ""

# Sign Up function
def sign_up(email, password, confirm_password, name):
    if not is_valid_email(email):
        return False, "Please enter a valid email address"
    
    if password != confirm_password:
        return False, "Passwords do not match"
    
    valid, message = is_valid_password(password)
    if not valid:
        return False, message
    
    try:
        # Check if email already exists
        users_ref = db.reference("/users")
        users = users_ref.get()
        
        if users:
            for uid, user_data in users.items():
                if user_data.get("email") == email:
                    return False, "Email already exists"
        
        # Create new user in database
        new_user_ref = users_ref.push()
        user_data = {
            "email": email,
            "password": hash_password(password),  # Store hashed password
            "name": name,
            "created_at": {".sv": "timestamp"}
        }
        
        new_user_ref.set(user_data)
        return True, "Account created successfully!"
        
    except Exception as e:
        return False, f"Error creating account: {str(e)}"

# Sign In function - FIXED
def sign_in(email, password):
    if not email or not password:
        return False, "Please fill in all fields"
    
    try:
        # Get all users from database
        users_ref = db.reference("/users")
        users = users_ref.get()
        
        if users:
            for uid, user_data in users.items():
                if user_data.get("email") == email:
                    # Compare hashed passwords - FIXED
                    stored_password_hash = user_data.get("password")
                    input_password_hash = hash_password(password)
                    
                    if stored_password_hash == input_password_hash:
                        st.session_state.user = user_data
                        st.session_state.user['uid'] = uid
                        st.session_state.logged_in = True
                        return True, "Login successful!"
                    else:
                        return False, "Invalid password"
            
            return False, "Email not found. Please sign up first."
        else:
            return False, "No users found. Please sign up first."
            
    except Exception as e:
        return False, f"Login error: {str(e)}"

# Main Auth Component
st.markdown('<h1 class="main-header">🐮 Smart Cow Management System</h1>', unsafe_allow_html=True)

# Check if user is already logged in
if st.session_state.logged_in and st.session_state.user:
    st.success(f"Welcome back, {st.session_state.user.get('name', 'User')}!")
    
    col1, col2, col3 = st.columns([2, 1, 1])
    with col2:
        if st.button("🚀 Go to Dashboard", use_container_width=True):
            st.switch_page("pages/dashboard.py")
    with col3:
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user = None
            st.rerun()
    
else:
    # Auth container
    st.markdown('<div class="auth-container">', unsafe_allow_html=True)
    
    # Tabs for Sign In/Sign Up
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔐 Sign In", 
                    use_container_width=True,
                    type="primary" if st.session_state.auth_tab == "signin" else "secondary"):
            st.session_state.auth_tab = "signin"
            st.rerun()
    with col2:
        if st.button("📝 Sign Up",
                    use_container_width=True,
                    type="primary" if st.session_state.auth_tab == "signup" else "secondary"):
            st.session_state.auth_tab = "signup"
            st.rerun()
    
    st.markdown("---")
    
    # Sign In Form
    if st.session_state.auth_tab == "signin":
        st.subheader("🔐 Sign In to Your Account")
        
        with st.form("signin_form"):
            email = st.text_input("📧 Email Address", placeholder="Enter your email")
            password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
            
            if st.form_submit_button("Sign In", use_container_width=True, type="primary"):
                success, message = sign_in(email, password)
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
    
    # Sign Up Form
    else:
        st.subheader("📝 Create New Account")
        
        with st.form("signup_form"):
            name = st.text_input("👤 Full Name", placeholder="Enter your full name")
            email = st.text_input("📧 Email Address", placeholder="Enter your email")
            password = st.text_input("🔒 Password", type="password", placeholder="Create a password (min. 6 chars)")
            confirm_password = st.text_input("🔒 Confirm Password", type="password", placeholder="Confirm your password")
            
            if st.form_submit_button("Create Account", use_container_width=True, type="primary"):
                success, message = sign_up(email, password, confirm_password, name)
                if success:
                    st.success(message)
                    st.session_state.auth_tab = "signin"
                    st.rerun()
                else:
                    st.error(message)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Debug section to check database contents
with st.expander("🔧 Debug Database (Admin View)"):
    try:
        users_ref = db.reference("/users")
        users = users_ref.get()
        if users:
            st.write("Users in database:")
            for uid, user_data in users.items():
                st.write(f"UID: {uid}")
                st.write(f"Email: {user_data.get('email')}")
                st.write(f"Name: {user_data.get('name')}")
                st.write(f"Password Hash: {user_data.get('password')}")
                st.write("---")
        else:
            st.write("No users found in database")
    except Exception as e:
        st.write(f"Error accessing database: {e}")

# Footer
st.markdown("---")
st.caption("© 2024 Smart Cow Management System | Secure Authentication")