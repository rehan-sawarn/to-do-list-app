import streamlit as st
from datetime import datetime

st.set_page_config(page_title="AI To-Do List", page_icon="✅", layout="centered")

st.title("📝 AI-Powered To-Do List")
st.caption("Your simple and smart task manager")

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Input for new task
with st.form("add_task", clear_on_submit=True):
    task = st.text_input("Add a new task:")
    submitted = st.form_submit_button("➕ Add Task")
    if submitted and task:
        st.session_state.tasks.append(
            {"task": task, "done": False, "time": datetime.now().strftime("%H:%M:%S")}
        )

# Display tasks
st.subheader("Your Tasks")
if st.session_state.tasks:
    for i, t in enumerate(st.session_state.tasks):
        col1, col2, col3 = st.columns([6, 1, 1])
        with col1:
            if t["done"]:
                st.markdown(f"✅ ~~{t['task']}~~ *(added {t['time']})*")
            else:
                st.markdown(f"🔹 {t['task']} *(added {t['time']})*")
        with col2:
            if st.button("Done", key=f"done_{i}"):
                st.session_state.tasks[i]["done"] = True
        with col3:
            if st.button("🗑️", key=f"delete_{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()
else:
    st.info("No tasks yet! Add one above ☝️")

# Footer
st.markdown("---")
st.caption("Built with ❤️ using Streamlit + Python")
