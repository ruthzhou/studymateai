
import streamlit as st

from document_processor import process_document
from ai_services import (
    answer_question,
    summarize_notes,
    generate_quiz,
    generate_flashcards
)

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 StudyMate AI")
st.subheader("Your Personal AI Study Assistant")

st.write(
    "Upload your study materials, ask questions, "
    "summarize notes and prepare for exams with AI."
)

# Session state
if "document_text" not in st.session_state:
    st.session_state.document_text = ""

if "document_name" not in st.session_state:
    st.session_state.document_name = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None


def require_document():
    if not st.session_state.document_text:
        st.warning("Please upload and process your study material first.")
        return False
    return True


# Sidebar
st.sidebar.title("StudyMate AI")
st.sidebar.write("Your learning companion")

menu = st.sidebar.radio(
    "Choose a feature",
    [
        "Upload Study Materials",
        "Ask AI",
        "Summarize Notes",
        "Generate Quiz",
        "Generate Flashcards"
    ]
)


# 1. UPLOAD STUDY MATERIALS
if menu == "Upload Study Materials":

    st.header("📚 Upload Study Materials")

    uploaded_file = st.file_uploader(
        "Upload your lecture notes",
        type=["pdf", "txt"]
    )

    if uploaded_file:
        if st.button("Process Document", type="primary"):

            try:
                with st.spinner("Processing your document..."):
                    text = process_document(uploaded_file)

                st.session_state.document_text = text
                st.session_state.document_name = uploaded_file.name
                st.session_state.chat_history = []
                st.session_state.quiz_data = None
                st.session_state.flashcards = None

                st.success("Document processed successfully!")
                st.write(f"**File:** {uploaded_file.name}")
                st.write(f"**Extracted characters:** {len(text):,}")

            except Exception as error:
                st.error(f"Document processing failed: {error}")

    if st.session_state.document_text:
        st.success(
            f"Currently loaded: {st.session_state.document_name}"
        )


# 2. ASK AI
elif menu == "Ask AI":

    st.header("💬 Ask StudyMate AI")

    if require_document():

        st.caption(
            f"Answering questions using: {st.session_state.document_name}"
        )

        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        question = st.chat_input("What would you like to learn?")

        if question:

            st.session_state.chat_history.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):

                try:
                    with st.spinner("StudyMate AI is thinking..."):

                        response = answer_question(
                            st.session_state.document_text,
                            question,
                            st.session_state.chat_history[:-1]
                        )

                    st.markdown(response)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": response
                    })

                except Exception as error:
                    st.error(f"AI request failed: {error}")


# 3. SUMMARIZE NOTES
elif menu == "Summarize Notes":

    st.header("📝 Summarize Your Notes")

    if require_document():

        st.write(
            "Generate a structured summary of your uploaded study material."
        )

        if st.button("Generate Summary", type="primary"):

            try:
                with st.spinner("Generating your summary..."):

                    summary = summarize_notes(
                        st.session_state.document_text
                    )

                st.success("Summary generated successfully!")

                st.markdown(summary)

                st.download_button(
                    "Download Summary",
                    data=summary,
                    file_name="study_summary.txt",
                    mime="text/plain"
                )

            except Exception as error:
                st.error(f"Summary generation failed: {error}")


# 4. GENERATE QUIZ
elif menu == "Generate Quiz":

    st.header("🧠 Generate a Quiz")

    if require_document():

        number = st.slider(
            "Number of questions",
            min_value=3,
            max_value=10,
            value=5
        )

        if st.button("Generate Quiz", type="primary"):

            try:
                with st.spinner("Creating your quiz..."):

                    quiz = generate_quiz(
                        st.session_state.document_text,
                        number
                    )

                st.session_state.quiz_data = quiz
                st.success("Your quiz is ready!")

            except Exception as error:
                st.error(f"Quiz generation failed: {error}")

        if st.session_state.quiz_data:

            questions = st.session_state.quiz_data.get(
                "questions", []
            )

            if questions:

                with st.form("quiz_form"):

                    answers = []

                    for index, question in enumerate(questions):

                        st.markdown(
                            f"**Question {index + 1}: "
                            f"{question['question']}**"
                        )

                        selected = st.radio(
                            "Choose an answer:",
                            question["options"],
                            key=f"quiz_{index}",
                            index=None
                        )

                        answers.append(selected)

                        st.divider()

                    submitted = st.form_submit_button(
                        "Submit Quiz"
                    )

                if submitted:

                    score = 0

                    for index, question in enumerate(questions):

                        if answers[index] == question["answer"]:
                            score += 1

                    st.subheader(
                        f"Your score: {score}/{len(questions)}"
                    )

                    for index, question in enumerate(questions):

                        st.markdown(
                            f"**Question {index + 1}**"
                        )

                        if answers[index] == question["answer"]:
                            st.success("Correct!")
                        else:
                            st.error(
                                f"Incorrect. Correct answer: "
                                f"{question['answer']}"
                            )

                        st.info(question["explanation"])

                    if st.button("Create Another Quiz"):
                        st.session_state.quiz_data = None
                        st.rerun()

            else:
                st.error("No questions were returned. Generate the quiz again.")


# 5. GENERATE FLASHCARDS
elif menu == "Generate Flashcards":

    st.header("📖 Generate Flashcards")

    if require_document():

        number = st.slider(
            "Number of flashcards",
            min_value=3,
            max_value=15,
            value=5
        )

        if st.button("Generate Flashcards", type="primary"):

            try:
                with st.spinner("Creating your flashcards..."):

                    cards = generate_flashcards(
                        st.session_state.document_text,
                        number
                    )

                st.session_state.flashcards = cards

                st.success("Flashcards generated successfully!")

            except Exception as error:
                st.error(f"Flashcard generation failed: {error}")

        if st.session_state.flashcards:

            cards = st.session_state.flashcards.get(
                "flashcards", []
            )

            for index, card in enumerate(cards):

                with st.expander(
                    f"Flashcard {index + 1}: {card['question']}"
                ):

                    st.markdown("**Answer:**")
                    st.write(card["answer"])
