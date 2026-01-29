import streamlit as st

# header
st.header(" Anurag University Student Records Management")

# title of the app
st.title("Welcome to the Student Management System")

# subheader of the app
st.subheader("Manage students records efficiently and effectively")

# horizpontal line
st.markdown("---")

#text method to display information
st.text("This application allows you to perform CRUD operations on student records using a MYSQL database.")

#write method to provide additional details
st.write("Hello Streamlit")
st.write(123)
st.write([4,5,6])
st.write({"name": "sanjana", "age": 20})

# markdown method to display formatted text
st.markdown("### Features:\n- Add new student records\n- View existing student records\n- Update student information\n- Delete student records")
st.markdown("ITALIC TEXT")
st.markdown("**BOLD TEXT**")
st.markdown("- Item 1\n- Item 2\n- Item 3")

st.markdown("<h3 style='color:red'>red text</h3>",unsafe_allow_html=True)

#caption method to add captions
st.caption("This is a caption for the student records management system.")

#code method to display code snippets
st.code("""
        def add(a,b):
        return a+b
        """,language='python')
st.latex(r"""
        a^2 + b^2 = c^2
        """)

#divider method to separate sections
st.divider()
#button method to create interactive buttons
if st.button("Click Me"):
    st.write("Button Clicked!")
    st.success("Success! You clicked the button.")
    st.balloons()

else:
    st.write("Button not clicked yet.")
    st.error("Error! Please click the button.") 

#text input method to get user input
name = st.text_input("Enter Student Name:")
st.write(f"hello, {name}!")
#input should be characters only
if name.isalpha() :
    st.success("Valid name")
else:
    st.error("Invalid name! Please enter characters only.")
age = st.number_input("Enter Student Age:", min_value=1, max_value=100, step=1)
st.write(f"Age: {age}")
#feedback 
feedback = st.text_area("Provide your feedback about the app:")
st.write("Feedback received:", feedback)
#checkbox method to create checkboxes
if st.checkbox("I agree to the terms and conditions"):
    st.write("Thank you for agreeing!")

#radio button method to create radio buttons
gender = st.radio("Select Gender:", ("Male", "Female", "Other"))
st.write(f"Selected Gender: {gender}")
#selectbox method to create dropdowns
course = st.selectbox("Select Course:", ["Mathematics", "Science", "History", "Art"])
st.write(f"Selected Course: {course}")
#multiselect method to allow multiple selections
hobbies = st.multiselect("Select Hobbies:", ["Reading", "Sports", "Music", "Traveling"])
st.write(f"Selected Hobbies: {hobbies}")
#slider method to create sliders
rating = st.slider("Rate the App:", 1, 10, 5)
st.write(f"App Rating: {rating}")
#FILE UPLOAD
uploaded_file = st.file_uploader("Upload Student Photo:", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Student Photo", use_column_width=True)
    st.success("File uploaded successfully!")
    st.write("Filename:", uploaded_file.name)
#form method to create forms
with st.form("student_form"):
    student_name = st.text_input("Student Name:")
    student_age = st.number_input("Student Age:", 0,100)
    submit_button = st.form_submit_button("Submit")

    if submit_button:
        st.write(f"Student Name: {student_name}")
        st.write(f"Student Age: {student_age}")
        st.success("Form submitted successfully!")
#fom submitn button login form
with st.form("login_form"):
    username = st.text_input("Username:")
    password = st.text_input("Password:", type="password")
    login_button = st.form_submit_button("Login")

    if login_button:
       st.success(f"Welcome, {username}!")
st.divider()
#columns method to create multi-column layouts
col1, col2, col3 = st.columns(3) 
with col1:
    st.header("Column 1")
    st.write("This is the first column.")
with col2:
    st.header("Column 2")
    st.write("This is the second column.")
with col3:
    st.header("Column 3")
    st.write("This is the third column.")
st.divider()
#container method to create containers
container = st.container()
container.write("This is inside the container.")
container.button("Container Button")
st.divider()
#table method to display data in tabular format
data = {
    "Name": ["Keer", "Kavi", "Lella"],
    "Age": [20, 21, 19],
    "Course": ["Mathematics", "Science", "History"]
}
st.table(data)
st.divider()
#sidebar method to create sidebars
st.sidebar.title("Menu")
option = st.sidebar.selectbox("Select Page:", ["Home", "About", "Contact", "Help"])
st.sidebar.write(f"You selected: {option}")
