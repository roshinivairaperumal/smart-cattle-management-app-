import streamlit as st
import os
import requests
import time
from datetime import datetime
import tempfile
import re

# Check and install missing packages
try:
    from gtts import gTTS
except ImportError:
    os.system("pip install gtts")
    from gtts import gTTS

try:
    import speech_recognition as sr
except ImportError:
    os.system("pip install SpeechRecognition")
    import speech_recognition as sr

# Custom CSS for better styling
st.markdown("""
<style>
    .chat-container {
        max-height: 400px;
        overflow-y: auto;
        padding: 10px;
        border: 1px solid #e6e6e6;
        border-radius: 10px;
        margin-bottom: 20px;
        background-color: #fafafa;
    }
    .user-message {
        background-color: #e3f2fd;
        padding: 12px;
        border-radius: 15px;
        margin: 8px 0;
        border-left: 4px solid #2196f3;
        max-width: 80%;
        margin-left: auto;
    }
    .assistant-message {
        background-color: #f3e5f5;
        padding: 12px;
        border-radius: 15px;
        margin: 8px 0;
        border-left: 4px solid #9c27b0;
        max-width: 80%;
        margin-right: auto;
    }
    .timestamp {
        font-size: 0.8em;
        color: #666;
        margin-top: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'language' not in st.session_state:
    st.session_state.language = "English"
if 'ollama_available' not in st.session_state:
    st.session_state.ollama_available = False

# Check Ollama status
def check_ollama():
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        st.session_state.ollama_available = response.status_code == 200
        return st.session_state.ollama_available
    except:
        st.session_state.ollama_available = False
        return False

# Add welcome message
if not st.session_state.messages:
    welcome_msg = {
        "English": "Welcome to DairyMate! Ask me anything about cows or dairy farming.",
        "Tamil": "டேரிமேட் செயலியை வரவேற்கிறோம்! பால் மாடுகள் அல்லது பால் வளர்ப்பு பற்றி கேளுங்கள்."
    }
    st.session_state.messages.append({
        "role": "assistant",
        "content": welcome_msg.get(st.session_state.language, welcome_msg["English"]),
        "timestamp": datetime.now().strftime("%H:%M:%S")
    })

# Enhanced Dairy expert context with more specific prompts
DAIRY_EXPERT = {
    "English": """You are DairyPro, an expert dairy farming assistant. Provide accurate, practical information about dairy farming and cows.

IMPORTANT: 
1. Only answer questions related to cows and dairy farming
2. If a question is not related to these topics, politely decline to answer
3. Keep responses concise (2-3 paragraphs maximum), factual, and actionable
4. If unsure, say 'I don't have specific information about that dairy farming topic'
5. Always respond in the same language as the user's question""",
    
    "Tamil": """நீங்கள் டெயரிப்ரோ, ஒரு நிபுணர் பால் வளர்ப்பு உதவியாளர். பால் வளர்ப்பு மற்றும் மாடுகள் பற்றி துல்லியமான, நடைமுறை தகவல்களை வழங்குங்கள்.

முக்கியம்: 
1. பசுக்கள் மற்றும் பால் வளர்ப்பு தொடர்பான கேள்விகளுக்கு மட்டுமே பதிலளிக்கவும்
2. இந்த தலைப்புகளுடன் தொடர்பில்லாத கேள்விகளுக்கு, மன்னிக்கவும் என்று சொல்லுங்கள்
3. பதில்களை சுருக்கமாக (2-3 பத்திகள்), உண்மையான, மற்றும் நடைமுறைத்தன்மையுடன் வழங்குங்கள்
4. உறுதியாக தெரியவில்லை என்றால், 'இந்த பால் வளர்ப்பு தலைப்பைப் பற்றி எனக்கு குறிப்பிட்ட தகவல்கள் இல்லை' என்று சொல்லுங்கள்
5. பயனரின் கேள்வியின் அதே மொழியில் எப்போதும் பதிலளிக்கவும்"""
}

