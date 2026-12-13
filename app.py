"""
My Buildathon 2 project (Streamlit)
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""
import streamlit as st

st.set_page_config(
    page_title="Study Planner",
    page_icon="📚",
    layout="wide"
)

# Custom Design
st.markdown("""
<style>
.stApp {
    background-color: #F8FAFC;
    color: #111827;
}
h1, h2, h3, p, label, span, div {
    color: #111827;
}
input {
    color: #111827 !important;
}
</style>
""", unsafe_allow_html=True)

# ---------- 1. Page setup ----------
# TODO: your app's name and an emoji




# ---------- 2. Memory (session_state) ----------
# Everything your app must REMEMBER between clicks goes here.
# (Remember: every click reruns this whole file from the top.)
# TODO: add what your app needs, e.g. st.session_state.score = 0
if "entries" not in st.session_state:
    st.session_state.entries = []


# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.title("📚 Study Planner")
    st.divider()

    st.subheader("About")
    st.write(
        "Your personal study assistant. "
        "Organize tasks, manage deadlines, and track progress."
    )

    st.divider()
    st.subheader("Features")
    st.write("✅ Add study tasks")
    st.write("✅ Set deadlines")
    st.write("✅ Track completed tasks")
    st.write("✅ Edit and delete tasks")
    st.write("✅ Download your task list")

# ---------- 4. Title ----------
st.title("📚 My Study Planner")

st.markdown("""
### Welcome to your Study Space! 👋
Plan your tasks, track your progress, and stay organized.
""")

st.divider()
# ---------- 5. Inputs ----------
st.subheader("📝 Add a New Study Task")

text = st.text_input(
    "What do you need to study?",
    placeholder="Example: Study Python basics"
)

deadline = st.date_input("📅 Choose deadline")


# ---------- 6. Action + logic ----------
# TODO: replace with what should happen when the user clicks
if st.button("➕ Add Study Task", type="primary", use_container_width=True):
    if text.strip():
        st.session_state.entries.append(
            f"{text.strip()} - Deadline: {deadline}"
        )
        st.success(f"✅ Added: {text}")
        st.rerun()
    else:
        st.warning("Please enter a study task first.")


# ---------- 7. Output ----------
# TODO: show your results: st.write, st.metric, st.table, st.bar_chart...
# Search Tasks
st.subheader("🔍 Find Your Tasks")

search_text = st.text_input(
    "Search by task name",
    placeholder="Type a subject or task name..."
)
from datetime import date
st.subheader("Your items")

total = len(st.session_state.entries)

if total > 0:
    sorted_entries = sorted(
    enumerate(st.session_state.entries),
    key=lambda pair: pair[1].split("Deadline: ")[1]
    if "Deadline: " in pair[1] else "9999-12-31"
)

    filtered_entries = [
    (original_index, item)
    for original_index, item in sorted_entries
    if search_text.lower() in item.lower()
]

    for number, (original_index, item) in enumerate(filtered_entries, start=1):

        col1, col2 = st.columns([4, 1])

        with col1:
            st.checkbox(
                f"{number}. {item}",
                key=f"task_{original_index + 1}"
            )
            if "Deadline: " in item:
                deadline_text = item.split("Deadline: ", 1)[1].strip()
                deadline = date.fromisoformat(deadline_text)

        if deadline < date.today():

               st.error("Deadline overdue!")
        elif deadline == date.today():
               st.warning("Deadline is today!")
        else:
               st.success("You still have time!")
        with col2:
            if st.button("Edit", key=f"edit_{number}"):
                st.session_state.edit_task = original_index
                st.rerun()

        if st.button("Delete", key=f"delete_{number}"):
            st.session_state.entries.pop(original_index)
            st.rerun()
    completed = sum(
            st.session_state.get(f"task_{i}", False)
            for i in range(1, total + 1)
    )

    pending = total - completed

    st.subheader("Task Statistics")

    if st.button("Clear All Tasks"):
        st.session_state.entries.clear()
        st.rerun()

    progress = completed / total
    st.progress(progress)

    

    st.write(f"Completed: {completed}/{total} tasks")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tasks", total)
    col2.metric("Completed", completed)
    col3.metric("Pending", pending)
# 9. Download Tasks

import pandas as pd

if st.session_state.entries:
    df = pd.DataFrame(
        st.session_state.entries,
        columns=["Study Tasks"]
    )

    csv = df.to_csv(index=False)

    st.download_button(
        label="Download Tasks",
        data=csv,
        file_name="study_tasks.csv",
        mime="text/csv"
    )
else:
    st.info("Nothing yet. Add something above!")

        
# 8. Edit Task

if "edit_task" in st.session_state:
    task_index = st.session_state.edit_task

    st.subheader("Edit Your Task")

    new_task = st.text_input(
        "Update your task",
        value=st.session_state.entries[task_index]
    )

    if st.button("Save Changes"):
        st.session_state.entries[task_index] = new_task
        del st.session_state.edit_task
        st.rerun()