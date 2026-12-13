
import streamlit as st
from google import genai
from google.genai import types

from utils.prompts import SYSTEM_PROMPT
from utils.security import validate_input


# PAGE CONFIG
st.set_page_config(
    page_title="FITWISE AI",
    page_icon="💪",
    layout="wide"
)


# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #101713;
    color: #F1F5F2;
}
section[data-testid="stSidebar"] {
    background-color: #18221C;
}
.brand {
    color: #A7E4B5;
    font-size: 30px;
    font-weight: 800;
}
.hero {
    background: linear-gradient(120deg, #1D3427, #243D2D);
    border: 1px solid #395642;
    border-radius: 18px;
    padding: 30px;
    margin-bottom: 24px;
}
.hero h1 {
    color: #F1F8F2;
    font-size: 34px;
}
.hero p {
    color: #C0D2C3;
}
.feature-card {
    background: #1A251E;
    border: 1px solid #304036;
    border-radius: 14px;
    padding: 20px;
    min-height: 125px;
}
.feature-card h3 {
    color: #B8EAC3;
}
.feature-card p {
    color: #AAB8AD;
}
.disclaimer {
    color: #89988D;
    font-size: 12px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)


# GEMINI CLIENT
@st.cache_resource
def get_client():
    try:
        api_key = st.secrets["GEMINI_API_KEY"]

        if not api_key:
            return None

        return genai.Client(api_key=api_key)

    except Exception as e:
        st.error(f"Gemini configuration error: {type(e).__name__}")
        return None


client = get_client()


# SESSION STATE
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# SIDEBAR
with st.sidebar:
    st.markdown(
        '<div class="brand">FITWISE AI</div>',
        unsafe_allow_html=True
    )

    st.caption("YOUR PERSONAL FITNESS ASSISTANT")
    st.divider()

    st.markdown("### 🏋️ Fitness Assistant")
    st.write("Your companion for smarter training.")

    st.divider()
    st.markdown("### Quick Actions")

    if st.button("💪 Build a workout plan", use_container_width=True):
        st.session_state.pending_prompt = (
            "Help me create a personalized workout plan. "
            "Ask me for my goals, experience, equipment and schedule."
        )

    if st.button("🥗 Fitness guidance", use_container_width=True):
        st.session_state.pending_prompt = (
            "Give me practical general fitness guidance."
        )

    if st.button("📚 Explain an exercise", use_container_width=True):
        st.session_state.pending_prompt = (
            "Explain an exercise, its target muscles, proper form and safety tips."
        )

    st.divider()

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    
    # EXPORT CHAT HISTORY
    chat_text = "\n\n".join(
        [
            f"{'You' if msg['role'] == 'user' else 'FITWISE AI'}:\n{msg['content']}"
            for msg in st.session_state.messages
        ]
    )

    st.download_button(
        label="📥 Download Chat History",
        data=chat_text if chat_text else "No conversation yet.",
        file_name="fitwise_chat_history.txt",
        mime="text/plain",
        use_container_width=True
    )



# MAIN HEADER
st.markdown("""
<div class="hero">
    <h1>Train smarter. Get stronger.</h1>
    <p>
        Your AI-powered fitness companion for personalized workout
        guidance, exercise knowledge, and smarter training decisions.
    </p>
</div>
""", unsafe_allow_html=True)


# FEATURE CARDS
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>💪 Personalized Training</h3>
        <p>Workout recommendations based on your goals and experience.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>🎯 Exercise Guidance</h3>
        <p>Learn exercises, proper techniques, sets and repetitions.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>📈 Fitness Knowledge</h3>
        <p>Learn about training, recovery and consistency.</p>
    </div>
    """, unsafe_allow_html=True)


# CHAT AREA
st.divider()
st.markdown("### 💬 Chat with FITWISE AI")
st.caption("Ask questions about fitness, workouts and exercise.")


# DISPLAY PREVIOUS MESSAGES
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# USER INPUT
user_prompt = st.chat_input("Ask FITWISE AI anything about fitness...")

if st.session_state.pending_prompt:
    user_prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None


# PROCESS MESSAGE
if user_prompt:

    valid, result = validate_input(user_prompt)

    if not valid:
        st.warning(result)

    elif client is None:
        st.error(
            "Gemini API key not found. Check your "
            ".streamlit/secrets.toml file."
        )

    else:
        st.session_state.messages.append({
            "role": "user",
            "content": result
        })

        with st.chat_message("user"):
            st.markdown(result)

        with st.chat_message("assistant"):
            with st.spinner("FITWISE AI is thinking..."):

                try:
                    conversation = [
                        types.Content(
                            role="user" if msg["role"] == "user" else "model",
                            parts=[
                                types.Part.from_text(text=msg["content"])
                            ]
                        )
                        for msg in st.session_state.messages
                    ]

                    response = client.models.generate_content(
                        model=st.secrets.get(
                            "GEMINI_MODEL",
                            "gemini-3.5-flash-lite"
                        ),
                        contents=conversation,
                        config=types.GenerateContentConfig(
                            system_instruction=SYSTEM_PROMPT,
                            temperature=0.7,
                            max_output_tokens=2500
                        )
                    )

                    answer = response.text or (
                        "I couldn't generate a response. Please try again."
                    )

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as error:
                    st.error("Gemini could not process your request.")
                    st.caption(str(error))


# FOOTER
st.divider()

st.markdown("""
<div class="disclaimer">
    FITWISE AI provides general fitness information.
    It does not replace professional medical advice.
</div>
""", unsafe_allow_html=True)
