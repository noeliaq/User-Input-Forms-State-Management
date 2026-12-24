
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Python Quiz App",
    page_icon="📝",
    layout="centered"
)

# Quiz questions
# The "questions" variable stores all quiz questions in a list of dictionaries.
# Each dictionary contains:
# - question: The question displayed to the user.
# - options: The possible answers.
# - answer: The index number of the correct answer.
#
# Index numbers start at 0:
# 0 = First option, 1 = Second option, etc.

questions = [
    {
        "question": "What does HTML stand for?",
        "options": [
            "Hyper Text Markup Language",
            "High Tech Modern Language",
            "Hyper Transfer Markup Language",
            "Home Tool Markup Language"
        ],
        "answer": 0
    },
    {
        "question": "Which CSS property changes text color?",
        "options": [
            "font-style",
            "background",
            "color",
            "text-decoration"
        ],
        "answer": 2
    },
    {
        "question": "Which keyword declares a variable in JavaScript?",
        "options": [
            "var",
            "define",
            "int",
            "variable"
        ],
        "answer": 0
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": [
            "function",
            "def",
            "func",
            "create"
        ],
        "answer": 1
    },
    {
        "question": "What does API stand for?",
        "options": [
            "Application Programming Interface",
            "Advanced Program Integration",
            "Automated Python Instruction",
            "Application Process Internet"
        ],
        "answer": 0
    }
]

# Initialize session state

# Session state remembers information when Streamlit
# refreshes or reruns the application.

# Tracks which question the user is currently viewing.
if "current_question" not in st.session_state:
    st.session_state.current_question = 0

# Stores the user's total number of correct answers.
if "score" not in st.session_state:
    st.session_state.score = 0

# Tracks whether the current question has been answered.
if "answered" not in st.session_state:
    st.session_state.answered = False

# Stores the index of the answer selected by the user.
# None means the user has not selected an answer yet.
if "selected_answer" not in st.session_state:
    st.session_state.selected_answer = None


# Title

# Displays the main heading of the quiz application.
st.title("📝 Web Development Quiz")

# Displays a short description underneath the title.
st.write("Test your knowledge of HTML, CSS, JavaScript, Python, and APIs!")

# Calculates the total number of questions in the quiz.
total_questions = len(questions)

# Restart function
def restart_quiz():
    # Returns the quiz to the first question.
    st.session_state.current_question = 0

    # Resets the score to zero.
    st.session_state.score = 0

    # Allows the user to answer questions again.
    st.session_state.answered = False

    # Clears the previously selected answer.
    st.session_state.selected_answer = None

# Results screen

# Checks whether the user has answered all questions.
# If the current question number reaches the total,
# the results screen is displayed.


if st.session_state.current_question >= total_questions:

    # Displays the quiz completion heading.
    st.header("🎉 Quiz Completed!")

    # Displays the user's final score.
    st.subheader(
        f"Your Final Score: {st.session_state.score}/{total_questions}"
    )

    # Calculates the user's final score as a percentage.
    percentage = (st.session_state.score / total_questions) * 100

    # Displays a progress bar representing the final percentage.
    # Dividing by 100 converts the percentage into a value
    # between 0 and 1, which Streamlit expects.
    st.progress(percentage / 100)

    # Displays the percentage score without decimal places.
    st.write(f"You scored {percentage:.0f}%")

    # Displays a different message depending on the final score.
    if percentage == 100:
        st.success("Excellent! Perfect score!")
    elif percentage >= 60:
        st.success("Good job! Keep practicing!")
    else:
        st.info("Keep learning. You can do better!")

    # Creates a button that allows the user to restart the quiz
    if st.button("🔄 Restart Quiz"):

        # Calls the restart function to reset all quiz values.
        restart_quiz()

        # Reruns the application to display the first question.
        st.rerun()

# Quiz screen

# If the quiz is not finished, display the current question.
else:

    # Gets the current question number from session state.
    current = st.session_state.current_question

    # Retrieves the question dictionary from the questions list.
    question = questions[current]

    # Progress indicator

    # Displays the current question number.
    # Adding 1 makes the question numbering start at 1
    # instead of 0.
    st.write(
        f"Question {current + 1} of {total_questions}"
    )

    # Displays a progress bar based on the current question.
    st.progress((current + 1) / total_questions)

    st.divider()

    # Display question

    # Displays the current question as a subheading.
    st.subheader(question["question"])

    # Answer selection

    # Creates radio buttons containing the available answers.
    selected = st.radio(
        "Choose your answer:",

        # Displays the answer choices for the current question.
        question["options"],

        # Starts with no answer selected.
        index=None,

        # Prevents changing the answer after submission.
        disabled=st.session_state.answered,

        # Gives each question a unique key.
        # This prevents Streamlit from confusing radio buttons
        # belonging to different questions.
        key=f"question_{current}"
    )

    # Submit answer
    # Only allows the user to submit an answer
    # if the current question has not already been answered.
    if not st.session_state.answered:

        # Creates the Submit Answer button.
        if st.button("Submit Answer"):

            # Checks whether the user selected an option
            if selected is None:
                st.warning("Please select an answer first.")

            else:

                # Finds the index number of the selected answer.
                # This allows it to be compared with the correct answer.
                selected_index = question["options"].index(selected)

                # Saves the selected answer in session state.
                st.session_state.selected_answer = selected_index

                # Checks whether the selected answer is correct.
                if selected_index == question["answer"]:

                    # Adds one point to the user's score
                    # if the answer is correct.
                    st.session_state.score += 1

                # Marks the question as answered.
                st.session_state.answered = True

                # Reruns the application to display the feedback.
                st.rerun()

    # Feedback after submission

     # Displays feedback only after the user submits an answer.
    if st.session_state.answered:

        # Compares the selected answer with the correct answer.
        if st.session_state.selected_answer == question["answer"]:
            st.success("✅ Correct! Well done!")
        else:
            st.error("❌ Incorrect!")

            # Displays the correct answer so the user can learn
            # from their mistake.
            st.info(
                f"Correct answer: "
                f"{question['options'][question['answer']]}"
            )

        # Next question button

        # Displays a button to move to the next question.
        if st.button("Next ➡️"):
            # Increases the question number by one.
            st.session_state.current_question += 1

            # Resets the answered status for the next question.
            st.session_state.answered = False

            # Clears the previously selected answer.
            st.session_state.selected_answer = None

            # Reruns the application to display the next question.
            st.rerun()

# Display current score
st.divider()

# This updates as the user answers questions correctly.
st.write(f"🏆 Current Score: {st.session_state.score}")