# Tamil translations for the interface
TAMIL_TRANSLATIONS = {
    "Your intelligent dairy farming companion": "உங்கள் அறிவார்ந்த பால் வளர்ப்பு உதவியாளர்",
    "Ollama:": "ஓல்லாமா:",
    "Language:": "மொழி:",
    "Check Connection": "இணைப்பை சரிபார்க்க",
    "Select Language:": "மொழியை தேர்ந்தெடுக்கவும்:",
    "Conversation": "உரையாடல்",
    "Ask a Question": "கேள்வி கேளுங்கள்",
    "Choose input method:": "உள்ளீட்டு முறையை தேர்ந்தெடுக்கவும்:",
    "Text": "உரை",
    "Voice": "குரல்",
    "Speak Your Question": "உங்கள் கேள்வியை பேசுங்கள்",
    "Type your dairy question here...": "உங்கள் பால் கேள்வியை இங்கே தட்டச்சு செய்யவும்...",
    "Read Response": "பதிலை வாசிக்க",
    "Clear Chat": "உரையாடலை அழி",
    "Example Questions": "மாதிரி கேள்விகள்",
    "Instructions:": "வழிமுறைகள்:",
    "Ollama is not connected. Please make sure Ollama is running on localhost:11434": "ஓல்லாமா இணைக்கப்படவில்லை. ஓல்லாமா localhost:11434 இல் இயங்குகிறது என்பதை உறுதிப்படுத்தவும்",
    "Connected": "இணைக்கப்பட்டது",
    "Disconnected": "இணைப்பு துண்டிக்கப்பட்டது",
    "Analyzing your question...": "உங்கள் கேள்வியை பகுப்பாய்வு செய்கிறது...",
    "Thinking...": "சிந்திக்கிறது...",
    "Listening... Speak now (5 seconds)": "கேட்கிறது... இப்போது பேசுங்கள் (5 வினாடிகள்)",
    "Could not understand audio. Please try again.": "ஆடியோவை புரிந்து கொள்ள முடியவில்லை. தயவு செய்து மீண்டும் முயற்சிக்கவும்.",
    "Speech recognition error:": "பேச்சு அங்கீகார பிழை:",
    "Microphone error:": "மைக்ரோஃபோன் பிழை:",
    "Audio error:": "ஆடியோ பிழை:",
    "Make sure Ollama is running: `ollama serve`": "ஓல்லாமா இயங்குகிறது என்பதை உறுதிப்படுத்தவும்: `ollama serve`",
    "Download a model: `ollama pull llama2` or `ollama pull tinyllama`": "ஒரு மாதிரியை பதிவிறக்கவும்: `ollama pull llama2` அல்லது `ollama pull tinyllama`",
    "Ask about cattle breeds, milk production, health issues, or farm management": "மாடுகளின் இனங்கள், பால் உற்பத்தி, ஆரோக்கிய பிரச்சினைகள் அல்லது பண்ணை மேலாண்மை பற்றி கேளுங்கள்"
}

def text_to_speech(text):
    try:
        if not text.strip():
            return
            
        # Create temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
            tts = gTTS(
                text=text,
                lang='ta' if st.session_state.language == "Tamil" else 'en',
                slow=False
            )
            tts.save(tmp_file.name)
            
            # Read and play audio
            audio_bytes = open(tmp_file.name, 'rb').read()
            st.audio(audio_bytes, format='audio/mp3')
            
            # Clean up
            os.unlink(tmp_file.name)
            
    except Exception as e:
        error_msg = f"ஆடியோ பிழை: {str(e)}" if st.session_state.language == "Tamil" else f"Audio error: {str(e)}"
        st.error(error_msg)

def voice_to_text():
    try:
        r = sr.Recognizer()
        with sr.Microphone() as source:
            listening_msg = TAMIL_TRANSLATIONS["Listening... Speak now (5 seconds)"] if st.session_state.language == "Tamil" else "Listening... Speak now (5 seconds)"
            st.info(listening_msg)
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source, timeout=5, phrase_time_limit=4)
            
            lang_code = 'ta-IN' if st.session_state.language == "Tamil" else 'en-US'
            text = r.recognize_google(audio, language=lang_code)
            return text
            
    except sr.UnknownValueError:
        error_msg = TAMIL_TRANSLATIONS["Could not understand audio. Please try again."] if st.session_state.language == "Tamil" else "Could not understand audio. Please try again."
        st.error(error_msg)
        return None
    except sr.RequestError as e:
        error_msg = TAMIL_TRANSLATIONS["Speech recognition error:"] if st.session_state.language == "Tamil" else "Speech recognition error:"
        st.error(f"{error_msg} {e}")
        return None
    except Exception as e:
        error_msg = TAMIL_TRANSLATIONS["Microphone error:"] if st.session_state.language == "Tamil" else "Microphone error:"
        st.error(f"{error_msg} {str(e)}")
        return None

