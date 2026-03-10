import streamlit as st
from groq import Groq

# -----------------------------------------------------------------------------
# Page Configuration & Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="PulseGuard AI",
    page_icon="🫀",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for better aesthetics
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #E63946;
        text-align: center;
        font-weight: bold;
    }
    .sub-header {
        text-align: center;
        color: #457B9D;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .disclaimer {
        font-size: 0.8rem;
        color: #6c757d;
        text-align: center;
        margin-top: 3rem;
        padding: 1rem;
        border-top: 1px solid #dee2e6;
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Sidebar: Configuration
# -----------------------------------------------------------------------------
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3209/3209986.png", width=100)
    st.title("⚙️ Settings")
    st.write("To power the AI predictions, please enter your Groq API Key below.")
    
    # Secure API Key input
    api_key = st.text_input("Groq API Key", type="password", placeholder="gsk_...")
    
    st.markdown("---")
    st.markdown("**About PulseGuard AI**")
    st.markdown(
        "PulseGuard AI uses advanced LLMs via Groq to analyze lifestyle factors "
        "and provide insights into potential blood pressure risks."
    )
    st.markdown("[Get a Groq API Key](https://console.groq.com/keys)")

# -----------------------------------------------------------------------------
# Main Application UI
# -----------------------------------------------------------------------------
st.markdown('<div class="main-header">🫀 PulseGuard AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Intelligent Blood Pressure Prediction & Analysis System</div>', unsafe_allow_html=True)

st.write("""
Please enter your health metrics below. Our AI will analyze your data to predict your 
potential blood pressure category and provide actionable lifestyle recommendations.
""")

# Health Input Form
with st.form("health_metrics_form"):
    st.subheader("📊 Patient Vitals & Lifestyle Metrics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("Age (Years)", min_value=1, max_value=120, value=30, step=1)
        weight = st.number_input("Weight (kg)", min_value=10.0, max_value=300.0, value=70.0, step=0.5)
        height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, value=170.0, step=1.0)
        
    with col2:
        heart_rate = st.number_input("Resting Heart Rate (bpm)", min_value=30, max_value=200, value=72, step=1)
        sleep_hours = st.slider("Average Sleep per Night (Hours)", min_value=0.0, max_value=14.0, value=7.0, step=0.5)
        stress_level = st.slider("Stress Level (1-10)", min_value=1, max_value=10, value=5, step=1)

    submitted = st.form_submit_button("Analyze & Predict Blood Pressure Risk", use_container_width=True)

# -----------------------------------------------------------------------------
# Prediction Logic
# -----------------------------------------------------------------------------
if submitted:
    if not api_key:
        st.error("⚠️ Please enter your Groq API key in the sidebar to proceed.")
    else:
        # Calculate BMI
        height_m = height / 100
        bmi = weight / (height_m ** 2)
        
        # Prepare the prompt for the Groq LLM
        system_prompt = """
        You are PulseGuard AI, an expert cardiovascular health predictive assistant. 
        Based on the patient's lifestyle metrics, your job is to:
        1. Estimate their likely Blood Pressure risk category (Normal, Elevated, Hypertension Stage 1, or Hypertension Stage 2).
        2. Provide a brief explanation of WHY you predicted this category based on their specific inputs.
        3. Provide 3 highly personalized, actionable recommendations to improve or maintain their blood pressure.
        
        Format your response cleanly using Markdown with distinct headings. 
        Always include a strong medical disclaimer at the very end stating that you are an AI, not a doctor.
        """
        
        user_prompt = f"""
        Analyze the following patient data:
        - Age: {age} years
        - BMI: {bmi:.1f}
        - Resting Heart Rate: {heart_rate} bpm
        - Average Sleep: {sleep_hours} hours/night
        - Stress Level: {stress_level}/10
        """
        
        try:
            with st.spinner("🧠 PulseGuard AI is analyzing your metrics using Groq..."):
                # Initialize Groq client
                client = Groq(api_key=api_key)
                
                # Make the API call
                chat_completion = client.chat.completions.create(
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    model="llama3-70b-8192", # Using a highly capable Llama 3 model
                    temperature=0.3, # Low temperature for more analytical/factual responses
                    max_tokens=1024,
                )
                
                # Extract and display the response
                prediction_result = chat_completion.choices[0].message.content
                
                st.success("Analysis Complete!")
                st.markdown("### 📈 Your PulseGuard AI Report")
                
                # Display metrics summary
                st.info(f"**Your Calculated BMI:** {bmi:.1f}")
                
                # Display AI Report
                with st.container(border=True):
                    st.markdown(prediction_result)
                    
        except Exception as e:
            st.error(f"An error occurred while connecting to Groq: {e}")

# Footer Disclaimer
st.markdown('<div class="disclaimer">⚠️ <strong>Medical Disclaimer:</strong> PulseGuard AI is for educational and informational purposes only. It does not replace professional medical advice, diagnosis, or treatment. Always consult a physician or qualified health provider for medical concerns.</div>', unsafe_allow_html=True)