import streamlit as st
import firebase_admin
from firebase_admin import db

# Initialize Firebase if not done already
if not firebase_admin._apps:
    cred = credentials.Certificate("firebase_config.json")
    firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://smart-cow-management-app-default-rtdb.firebaseio.com/'
    })

st.title("🐄 Dashboard: Cow Details")

# Fetch all cows from Firebase
def get_all_cows():
    cows = db.reference("/cows").get()  # Get all cow records
    return cows

# Display cow data
cows = get_all_cows()

if cows:
    for cow_id, cow_data in cows.items():
        st.write(f"**Cow Name**: {cow_data['name']}")
        st.write(f"**Breed**: {cow_data['breed']}")
        st.write(f"**Age**: {cow_data['age']} years")
        st.write(f"**Location**: {cow_data['location']}")
        st.write(f"**Milk Yield**: {cow_data['milk_yield']} liters/day")
        st.write(f"**Vaccination Status**: {cow_data['vaccination_status']}")
        st.write(f"**Pregnancy Status**: {cow_data['pregnancy_status']}")
        st.write(f"**Symptoms**: {cow_data['symptoms']}")
        st.write("---")
else:
    st.write("No cow data available.")
