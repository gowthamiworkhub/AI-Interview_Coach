import streamlit as st
from questions import QUESTIONS
from evaluator import evaluate_answer


st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🎤",
    layout="centered"
)

st.title("🎤 AI Interview Coach")

st.write(
    "Practice your interview with an AI interviewer."
)


# --------------------------------------------------
# Initialize session state
# --------------------------------------------------

if "question_index" not in st.session_state:
    st.session_state.question_index = 0

if "answers" not in st.session_state:
    st.session_state.answers = []

if "scores" not in st.session_state:
    st.session_state.scores = []

if "result" not in st.session_state:
    st.session_state.result = None


# --------------------------------------------------
# Get current question
# --------------------------------------------------

question_index = st.session_state.question_index


# --------------------------------------------------
# Interview completed
# --------------------------------------------------

if question_index >= len(QUESTIONS):

    st.success("🎉 Interview completed!")

    if st.session_state.scores:

        st.subheader("📊 Interview Summary")

        categories = [
            "relevance",
            "completeness",
            "technical_quality",
            "clarity",
            "confidence"
        ]

        for category in categories:

            total = sum(
                score.get(category, 0)
                for score in st.session_state.scores
            )

            average = total / len(st.session_state.scores)

            st.metric(
                category.replace("_", " ").title(),
                f"{average:.1f}/10"
            )

    if st.button("🔄 Restart Interview"):

        st.session_state.question_index = 0
        st.session_state.answers = []
        st.session_state.scores = []
        st.session_state.result = None

        st.rerun()


# --------------------------------------------------
# Current question
# --------------------------------------------------

else:

    question = QUESTIONS[question_index]

    st.subheader(
        f"Question {question_index + 1} of {len(QUESTIONS)}"
    )

    st.write(question)


    # --------------------------------------------------
    # Answer input
    # --------------------------------------------------

    answer = st.text_area(
        "Type your answer:",
        height=200,
        key=f"answer_{question_index}"
    )


    # --------------------------------------------------
    # Evaluate answer
    # --------------------------------------------------

    if st.button("Evaluate Answer"):

        if not answer.strip():

            st.warning("Please provide an answer.")

        else:

            with st.spinner("🤖 AI is evaluating your answer..."):

                try:

                    result = evaluate_answer(
                        question,
                        answer
                    )

                    # Save answer
                    st.session_state.answers.append(answer)

                    # Save score
                    st.session_state.scores.append(result)

                    # Save result
                    st.session_state.result = result

                    st.success("Answer evaluated!")

                except Exception as e:

                    st.error(
                        "Unable to evaluate your answer."
                    )

                    st.exception(e)


    # --------------------------------------------------
    # Display feedback
    # --------------------------------------------------

    if st.session_state.result is not None:

        result = st.session_state.result

        st.subheader("📊 Your Feedback")

        st.write(
            result.get(
                "overall_feedback",
                "No feedback was returned."
            )
        )

        st.subheader("Scores")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Relevance",
                f"{result.get('relevance', 0)}/10"
            )

            st.metric(
                "Completeness",
                f"{result.get('completeness', 0)}/10"
            )

            st.metric(
                "Technical Quality",
                f"{result.get('technical_quality', 0)}/10"
            )

        with col2:

            st.metric(
                "Clarity",
                f"{result.get('clarity', 0)}/10"
            )

            st.metric(
                "Confidence",
                f"{result.get('confidence', 0)}/10"
            )


        # --------------------------------------------------
        # Next question
        # --------------------------------------------------

        if st.button("➡️ Next Question"):

            st.session_state.question_index += 1
            st.session_state.result = None

            st.rerun()

