import firebase_admin
from firebase_admin import credentials, db

# Initialize Firebase
if not firebase_admin._apps:
    cred = credentials.Certificate("firebase_config.json")  # Ensure this path is correct
    initialize_app(cred, {
        'databaseURL': 'https://smart-cow-management-app-default-rtdb.firebaseio.com/'  # Your Firebase URL
    })
