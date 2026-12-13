# FITWISE AI

**An AI-Powered Personalized Fitness Assistant**

FITWISE AI is an LLM-powered chatbot designed to provide personalized fitness guidance, workout recommendations, and exercise explanations. It aims to make fitness information more accessible through an interactive AI assistant.

## Features

- **Personalized Workout Plans** – Generates workout recommendations based on fitness goals, experience, available equipment, and training frequency.
- **Fitness Guidance** – Provides general exercise and training information.
- **Exercise Explanations** – Explains exercises, including their execution and recommended sets and repetitions.
- **Chat History Export** – Allows users to download their conversations.
- **AI-Powered Responses** – Uses Google's Gemini API.
- **Prompt Injection Defenses** – Includes input validation, suspicious prompt detection, and system-level security instructions.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Pandas

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/donallancuadz/FITWISE-AI.git
   cd FITWISE-AI
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create `.streamlit/secrets.toml` and add your Gemini API credentials:

   ```toml
   GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
   GEMINI_MODEL = "gemini-3.5-flash-lite"
   ```

5. Run the application:

   ```bash
   streamlit run app.py
   ```

## Security

FITWISE AI uses input validation, regex-based prompt injection detection, and system prompt instructions to reduce attempts to override its intended behavior or expose confidential information.

These defenses are not guaranteed to prevent every attack. API credentials are stored separately and must never be committed to the public repository.

## Disclaimer

FITWISE AI provides general fitness information and educational guidance. It does not replace professional medical advice, diagnosis, or treatment. Users should stop exercising if they experience pain or concerning symptoms and seek appropriate professional guidance.

## Developers

- Don Allan S. Cuadero
- Gave C. Hontiveros

**Project:** FITWISE AI