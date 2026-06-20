import streamlit as st

# --- 1. PAGE SETUP ---
st.set_page_config(page_title="LexiMatch MVP", page_icon="🧠", layout="centered")

st.title("🧠 Project LexiMatch: MVP Prototype")
st.markdown("""
Welcome to the **LexiMatch Engine**. Generic vocabulary apps don't work for everyone. 
Tell us about your learning profile, and our algorithm will generate the perfect **App Combo Strategy** to maximize your retention.
""")
st.divider()

# --- 2. MINI-DATABASE ---
# This dictionary holds our 5 core apps and their baseline facet scores (out of 10)
apps_db = {
    "Anki": {
        "srs_power": 10, "context": 2, "gamification": 2, "beginner_friendly": 3,
        "description": "The undisputed king of Spaced Repetition (SRS). Unmatched for long-term memory, but has a very steep learning curve."
    },
    "Memrise": {
        "srs_power": 7, "context": 9, "gamification": 7, "beginner_friendly": 8,
        "description": "Pairs spaced repetition with native speaker video clips. Excellent for understanding words in real-world contexts."
    },
    "Duolingo": {
        "srs_power": 5, "context": 4, "gamification": 10, "beginner_friendly": 10,
        "description": "Highly gamified and habit-forming. Perfect for absolute beginners who struggle with consistency."
    },
    "Quizlet": {
        "srs_power": 6, "context": 3, "gamification": 8, "beginner_friendly": 9,
        "description": "Fast and visually appealing. The best tool for short-term exam cramming and user-generated flashcard sets."
    },
    "WordUp": {
        "srs_power": 7, "context": 10, "gamification": 5, "beginner_friendly": 7,
        "description": "Prioritizes vocabulary based on real-world usage frequency using AI. Great for practical, everyday fluency."
    }
}

# --- 3. FRONT-END: USER INPUT ---
st.subheader("Step 1: Build Your Learning Profile")

fluency = st.selectbox(
    "What is your current English fluency level?", 
    ["Beginner (A1-A2)", "Intermediate (B1-B2)", "Advanced (C1-C2)"]
)

goal = st.selectbox(
    "What is your primary learning goal?", 
    ["Casual Conversation & Travel", "Passing an Exam (IELTS, GRE, etc.)", "Academic / Professional Reading"]
)

struggle = st.selectbox(
    "What is your biggest struggle when memorizing words?", 
    ["I forget words a few days after learning them", 
     "I know the meaning, but I don't know how to use it in a sentence", 
     "I get bored easily and quit studying"]
)

# --- 4. BACK-END: MATCHING ALGORITHM ---
# We calculate a compatibility score for each app based on user inputs
if st.button("Generate My Combo Strategy", type="primary"):
    st.divider()
    
    # Initialize scores
    app_scores = {app: 0 for app in apps_db.keys()}
    
    # Logic 1: Adjust for Fluency
    if fluency == "Beginner (A1-A2)":
        app_scores["Duolingo"] += 5
        app_scores["Memrise"] += 3
        app_scores["Anki"] -= 5 # Too hard for beginners
    elif fluency == "Advanced (C1-C2)":
        app_scores["Anki"] += 5
        app_scores["WordUp"] += 4
        app_scores["Duolingo"] -= 5 # Too easy/scripted
        
    # Logic 2: Adjust for Goal
    if goal == "Passing an Exam (IELTS, GRE, etc.)":
        app_scores["Quizlet"] += 5
        app_scores["Anki"] += 4
    elif goal == "Casual Conversation & Travel":
        app_scores["Memrise"] += 5
        app_scores["WordUp"] += 4
        
    # Logic 3: Adjust for Struggle
    if struggle == "I forget words a few days after learning them":
        app_scores["Anki"] += 6
        app_scores["Memrise"] += 3
    elif struggle == "I know the meaning, but I don't know how to use it in a sentence":
        app_scores["WordUp"] += 6
        app_scores["Memrise"] += 5
    elif struggle == "I get bored easily and quit studying":
        app_scores["Duolingo"] += 6
        app_scores["Quizlet"] += 3
        app_scores["Anki"] -= 4 # High friction causes quitting
        
    # Sort apps by highest score
    sorted_apps = sorted(app_scores.items(), key=lambda x: x[1], reverse=True)
    
    top_app = sorted_apps[0][0]
    second_app = sorted_apps[1][0]
    
    # --- 5. OUTPUT: RESULTS DISPLAY ---
    st.subheader("🎯 Your Recommended Combo")
    st.markdown(f"### **{top_app} + {second_app}**")
    
    st.write("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"#### Primary Tool: {top_app}")
        st.write(apps_db[top_app]["description"])
        st.write(f"**Match Score:** {sorted_apps[0][1]} pts")
        
    with col2:
        st.markdown(f"#### Synergy Tool: {second_app}")
        st.write(apps_db[second_app]["description"])
        st.write(f"**Match Score:** {sorted_apps[1][1]} pts")

    st.write("---")
    st.subheader("💡 Why this synergy works for you:")
    
    # Generate dynamic explanation
    st.write(f"Based on your profile, you need a system that addresses being **{fluency.split(' ')[0]}** and struggling because **{struggle.lower()}**.")
    st.write(f"**{top_app}** acts as your foundation, while **{second_app}** covers its systemic blind spots, creating a closed-loop learning environment.")
    
    st.success("Test Complete! Please provide feedback to the researcher.")