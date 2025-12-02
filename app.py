import streamlit as st
from google import genai
from google.genai import types, errors
from pydantic import BaseModel, Field
from typing import List

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="GuppShupp AI Architect (Gemini 3.0)", layout="wide")

# --- 1. DATA MANAGEMENT MODULE ---
GOLDEN_DATA = """
User: Hi, I'm feeling really anxious about my interview tomorrow.
User: I just hate whiteboarding. I always freeze up.
User: Also, my internet connection is unstable, which adds to the stress.
User: I usually drink chamomile tea to calm down, but I ran out.
User: Maybe I should just cancel.
AI: That sounds like a panic reaction. Let's take a breath.
User: Yeah, I'll try. By the way, remind me to call my mom, Sarah, after this.
User: I prefer coding in Python over Java, hopefully they let me choose.
User: I need to wake up at 7 AM PST.
User: Thanks, I'm feeling a bit better now. You're a good listener.
User: Actually, scratch that, I'm terrified again. What if they ask about Dynamic Programming?
User: I never understood the Knapsack problem.
User: I should probably just go play with my dog, Bruno.
User: He's a Golden Retriever, very calming.
User: Okay, I'm going to study for 1 more hour then sleep.
"""

def generate_synthetic_data(client):
    """
    Uses Gemini 3.0 to generate fresh, random chat logs.
    """
    prompt = """
    Generate a realistic chat log (approx 15-20 lines) between a User and an AI.
    The user must reveal:
    1. A specific preference (e.g., 'I hate spicy food', 'I love dark mode').
    2. A distinct emotional shift (e.g., angry -> apologetic).
    3. Concrete facts (names of pets, specific dates, job titles).
    Format: Pure text with 'User:' and 'AI:' prefixes.
    """
    
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except errors.ClientError as e:
        if e.code == 429:
            st.error("⚠️ API Quota Exceeded. Please try again later or check your billing details.")
        else:
            st.error(f"An error occurred: {e}")
        return "Error generating data."

# --- 2. MEMORY EXTRACTION MODULE (Gemini Structured Output) ---

class UserProfile(BaseModel):
    user_preferences: List[str] = Field(description="Likes, dislikes, tech stack choices, UI preferences")
    emotional_patterns: str = Field(description="Analysis of user's mood stability and triggers")
    key_facts: List[str] = Field(description="Entities: Names, Dates, Pets, Locations, Deadlines")

def extract_memory(client, chat_log):
    """
    Uses Gemini's native 'response_schema' to enforce Pydantic structure.
    """
    system_instruction = """
    You are a Memory Systems Architect. Extract specific details from the conversation.
    - Ignore small talk.
    - Focus on persistent facts and psychological traits.
    """
    
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=chat_log,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                response_schema=UserProfile 
            )
        )
        
        # In the Google GenAI SDK, .parsed automatically converts JSON to your Pydantic model
        return response.parsed
    except errors.ClientError as e:
        if e.code == 429:
            st.error("⚠️ API Quota Exceeded during memory extraction. Please try again later.")
        else:
            st.error(f"An error occurred during extraction: {e}")
        return None

# --- 3. PERSONALITY ENGINE MODULE ---

def generate_persona_response(client, user_input, memory: UserProfile, persona_type):
    
    # 1. Define Persona Tones
    personas = {
        "Default AI": "You are a helpful, generic AI assistant. You are polite but robotic.",
        "Calm Mentor": "You are a wise, soothing mentor. You use metaphors about nature and speak slowly.",
        "Witty Friend": "You are a sarcastic, Gen-Z friend. You use slang, emojis, and lower case text.",
        "Therapist": "You are a clinical psychologist. Focus on validation, 'I feel' statements, and active listening."
    }
    
    base_instruction = personas.get(persona_type, personas["Default AI"])
    
    # 2. Inject Memory into System Instruction
    # Gemini 3.0 handles large system instructions very well (long context).
    full_system_instruction = f"""
    {base_instruction}
    
    [RECALLED MEMORY]
    - The User likes: {', '.join(memory.user_preferences)}
    - The User is feeling: {memory.emotional_patterns}
    - Important Facts: {', '.join(memory.key_facts)}
    
    INSTRUCTION: Answer the user's input. Reference memory only if relevant.
    """
    
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_input,
            config=types.GenerateContentConfig(
                system_instruction=full_system_instruction,
                temperature=0.7
            )
        )
        return response.text
    except errors.ClientError as e:
        if e.code == 429:
            return "⚠️ API Quota Exceeded. Unable to generate response."
        else:
            return f"An error occurred: {e}"

