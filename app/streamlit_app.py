import os
import requests
import streamlit as st

# ---------------------------------------------------
# Configuration
# ---------------------------------------------------

API_URL = "http://127.0.0.1:8000/agent"

st.set_page_config(
    page_title="Autonomous AI Agent",
    page_icon="AI",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------
# Custom CSS
# ---------------------------------------------------

st.markdown("""
<style>

.block-container{
    padding-top:2rem;
    padding-left:3rem;
    padding-right:3rem;
    padding-bottom:2rem;
}

h1,h2,h3{
    font-weight:600;
}

.stTextArea textarea{
    border-radius:10px;
    font-size:16px;
}

.stButton>button{
    width:100%;
    height:48px;
    border-radius:8px;
    font-size:16px;
    font-weight:600;
}

.metric-box{
    background:#f8f9fa;
    border-radius:10px;
    padding:15px;
}

footer{
    visibility:hidden;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

with st.sidebar:

    st.title("Autonomous AI Agent")

    st.markdown("---")

    st.write(
        """
This application generates professional business documents using an autonomous AI workflow.

Workflow:

- Planning
- Task Execution
- Self Review
- Document Generation
"""
    )

    st.markdown("---")

    st.caption("Powered by FastAPI • Python • LangChain • Groq")

# ---------------------------------------------------
# Header
# ---------------------------------------------------

st.title("Autonomous AI Agent")

st.write(
    """
Generate professional business documents by providing a business requirement.
The AI agent automatically plans the workflow, executes each task,
reviews the generated content, and produces a final Word document.
"""
)

# ---------------------------------------------------
# Example Requests
# ---------------------------------------------------

with st.expander("Example Requests"):

    st.markdown("""
- Business Proposal for an AI Healthcare Startup

- Market Research Report for Electric Vehicles

- Marketing Strategy for an E-commerce Brand

- Investor Pitch for a SaaS Startup

- Business Expansion Plan
""")

# ---------------------------------------------------
# Input
# ---------------------------------------------------

request_text = st.text_area(
    "Business Requirement",
    height=220,
    placeholder="Example: Create a business proposal for an AI Healthcare Startup targeting small hospitals in India."
)

# ---------------------------------------------------
# Generate Button
# ---------------------------------------------------

generate = st.button(
    "Generate Document",
    use_container_width=True
)

# ---------------------------------------------------
# API Call
# ---------------------------------------------------

if generate:

    if not request_text.strip():

        st.warning("Please enter a business requirement.")
        st.stop()

    progress = st.progress(0)

    try:

        progress.progress(20)

        with st.spinner("Generating document..."):

            response = requests.post(
                API_URL,
                json={
                    "request": request_text
                },
                timeout=120
            )

        progress.progress(70)

        if response.status_code != 200:

            st.error(response.text)
            st.stop()

        result = response.json()

        progress.progress(100)

        st.success("Document generated successfully.")

        # --------------------------------------------
        # Metrics
        # --------------------------------------------

        col1, col2, col3 = st.columns(3)

        col1.metric("Tasks", len(result["plan"]))
        col2.metric("Status", "Completed")
        col3.metric("Output", "DOCX")

        st.divider()

        # --------------------------------------------
        # Tabs
        # --------------------------------------------

        tab1, tab2, tab3, tab4 = st.tabs([
            "Plan",
            "Execution Log",
            "Review",
            "Document"
        ])

        # --------------------------------------------
        # Plan
        # --------------------------------------------

        with tab1:

            st.subheader("Execution Plan")

            for item in result["plan"]:

                st.write(f"{item['step']}. {item['task']}")

        # --------------------------------------------
        # Logs
        # --------------------------------------------

        with tab2:

            st.subheader("Execution Log")

            for log in result["execution_log"]:

                st.write(log)

        # --------------------------------------------
        # Review
        # --------------------------------------------

        with tab3:

            st.subheader("Review")

            st.info(result["review"])

        # --------------------------------------------
        # Document
        # --------------------------------------------

        with tab4:

            st.subheader("Generated Document")

            document_path = result["document_path"]

            st.code(document_path)

            if os.path.exists(document_path):

                with open(document_path, "rb") as file:

                    st.download_button(
                        "Download Word Document",
                        data=file,
                        file_name=os.path.basename(document_path),
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True
                    )

            else:

                st.warning("Generated file not found.")

    except requests.exceptions.ConnectionError:

        st.error("Unable to connect to the backend server.")

    except requests.exceptions.Timeout:

        st.error("The request timed out.")

    except Exception as e:

        st.error(str(e))

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

st.divider()

st.caption(
    "Autonomous AI Agent | Streamlit • FastAPI • Python • LangChain • Groq"
)