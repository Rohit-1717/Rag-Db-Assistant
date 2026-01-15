import streamlit as st

# ================= Admin AI Engine =================
from app.admin.admin_ai_engine import run_admin_ai

# ================= Worker (Jobs) ===================
from app.rag.job_retriever import retrieve_jobs
from app.rag.job_chain import generate_job_answer
from app.db.mongodb import db

st.set_page_config(page_title="BlueCollar AI Platform", layout="wide")

# ---------------- Sidebar ----------------
st.sidebar.title("🧭 Navigation")
role = st.sidebar.radio("Select Panel", ["Admin Panel", "Worker Panel"])

st.sidebar.markdown("---")
st.sidebar.markdown("**BlueCollar AI Platform**")
st.sidebar.markdown("AI-powered workforce & job assistant")

# ======================================================
# =================== ADMIN PANEL ======================
# ======================================================
if role == "Admin Panel":
    st.title("🛠️ Admin Panel – Database AI Assistant")
    st.write("Ask anything about the database: workers, jobs, counts, insights.")

    admin_query = st.text_input(
        "Ask admin question",
        placeholder="e.g. Who is the highest paid worker? | How many electricians in Delhi? | Show last 5 jobs"
    )

    if admin_query:
        with st.spinner("AI analyzing database..."):
            answer = run_admin_ai(admin_query)

        st.success("Answer")
        st.write(answer)

# ======================================================
# =================== WORKER PANEL =====================
# ======================================================
elif role == "Worker Panel":
    st.title("💼 Worker Panel – Job Assistant")
    st.write("Browse latest jobs and ask the AI assistant.")

    # ---------------- Latest Jobs Section ----------------
    st.subheader("🆕 Latest Jobs")

    jobs_collection = db["jobs"]
    latest_jobs = list(jobs_collection.find().sort("scraped_at", -1).limit(6))

    if not latest_jobs:
        st.info("No jobs found yet. Please wait for scraper to run.")
    else:
        cols = st.columns(2)
        for idx, job in enumerate(latest_jobs):
            with cols[idx % 2]:
                st.markdown(f"""
                **{job.get('title')}**  
                {job.get('company')} – {job.get('location')}  
                {job.get('summary', '')}
                """)
                st.markdown("---")

    # ---------------- AI Chat Section ----------------
    st.subheader("🤖 Ask AI About Jobs")

    if "job_chat_history" not in st.session_state:
        st.session_state.job_chat_history = []

    user_query = st.chat_input(
        "e.g. Electrician jobs in Delhi, which pays more, night shift jobs?"
    )

    if user_query:
        st.session_state.job_chat_history.append({
            "role": "user",
            "content": user_query
        })

        with st.spinner("Searching jobs..."):
            jobs = retrieve_jobs(user_query)
            answer = generate_job_answer(
                query=user_query,
                jobs=jobs,
                chat_history=st.session_state.job_chat_history
            )

        st.session_state.job_chat_history.append({
            "role": "assistant",
            "content": answer
        })

    # Render chat
    for msg in st.session_state.job_chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