def is_dairy_related(query):
    """Check if the query is related to dairy farming or cows"""
    dairy_keywords = {
        "English": ["cow", "cows", "dairy", "milk", "cattle", "calf", "calves", "farm", "farming", 
                   "breed", "milking", "udder", "mastitis", "feed", "fodder", "pasture", "veterinary",
                   "vaccine", "vaccination", "lactation", "butter", "cheese", "yogurt", "curd", "ghee",
                   "animal", "livestock", "buffalo", "goat", "sheep", "herd", "graze", "shed", "barn",
                   "eat", "eating", "food", "not eating", "health", "sick", "disease", "ill", "medicine",
                   "not eat", "won't eat", "refuse food", "appetite", "hunger"],
        "Tamil": ["மாடு", "மாடுகள்", "பால்", "பண்ணை", "கன்று", "கன்றுகள்", "இனப்பெருக்கம்", "தீனி", 
                 "வைக்கோல்", "மாட்டு", "ஆடு", "ஆடுகள்", "வளர்ப்பு", "மாஸ்டிட்டிஸ்", "கறப்பது", "கறவை",
                 "பால் உற்பத்தி", "தடுப்பூசி", "மருத்துவம்", "வெண்ணெய்", "தயிர்", "பாலாடைக்கட்டி", "நெய்",
                 "மந்தை", "மேய்ச்சல்", "தொழுவம்", "கால்நடை", "உணவு", "சாப்பிட", "சாப்பிடுவதில்லை", "நோய்", 
                 "ஆரோக்கியம்", "பசு", "எருமை", "விலங்கு", "விலங்குகள்", "மருந்து", "சிகிச்சை", "வேட்டரினரி",
                 "மருத்துவர்", "உண்ண", "உண்ணாத", "பசி", "பசிக்காத", "உணவை ஏற்காத", "உணவு சாப்பிடாத"]
    }
    
    query_lower = query.lower()
    keywords = dairy_keywords[st.session_state.language]
    
    # Check if any dairy keyword is in the query
    return any(keyword in query_lower for keyword in keywords)

