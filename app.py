import streamlit as st
from scoring import calculate_profile
from profiles import PROFILE_DETAILS

st.title("AIDING – Academic Guidance Prototype")

questions = {
    "Q1": "I enjoy solving logical or mathematical problems.",
    "Q2": "I enjoy writing or expressing ideas creatively.",
    "Q3": "I prefer learning by doing practical activities.",
    "Q4": "I like organizing tasks step by step.",
    "Q5": "I understand better with visual explanations.",
    "Q6": "I focus better with a clear routine.",
    "Q7": "I learn faster by solving many practice questions.",
    "Q8": "I prefer working independently.",
    "Q9": "I feel confident in logical subjects.",
    "Q10": "I prefer open-ended tasks.",
    "Q11": "I remember better after applying knowledge.",
    "Q12": "I work best with clear instructions."
}

answers = {}

for key, question in questions.items():
    answers[key] = st.slider(question, 1, 5, 3)

if st.button("Generate My Profile"):
    scores, top_profiles = calculate_profile(answers)

    st.subheader("Your Learning Profile")
    for profile in top_profiles:
        details = PROFILE_DETAILS[profile]
        st.write(f"### {profile}")
        st.write(details["description"])
        st.write("Study Tips:")
        for tip in details["study_tips"]:
            st.write("- ", tip)
        st.write("Suggested Academic Paths:")
        for path in details["academic_paths"]:
            st.write("- ", path)