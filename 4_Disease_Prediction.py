import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array
from PIL import Image

def run():
    st.set_page_config(page_title="🐄 Cow Disease Prediction", layout="centered")

    st.title("🐄 Cow Disease Prediction")
    st.write("From Diagnosis to Care – Your Cow’s Health in One Click")

    @st.cache_resource
    def load_prediction_model():
        model = load_model("models/cow_model.h5")  # Update path if needed
        return model

    model = load_prediction_model()

    # Print the model's input shape to verify what the model expects
    st.write("Model Input Shape:", model.input_shape)

    # Get input shape from model
    input_shape = model.input_shape  # e.g., (None, 240, 240, 3) or (None, 57600)
    expected_height = input_shape[1]
    expected_width = input_shape[2]

    # File uploader
    uploaded_file = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)

        # Display the image with updated Streamlit parameter
        st.image(image, caption="Uploaded Cow Image", use_container_width=True)

        # Resize image to match the model's expected input shape (e.g., 240x240)
        img = image.resize((expected_width, expected_height))
        img_array = img_to_array(img)

        # Normalize image values between 0 and 1
        img_array = img_array / 255.0

        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)

        # If the model expects a flattened input (e.g., 57600), flatten the image array
        if len(model.input_shape) == 2:
            img_array = img_array.flatten().reshape(1, -1)

        # Predict
        prediction = model.predict(img_array)

        # Get predicted class and its probability
        predicted_class = np.argmax(prediction)
        class_labels = ["Healthy", "Lumpy Skin Disease", "Mastitis", "Foot and Mouth Disease", "Another Disease"]
        disease_name = class_labels[predicted_class]
        confidence = np.max(prediction)

        # Display the predicted disease
        st.markdown("### 🩺 Prediction Result:")
        st.success(f"**Disease Detected:** {disease_name}")
        st.info(f"Confidence: {confidence:.2%}")

        # Display probabilities for all classes
        st.markdown("### 💡 Disease Probabilities:")
        for i, label in enumerate(class_labels):
            st.write(f"{label}: {prediction[0][i]:.2%}")

        # Provide remedy or suggestion based on the prediction
        if disease_name == "Healthy":
            st.markdown("### ✅ No Disease Detected!")
        elif disease_name == "Lumpy Skin Disease":
            st.markdown("### 🐄 Remedy for Lumpy Skin Disease:")
            st.write("""
            - **Antibiotics**: Used to treat secondary bacterial infections that can occur due to skin lesions.
            - **Anti-inflammatory Painkillers**: Can help manage pain, reduce inflammation, and encourage appetite in affected animals.
            - **Wound Care**: Applying antiseptics or wound dressings to skin lesions reduces the risk of fly strike and secondary infections.
            - **Vector Control**: Using insect repellents or mosquito nets to protect cattle from biting flies that can transmit the virus.
            """)
        elif disease_name == "Mastitis":
            st.markdown("### 🐄 Remedy for Mastitis:")
            st.write("""
            - **Antibiotics**: If a bacterial infection is present, antibiotics such as dicloxacillin, cephalexin, clindamycin, or erythromycin are prescribed.
            - **Breast Emptying**: Frequent breastfeeding or pumping helps to remove milk and reduce pressure in the breast, aiding in healing.
            - **Pain Relief**: Over-the-counter pain relievers like acetaminophen (Tylenol) or ibuprofen (Advil, Motrin) can help manage pain and discomfort.
            - **Warm Compresses**: Applying warm compresses to the breast can help relieve pain and improve milk flow.
            """)
        elif disease_name == "Foot and Mouth Disease":
            st.markdown("### 🐄 Remedy for Foot and Mouth Disease:")
            st.write("""
            - **Immediately isolate the infected animal.**
            - **Consult a veterinarian** for appropriate vaccination.
            - **Disinfect the environment** to prevent further spread.
            """)
        else:
            st.markdown("### 🐄 Remedy for Another Disease:")
            st.write("Consult a veterinarian for appropriate treatment.")
if __name__ == "__main__":
    run()
