import streamlit as st
import base64

# ----------------------------------
# Page Configuration
# ----------------------------------
st.set_page_config(
    page_title="Harika To-Do List",
    page_icon="✏️",
    layout="centered"
)

# ----------------------------------
# Function to load GIF
# ----------------------------------
def get_base64(file):
    with open(file, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

gif = get_base64("background.gif")

# ----------------------------------
# Custom CSS
# ----------------------------------
st.markdown(f"""
<style>

.stApp{{
    background-color:#d8ffd8;
    background-image:url("data:image/gif;base64,{gif}");
    background-size:cover;
    background-repeat:no-repeat;
    background-position:center;
    background-attachment:fixed;
}}

.title{{
    text-align:center;
    color:darkgreen;
    font-size:55px;
    font-weight:bold;
    animation: glow 2s infinite alternate;
}}

@keyframes glow{{
from{{text-shadow:0 0 5px white;}}
to{{text-shadow:0 0 20px lime;}}
}}

.glass{{
background:rgba(255,255,255,0.35);
backdrop-filter:blur(15px);
padding:20px;
border-radius:20px;
box-shadow:0 8px 25px rgba(0,0,0,0.2);
}}

.footer{{
text-align:center;
font-size:18px;
color:green;
}}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# Title
# ----------------------------------
st.markdown(
    "<div class='title'>✏️ Harika TO-DO-LIST ✏️</div>",
    unsafe_allow_html=True
)

st.write("")

# ----------------------------------
# Session State
# ----------------------------------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# ----------------------------------
# Add Task
# ----------------------------------
with st.container():

    st.markdown("<div class='glass'>", unsafe_allow_html=True)

    task = st.text_input("📝 Enter a Task")

    if st.button("➕ Add Task"):

        if task.strip():

            st.session_state.tasks.append(
                {
                    "task": task,
                    "done": False
                }
            )

    st.markdown("</div>", unsafe_allow_html=True)

st.write("")

# ----------------------------------
# Display Tasks
# ----------------------------------
completed = 0

for i, t in enumerate(st.session_state.tasks):

    col1, col2 = st.columns([8,1])

    with col1:

        done = st.checkbox(
            t["task"],
            value=t["done"],
            key=i
        )

        st.session_state.tasks[i]["done"] = done

        if done:
            completed += 1

    with col2:

        if st.button("❌", key=f"delete{i}"):

            st.session_state.tasks.pop(i)

            st.rerun()

# ----------------------------------
# Progress
# ----------------------------------
if len(st.session_state.tasks) > 0:

    percent = int((completed / len(st.session_state.tasks)) * 100)

    st.subheader("📊 Progress")

    st.progress(percent / 100)

    st.success(f"Completed: {percent}%")

    if percent == 100:
        st.balloons()
        st.success("🎉 Congratulations! All tasks completed!")

# ----------------------------------
# Clear Completed Tasks
# ----------------------------------
if st.button("🧹 Clear Completed Tasks"):

    st.session_state.tasks = [
        task for task in st.session_state.tasks
        if not task["done"]
    ]

    st.rerun()

st.write("---")

st.markdown(
"""
<div class='footer'>
 <b>Harika</b>
</div>
""",
unsafe_allow_html=True
)