def get_dairy_response(query):
    try:
        if not check_ollama():
            if st.session_state.language == "Tamil":
                return "ஓல்லாமா கிடைக்கவில்லை. ஓல்லாமா localhost:11434 இல் இயங்குகிறது என்பதை உறுதிப்படுத்தவும்"
            else:
                return "Ollama is not available. Please make sure Ollama is running on localhost:11434"
        
        # Check if query is related to dairy farming
        if not is_dairy_related(query):
            if st.session_state.language == "Tamil":
                return "மன்னிக்கவும், நான் பால் வளர்ப்பு மற்றும் மாடுகள் பற்றிய தகவல்களை மட்டுமே வழங்குகிறேன். தயவு செய்து பால் வளர்ப்பு தொடர்பான கேள்விகளை மட்டும் கேளுங்கள்."
            else:
                return "I'm sorry, I only provide information about dairy farming and cows. Please ask questions related to dairy farming."
        
        # Use a more reliable model or fallback
        model_name = "llama2" if check_model_available("llama2") else "tinyllama"
        
        # Create a more structured prompt with clear separation
        if st.session_state.language == "Tamil":
            prompt = f"""நீங்கள் ஒரு பால் வளர்ப்பு நிபுணர். பயனரின் கேள்விக்கு பதிலளிக்கவும்.

பயனர் கேள்வி: {query}

பதில்:"""
        else:
            prompt = f"""You are a dairy farming expert. Respond to the user's question.

User question: {query}

Response:"""
        
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model_name,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.1,
                    "top_p": 0.9,
                    "num_predict": 300
                }
            },
            timeout=30
        )
        
        if response.status_code == 200:
            full_response = response.json().get('response', 'No response received')
            
            # Clean up the response - remove any prompt repetition
            clean_response = re.sub(r'(User question:|User Question:|பயனர் கேள்வி:|Response:|பதில்:).*', '', full_response, flags=re.IGNORECASE)
            clean_response = re.sub(r'^(Sure,|Okay,|Alright,|Hello,|Hi,)\s*', '', clean_response, flags=re.IGNORECASE)
            clean_response = clean_response.strip()
            
            # If the response is empty or just repeats the prompt, provide a fallback
            if not clean_response or len(clean_response) < 20 or "cattle breeds" in clean_response.lower():
                # Provide fallback responses for common questions
                if "not eat" in query.lower() or "சாப்பிட" in query.lower():
                    if st.session_state.language == "Tamil":
                        return "உங்கள் பசு சாப்பிடாததற்கான சில பொதுவான காரணங்கள்:\n\n1. உணவு மாற்றம்: புதிய தீனி அல்லது தரம் குறைந்த உணவு\n2. நோய் அல்லது தொற்று: வயிற்றுப்போக்கு, கால்-வாய் நோய், அல்லது பிற நோய்கள்\n3. மன அழுத்தம்: சூழல் மாற்றம் அல்லது புதிய மந்தையில் சேர்க்கப்படுதல்\n4. பல் பிரச்சனைகள்: பற்களில் சிக்கல் அல்லது வலி\n5. வெப்ப அழுத்தம்: அதிக வெப்பம் அல்லது ஈரப்பதம்\n\nஉடனடி நடவடிக்கைகள்:\n- தண்ணீர் உட்கொள்ளலை உறுதிப்படுத்தவும்\n- பழக்கமான உணவை வழங்கவும்\n- விலங்கு மருத்துவரை அழைக்கவும்\n- வெப்பநிலை மற்றும் மன அழுத்த காரணிகளை சரிபார்க்கவும்"
                    else:
                        return "Some common reasons why a cow may not be eating:\n\n1. Dietary changes: New feed or poor quality feed\n2. Illness or infection: Diarrhea, foot-and-mouth disease, or other illnesses\n3. Stress: Environmental changes or introduction to a new herd\n4. Dental problems: Issues with teeth or pain\n5. Heat stress: Excessive heat or humidity\n\nImmediate actions:\n- Ensure access to clean water\n- Offer familiar feed\n- Contact a veterinarian\n- Check temperature and stress factors"
                
                # Generic fallback response
                if st.session_state.language == "Tamil":
                    return "பால் வளர்ப்பு குறித்து உதவி தேவைப்படும்போது இங்கே இருக்கிறேன். தயவு செய்து உங்கள் கேள்வியை மீண்டும் கேளுங்கள் அல்லது மேலும் விவரங்களை வழங்குங்கள்."
                else:
                    return "I'm here to help with dairy farming questions. Please ask your question again or provide more details."
            
            return clean_response
        else:
            if st.session_state.language == "Tamil":
                return f"பிழை: Ollama இருந்து பதில் பெற முடியவில்லை (நிலை: {response.status_code})"
            else:
                return f"Error: Unable to get response from Ollama (Status: {response.status_code})"
            
    except Exception as e:
        if st.session_state.language == "Tamil":
            return f"பிழை: {str(e)}"
        else:
            return f"Error: {str(e)}"

def check_model_available(model_name):
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get('models', [])
            return any(model['name'].startswith(model_name) for model in models)
        return False
    except:
        return False

def translate_ui_text(text):
    """Translate UI text to Tamil if selected"""
    if st.session_state.language == "Tamil" and text in TAMIL_TRANSLATIONS:
        return TAMIL_TRANSLATIONS[text]
    return text

# Streamlit UI
st.title("🐮 " + ("டெயரிப்ரோ உதவியாளர்" if st.session_state.language == "Tamil" else "DairyPro Assistant"))
st.caption(translate_ui_text("Your intelligent dairy farming companion"))

# Check Ollama status
check_ollama()

# Status and language selection
col1, col2, col3 = st.columns(3)
with col1:
    status = "✅ " + translate_ui_text("Connected") if st.session_state.ollama_available else "❌ " + translate_ui_text("Disconnected")
    st.write(f"**{translate_ui_text('Ollama:')}** {status}")
with col2:
    st.write(f"**{translate_ui_text('Language:')}** {st.session_state.language}")
with col3:
    if st.button(translate_ui_text("Check Connection")):
        check_ollama()
        st.rerun()

# Language selection with proper state management
new_language = st.radio(
    translate_ui_text("Select Language:"),
    ["English", "Tamil"],
    index=0 if st.session_state.language == "English" else 1,
    horizontal=True
)

if new_language != st.session_state.language:
    st.session_state.language = new_language
    st.rerun()

