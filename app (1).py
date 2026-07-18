import streamlit as st
from src.database import setup_and_populate_db
from src.generator import compile_quiz_data

st.set_page_config(page_title="AI Sports Quiz Generator", page_icon="🏆", layout="wide")

@st.cache_resource
def initialize_database():
    setup_and_populate_db()

initialize_database()

if "quiz" not in st.session_state:
    st.session_state.quiz = []
if "score" not in st.session_state:
    st.session_state.score = None
if "submitted" not in st.session_state:
    st.session_state.submitted = False
if "selected_answers" not in st.session_state:
    st.session_state.selected_answers = {}

with st.sidebar:
    st.title("🏆 Quiz Settings")
    sport = st.selectbox("Choose Sport",
        ["Cricket","Football","Badminton","Tennis","Basketball","Hockey"])
    difficulty = st.select_slider("Difficulty", options=["Easy","Medium","Hard"])
    generate = st.button("Generate Quiz", use_container_width=True)

st.title("🏆 AI Sports Quiz Generator")
st.markdown("""
Generate sports quizzes using

✅ ChromaDB
✅ DuckDuckGo Search
✅ OpenAI GPT

Powered by Retrieval Augmented Generation (RAG)
""")

if generate:
    with st.spinner("Generating Quiz..."):
        try:
            quiz = compile_quiz_data(sport=sport, difficulty=difficulty)
            st.session_state.quiz = quiz
            st.session_state.score = None
            st.session_state.submitted = False
            st.session_state.selected_answers = {}
            st.success("Quiz Generated Successfully!")
        except Exception as e:
            st.error(f"Error:\\n{e}")

if st.session_state.quiz:
    st.header(f"{sport} Quiz")
    for i, question in enumerate(st.session_state.quiz):
        st.subheader(f"Question {i+1}")
        st.write(question["question"])
        answer = st.radio("Choose Answer", question["options"], key=f"q{i}")
        st.session_state.selected_answers[i] = answer
        st.divider()

    if st.button("Submit Quiz"):
        score = 0
        st.session_state.submitted = True
        for i, question in enumerate(st.session_state.quiz):
            if st.session_state.selected_answers[i] == question["answer"]:
                score += 1
        st.session_state.score = score

if st.session_state.submitted:
    total = len(st.session_state.quiz)
    st.success(f"Score : {st.session_state.score}/{total}")
    percentage = (st.session_state.score / total) * 100
    st.progress(int(percentage))
    st.write(f"Percentage : {percentage:.2f}%")
    st.header("Answers")
    for i, question in enumerate(st.session_state.quiz):
        st.subheader(f"Question {i+1}")
        st.write(question["question"])
        st.write(f"✅ Correct Answer : {question['answer']}")
        st.info(question["explanation"])
        st.divider()

st.markdown("---")
st.caption("AI Sports Quiz Generator using Streamlit + ChromaDB + DuckDuckGo + OpenAI")
