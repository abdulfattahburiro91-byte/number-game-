import streamlit as st
import random

st.title("🎮 Number Guessing Game")

# Store the random number and tries
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.tries = 0

# User input
guess = st.number_input("Enter your guess (1-100):", min_value=1, max_value=100, step=1)
submit = st.button("Check")

if submit:
    st.session_state.tries += 1
    if guess < st.session_state.number:
        st.write("🔼 Too low! Try again.")
    elif guess > st.session_state.number:
        st.write("🔽 Too high! Try again.")
    else:
        st.success(f"🎉 Correct! You guessed it in {st.session_state.tries} tries.")
        st.session_state.number = random.randint(1, 100)
        st.session_state.tries = 0