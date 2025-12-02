# 🧠 GuppShupp AI Architect

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=google&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

**GuppShupp AI Architect** is a next-generation conversational intelligence platform built with **Streamlit** and **Google Gemini**. It demonstrates advanced capabilities in synthetic data generation, structured memory extraction, and dynamic personality adaptation.

---

## ✨ Key Features

### 1. 🎲 Synthetic Data Generation
- **Live Generation**: Uses Gemini to create realistic, on-the-fly chat logs between a User and an AI.
- **Rich Context**: Generates conversations containing user preferences, emotional shifts, and concrete facts.
- **Golden Data**: Includes a pre-set "Golden Data" mode for consistent testing.

### 2. 🧠 Structured Memory Extraction
- **Cognitive Parsing**: Analyzes raw chat logs to extract a structured user profile.
- **Pydantic Integration**: Uses Gemini's structured output capabilities to map data directly to Python objects.
- **Extracted Fields**:
    - ❤️ **Preferences**: Likes, dislikes, tech stack choices.
    - 🌊 **Emotional Patterns**: Mood stability and triggers.
    - 📌 **Key Facts**: Names, dates, pets, locations.

### 3. 🎭 Personality Engine
- **Dynamic Personas**: Responds to user queries using different AI personalities, influenced by the extracted memory.
- **Available Personas**:
    - 🤖 **Standard AI**: Polite and robotic.
    - 🧘 **Calm Mentor**: Wise, soothing, and metaphorical.
    - ⚡ **Witty Friend**: Sarcastic, Gen-Z slang, casual.
    - 🛋️ **Therapist**: Validating, empathetic, active listening.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- A [Google AI Studio](https://aistudio.google.com/) API Key.

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/kaushik1064/guppshupp_assignment.git
   cd guppshupp_assignment
   ```

2. **Create and Activate Environment**
   ```bash
   conda create -p venv python=3.11 -y
   conda activate venv/
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: Ensure `streamlit`, `google-genai`, and `pydantic` are installed)*

4. **Run the Application**
   ```bash
   streamlit run app.py
   ```

---

## 🎮 Usage Guide

1. **Configuration**: Enter your **Google API Key** in the sidebar.
2. **Data Source**: Choose between "Golden Data" or generate fresh "Synthetic Data".
3. **Extract Memory**: Click **"Extract Memory Profile"** to parse the chat log into structured data.
4. **Interact**:
    - Type a message in the **Personality Engine** section.
    - Click a persona button (e.g., "Witty Friend") to see how the AI responds based on the extracted memory context.

---

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **LLM**: Google Gemini (Models: `gemini-2.5-flash`)
- **Data Validation**: Pydantic
- **Language**: Python

---

## 📄 License

This project is open-source and available under the MIT License.
