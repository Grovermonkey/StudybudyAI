#Study - Helper bot - Stay Motivated
#PLS DO NOT TOUCH MY CODE IT TAKES A LONG TIME
import streamlit as st
import  random
if "log_in" not in st.session_state:
    st.session_state.log_in = False

if "attempts" not in st.session_state:
    st.session_state.attempts = 0
st.session_state.attempts += 1

if not st.session_state.log_in:
    st.title('Study Helper AI')
    st.subheader('Helping you study since 2026')
    name = st.text_input('Enter Name: ')
    email = st.text_input('Enter Email: ')
    password = st.text_input('Enter Password: ', type='password')
    if st.button('Login'):
        if password == 'homework':
            st.session_state.logged_in = True
            st.session_state.name = name
            st.session_state.name = email
        else:
            st.write('Wrong  password')

st.title('Study Helper AI')
st.subheader('Helping you study since 2026')

choice = st.selectbox (
    'Please select your choice',
    ['Maths', 'Reading', 'Science','3d Modeling','Technology','Woodwork','Avionics']
)


mood = st.radio(
    'How do you feel today?',
    ['Tired', 'Okay', 'Annoyed', 'Sad', 'Good', 'Happy'])

if st.button('Create My Study Plan'):
    if choice == 'Maths':
        task = "Solve 5 Math Problems"
    elif choice == 'Reading':
        task = "Read 3 Chapters of a book"
    elif choice == 'Science':
        task = "Do 1 science badge activity"
    elif choice == 'Technology':
        task = "Design a game on SCRATCH"
    elif choice == '3d Modeling':
        task = "Design a small/medium/large 3d object. (If you own 3d printer print the file)"
    elif choice == 'Woodwork':
        task = "Practice measuring and sizing what you project. If possible practice making a small table."
    elif choice == 'Avionics':
        task = "Use Geo-Fs to fly a domestic flight. (Create your flight plan on 'Simbrief')"
        #motivation
    quotes = [
            "Progress beats perfection",
            "You can do hard things",
            "One step today helps learning tommorow",
            "Keep learning everyday"
     ]

    st.write(task)
    st.info(task)
    st.write("Motivation")
    st.success(random.choice(quotes))
    st.write("Bonus Challenge")
    st.write("Teach someone what you learned today")
