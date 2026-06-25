# app.py

import streamlit as st
from pathlib import Path

from rag.retriever import Retriever
from rag.grok_client import generate_response
from utils.file_handler import process_uploaded_file, format_file_content

st.set_page_config(
    page_title="College Event Planner",
    page_icon="🎓",
    layout="wide"
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I'm your college event planning assistant powered by Mistral AI. Tell me what event you'd like to plan, and I will help you create a full schedule, budget, checklist, and promotion plan. You can also upload images, PDFs, or text files for reference."
        }
    ]

if "event_type" not in st.session_state:
    st.session_state.event_type = "Hackathon"

if "attendance" not in st.session_state:
    st.session_state.attendance = 100

if "budget" not in st.session_state:
    st.session_state.budget = 20000

if "timeline" not in st.session_state:
    st.session_state.timeline = 3

if "uploaded_files_content" not in st.session_state:
    st.session_state.uploaded_files_content = {}

if "retriever" not in st.session_state:
    st.session_state.retriever = Retriever()

with st.sidebar:
    st.header("⚙️ Event Settings")
    st.session_state.event_type = st.selectbox(
        "Event Type",
        [
            "Hackathon",
            "Workshop",
            "Technical Fest",
            "Cultural Night",
            "Sports Day",
            "Guest Lecture",
            "Farewell Party",
            "Fresher's Welcome",
            "Blood Donation Camp",
            "Career Fair"
        ],
        index=[
            "Hackathon",
            "Workshop",
            "Technical Fest",
            "Cultural Night",
            "Sports Day",
            "Guest Lecture",
            "Farewell Party",
            "Fresher's Welcome",
            "Blood Donation Camp",
            "Career Fair"
        ].index(st.session_state.event_type)
    )
    st.session_state.attendance = st.number_input(
        "Expected Attendance",
        min_value=10,
        value=st.session_state.attendance
    )
    st.session_state.budget = st.number_input(
        "Budget (₹)",
        min_value=1000,
        value=st.session_state.budget
    )
    st.session_state.timeline = st.number_input(
        "Weeks Until Event",
        min_value=1,
        value=st.session_state.timeline
    )
    
    st.divider()
    st.header("📎 Upload Reference Files")
    st.write("Supported formats: PDF, TXT, MD, PNG, JPG, JPEG, GIF, BMP, MP3, WAV, M4A, AAC")
    
    uploaded_files = st.file_uploader(
        "Upload documents, images, or audio files",
        type=["pdf", "txt", "md", "png", "jpg", "jpeg", "gif", "bmp", "mp3", "wav", "m4a", "aac"],
        accept_multiple_files=True
    )
    
    if uploaded_files:
        for file in uploaded_files:
            file_content = process_uploaded_file(file)
            st.session_state.uploaded_files_content[file.name] = file_content
            st.success(f"✓ Loaded: {file.name}")
    
    if st.session_state.uploaded_files_content:
        st.write(f"**Files loaded:** {len(st.session_state.uploaded_files_content)}")
        for name, content in st.session_state.uploaded_files_content.items():
            st.write(f"- {name}")
        if st.button("Clear Uploaded Files"):
            st.session_state.uploaded_files_content = {}
    
    st.divider()
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! I'm your college event planning assistant powered by Grok AI. Tell me what event you'd like to plan, and I will help you create a full schedule, budget, checklist, and promotion plan. You can also upload images, PDFs, or text files for reference."
            }
        ]
        st.rerun()

st.title("🎓 College Club Event Planner - Mistral AI Chatbot")
st.write("Powered by Mistral AI | Upload files, set event parameters, and get AI-driven event planning assistance.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type your event query or request...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    query = f"""
Event Type: {st.session_state.event_type}
Attendance: {st.session_state.attendance}
Budget: {st.session_state.budget}
Timeline: {st.session_state.timeline} weeks
User Request: {user_input}
"""

    retrieved_docs = st.session_state.retriever.retrieve(query, top_k=5)
    context = "\n\n".join(retrieved_docs)
    
    # Add uploaded files context
    files_context = ""
    if st.session_state.uploaded_files_content:
        files_context = "\n\n--- USER PROVIDED DOCUMENTS ---\n"
        for file_name, content in st.session_state.uploaded_files_content.items():
            files_context += format_file_content(file_name, content)
        files_context += "--- END USER DOCUMENTS ---\n"

    prompt = f"""You are an expert college event planner powered by Mistral AI.

Retrieved Event Templates:

{context}
{files_context}

User Event Parameters:
- Event Type: {st.session_state.event_type}
- Expected Attendance: {st.session_state.attendance}
- Budget: ₹{st.session_state.budget}
- Timeline: {st.session_state.timeline} weeks

User Request:
{user_input}

Use the entire text of the uploaded files and the retrieved templates to build a complete plan. Do not reduce the uploaded file content to a single sentence. Where uploaded file content is long, incorporate it directly into the plan.

Based on the above information, provide:

1. **Event Summary** - Brief overview of the planned event
2. **Week-wise Timeline** - Detailed breakdown by week
3. **Budget Breakdown** - Itemized costs
4. **Detailed Checklist** - All tasks to complete
5. **Promotion Plan** - Marketing and outreach strategies
6. **Risk Management** - Potential issues and solutions
7. **Post Event Tasks** - Follow-up activities

Use retrieved templates and user-provided documents when available. Provide practical, actionable advice.
"""

    with st.spinner("🤖 Mistral AI is generating your event plan..."):
        response = generate_response(prompt)

    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()
