import streamlit as st
from firebase_admin import credentials, initialize_app, db
import firebase_admin
import qrcode
from io import BytesIO
import uuid
import base64


# Firebase Setup (make sure it's the same as in login.py)
from firebase_admin import credentials, initialize_app

if not firebase_admin._apps:
    cred = credentials.Certificate("firebase_config.json")  # Path to your Firebase config
    initialize_app(cred, {
        'databaseURL': 'https://smart-cow-management-app-default-rtdb.firebaseio.com/'  # Your Firebase Realtime Database URL
    })

# Assuming the user is logged in (login handling is done earlier)
if "user" not in st.session_state:
    st.warning("Please log in first.")
    st.stop()

st.title("🐄 Register a New Cow")

# Function to generate QR Code
def generate_qr_code(data):
    qr = qrcode.make(data)
    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    return buffer.getvalue()

# Function to save cow details to the Firebase Realtime Database
def save_cow_to_db(cow_id, cow_data):
    db.reference(f"/cows/{cow_id}").set(cow_data)

# Function to render QR code and make it downloadable
def render_qr_download(cow_id, qr_bytes):
    st.image(qr_bytes, caption="Cow QR Code", width=200)
    b64 = base64.b64encode(qr_bytes).decode()
    href = f'<a href="data:image/png;base64,{b64}" download="{cow_id}_qr.png">📥 Download QR Code</a>'
    st.markdown(href, unsafe_allow_html=True)

# Form for registering cow details
with st.form("cow_form"):
    name = st.text_input("Cow Name")
    age = st.number_input("Age (in years)", min_value=0)  # Fixed argument issue here
    breed = st.text_input("Breed")
    location = st.text_input("Location (Optional)")
    milk_yield = st.number_input("Milk Yield per Day (liters)", min_value=0.0)
    vaccination_status = st.selectbox("Vaccination Status", options=["Yes", "No", "Unknown"])
    pregnancy_status = st.selectbox("Pregnancy Status", options=["Yes", "No", "Unknown"])
    symptoms = st.selectbox("Symptoms", options=["None", "Cough", "Limping", "Diarrhea", "Other"])
    upload_image = st.file_uploader("Upload Cow Image", type=["jpg", "jpeg", "png"])

    # Adding the submit button inside the form context
    submit = st.form_submit_button("✅ Save Cow")

# Handling form submission
if submit:
    # Basic validation
    if not name or not breed:
        st.error("Please fill in required fields: Name and Breed.")
    else:
        # Create a unique cow ID
        cow_id = str(uuid.uuid4())[:8]  # Unique cow ID (first 8 characters)
        
        # Prepare cow data for Firebase
        cow_data = {
            "id": cow_id,
            "name": name,
            "age": age,
            "breed": breed,
            "location": location,
            "milk_yield": milk_yield,
            "vaccination_status": vaccination_status,
            "pregnancy_status": pregnancy_status,
            "symptoms": symptoms,
            "owner": st.session_state.user.get("email")  # Assuming the user's email is in the session state
        }

        # Save cow data to Firebase
        save_cow_to_db(cow_id, cow_data)
        st.success(f"Cow '{name}' registered successfully! ✅")

        # Generate and display QR code for the cow
        qr_bytes = generate_qr_code(cow_id)
        render_qr_download(cow_id, qr_bytes)

        # Option to add another cow
        if st.button("➕ Add Another Cow"):
            st.experimental_rerun()