# --- 4. MAIN UI LOGIC (Streamlit) ---

def main():
    st.sidebar.title("⚙️ Configuration")
    
    # Gemini API Key Entry
    api_key = st.sidebar.text_input("Google API Key", type="password")
    
    if not api_key:
        st.warning("Please enter your Google API Key in the sidebar.")
        st.markdown("[Get a key here](https://aistudio.google.com/)")
        st.stop()
        
    # Initialize Google GenAI Client
    client = genai.Client(api_key=api_key)

    # Sidebar: Data Selection
    st.sidebar.subheader("1. Data Source")
    data_source = st.sidebar.radio("Choose Input Data:", ["Use Golden Data (Hardcoded)", "Generate Synthetic Data (Live)"])
    
    if "chat_log" not in st.session_state:
        st.session_state["chat_log"] = GOLDEN_DATA

    # Handle Data Generation
    if data_source == "Generate Synthetic Data (Live)":
        if st.sidebar.button("🎲 Generate New Data"):
            with st.spinner("Calling Gemini 3.0..."):
                st.session_state["chat_log"] = generate_synthetic_data(client)
                if "memory" in st.session_state:
                    del st.session_state["memory"]
    else:
        if st.session_state["chat_log"] != GOLDEN_DATA:
             st.session_state["chat_log"] = GOLDEN_DATA
             if "memory" in st.session_state:
                    del st.session_state["memory"]

    # --- UI LAYOUT ---
    
    st.title("🧠 GuppShupp AI: Gemini 3.0 Edition")
    st.markdown("### Part 1: The Input Data")
    
    with st.expander("📄 View Chat History", expanded=True):
        st.text_area("Raw Logs", st.session_state["chat_log"], height=200, disabled=True)

    st.markdown("---")
    
    # --- MEMORY EXTRACTION ---
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Part 2: Memory Extraction")
        if st.button("🧠 Extract Memory Profile"):
            with st.spinner("Parsing with Gemini Structured Output..."):
                st.session_state["memory"] = extract_memory(client, st.session_state["chat_log"])
    
    with col2:
        if "memory" in st.session_state:
            mem = st.session_state["memory"]
            if mem:
                st.success("✅ Extraction Complete")
                
                tab1, tab2, tab3 = st.tabs(["❤️ Preferences", "🌊 Emotions", "📌 Facts"])
                with tab1: st.write(mem.user_preferences)
                with tab2: st.write(mem.emotional_patterns)
                with tab3: st.write(mem.key_facts)
        else:
            st.info("Click 'Extract Memory Profile' to structure the raw data.")

    st.markdown("---")

    # --- PERSONALITY ENGINE ---
    st.subheader("Part 3: Personality Engine")

    if "memory" in st.session_state:
        user_query = st.text_input("Enter a user message:", value="I'm feeling overwhelmed again. What should I do?")
        
        c1, c2, c3, c4 = st.columns(4)
        
        if c1.button("🤖 Standard AI"):
            st.session_state["resp_default"] = generate_persona_response(client, user_query, st.session_state["memory"], "Default AI")
        
        if c2.button("🧘 Calm Mentor"):
            st.session_state["resp_mentor"] = generate_persona_response(client, user_query, st.session_state["memory"], "Calm Mentor")
            
        if c3.button("⚡ Witty Friend"):
            st.session_state["resp_friend"] = generate_persona_response(client, user_query, st.session_state["memory"], "Witty Friend")
            
        if c4.button("🛋️ Therapist"):
            st.session_state["resp_therapist"] = generate_persona_response(client, user_query, st.session_state["memory"], "Therapist")

        res_col1, res_col2 = st.columns(2)
        
        if "resp_default" in st.session_state:
            with res_col1:
                st.markdown("**Standard AI:**")
                st.info(st.session_state["resp_default"])
        
        if "resp_mentor" in st.session_state:
            with res_col2:
                st.markdown("**Selected Persona Response:**")
                st.success(st.session_state["resp_mentor"])
        
        if "resp_friend" in st.session_state:
            with res_col2:
                st.markdown("**Selected Persona Response:**")
                st.warning(st.session_state["resp_friend"])
                
        if "resp_therapist" in st.session_state:
            with res_col2:
                st.markdown("**Selected Persona Response:**")
                st.error(st.session_state["resp_therapist"])

    else:
        st.warning("⚠️ Please extract memory first.")

if __name__ == "__main__":
    main()