# Display chat history
st.subheader(translate_ui_text("Conversation"))

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"""
        <div class="user-message">
            <strong>{translate_ui_text('You:')}</strong> {msg["content"]}
            <div class="timestamp">{msg.get('timestamp', '')}</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="assistant-message">
            <strong>DairyPro:</strong> {msg["content"]}
            <div class="timestamp">{msg.get('timestamp', '')}</div>
        </div>
        """, unsafe_allow_html=True)

# Input methods
st.subheader(translate_ui_text("Ask a Question"))
input_method = st.radio(translate_ui_text("Choose input method:"), 
                        [translate_ui_text("Text"), translate_ui_text("Voice")], 
                        horizontal=True)

if input_method == translate_ui_text("Voice"):
    if st.button(translate_ui_text("Speak Your Question"), use_container_width=True):
        if voice_text := voice_to_text():
            st.session_state.messages.append({
                "role": "user", 
                "content": voice_text,
                "timestamp": datetime.now().strftime("%H:%M:%S")
            })
            with st.spinner(translate_ui_text("Thinking...")):
                response = get_dairy_response(voice_text)
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": response,
                    "timestamp": datetime.now().strftime("%H:%M:%S")
                })
            st.rerun()
else:
    if prompt := st.chat_input(translate_ui_text("Type your dairy question here...")):
        st.session_state.messages.append({
            "role": "user", 
            "content": prompt,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        })
        with st.spinner(translate_ui_text("Analyzing your question...")):
            response = get_dairy_response(prompt)
            st.session_state.messages.append({
                "role": "assistant", 
                "content": response,
                "timestamp": datetime.now().strftime("%H:%M:%S")
            })
        st.rerun()

# Audio response and controls
if st.session_state.messages and st.session_state.messages[-1]["role"] == "assistant":
    st.markdown("---")
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        if st.button(translate_ui_text("Read Response"), use_container_width=True):
            text_to_speech(st.session_state.messages[-1]["content"])
    
    with col2:
        if st.button(translate_ui_text("Clear Chat"), use_container_width=True):
            st.session_state.messages = []
            welcome_msg = {
                "English": "Welcome to DairyMate! Ask me anything about cows or dairy farming.",
                "Tamil": "டேரிமேட் செயலியை வரவேற்கிறோம்! பால் மாடுகள் அல்லது பால் வளர்ப்பு பற்றி கேளுங்கள்."
            }
            st.session_state.messages.append({
                "role": "assistant",
                "content": welcome_msg.get(st.session_state.language, welcome_msg["English"]),
                "timestamp": datetime.now().strftime("%H:%M:%S")
            })
            st.rerun()

    with col3:
        if st.button(translate_ui_text("Example Questions"), use_container_width=True):
            examples = {
                "English": [
                    "What are the best breeds for milk production?",
                    "How to prevent mastitis in dairy cows?",
                    "What is the ideal feeding schedule for lactating cows?",
                    "How to manage calf nutrition?"
                ],
                "Tamil": [
                    "பால் உற்பத்திக்கு சிறந்த இனங்கள் எவை?",
                    "பால் மாடுகளில் மாஸ்டிட்டிஸை எவ்வாறு தடுப்பது?",
                    "பால் தரும் மாடுகளுக்கு சிறந்த தீனி அட்டவணை என்ன?",
                    "கன்றுகளின் ஊட்டச்சத்தை எவ்வாறு நிர்வகிப்பது?"
                ]
            }
            st.session_state.messages.append({
                "role": "assistant",
                "content": "💡 **" + translate_ui_text("Example Questions") + ":**\n" + "\n".join([f"• {q}" for q in examples[st.session_state.language]]),
                "timestamp": datetime.now().strftime("%H:%M:%S")
            })
            st.rerun()

# Footer with instructions
st.markdown("---")
st.info("**💡 " + translate_ui_text("Instructions:") + "**\n" + 
        "1. " + translate_ui_text("Make sure Ollama is running: `ollama serve`") + "\n" +
        "2. " + translate_ui_text("Download a model: `ollama pull llama2` or `ollama pull tinyllama`") + "\n" +
        "3. " + translate_ui_text("Ask about cattle breeds, milk production, health issues, or farm management"))

# Initial check
if not st.session_state.ollama_available:
    st.warning(translate_ui_text("Ollama is not connected. Please make sure Ollama is running on localhost:11434"))