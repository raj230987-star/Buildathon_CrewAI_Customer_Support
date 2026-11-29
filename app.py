
import os
import streamlit as st

from datetime import datetime
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool, FileWriterTool

# Load environment variables
load_dotenv()

# Validate API keys
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is missing")

if not os.getenv("SERPER_API_KEY"):
    raise ValueError("SERPER_API_KEY is missing")

# Initialize the OpenAI LLM
llm = LLM(
    model="openai/gpt-4o-mini",
    temperature=0.3
)

# Initialize web search tool
search_tool = SerperDevTool()

# Initialize file writer tool
file_writer_tool = FileWriterTool()

print("LLM and CrewAI tools initialized successfully!")


# ==========================================
# AGENT 1: Assistant
# ==========================================

assistant_agent = Agent(
    role="Assistant",
    goal=(
        "Provide accurate, clear and helpful answers "
        "to customer queries using your own knowledge."
    ),
    backstory=(
        "You are an experienced customer support specialist "
        "who provides professional and easy-to-understand "
        "solutions without searching the internet."
    ),
    llm=llm,
    tools=[],
    verbose=True,
    allow_delegation=False
)


# ==========================================
# AGENT 2: Web Search Assistant
# ==========================================

web_search_agent = Agent(
    role="Web Search Assistant",
    goal=(
        "Search the internet for the customer query and "
        "provide an accurate answer supported by web sources."
    ),
    backstory=(
        "You are an expert web researcher who finds relevant "
        "and reliable information from online sources to "
        "help customers resolve their problems."
    ),
    llm=llm,
    tools=[search_tool],
    verbose=True,
    allow_delegation=False
)


# ==========================================
# AGENT 3: Entry Agent
# ==========================================

entry_agent = Agent(
    role="Entry Agent",
    goal=(
        "Save the original customer query and both agent "
        "answers into answers.txt and return both answers "
        "without changing their original content."
    ),
    backstory=(
        "You are a customer support documentation specialist "
        "responsible for maintaining accurate support records "
        "and presenting both answers to the customer."
    ),
    llm=llm,
    tools=[file_writer_tool],
    verbose=True,
    allow_delegation=False
)

print("All three agents created successfully!")


# ==========================================
# TASKS AND SEQUENTIAL CREW
# ==========================================

def run_support_crew(user_query):

    # Task 1: Direct answer
    assistant_task = Task(
        description=(
            "Answer the following customer query using "
            "your own knowledge without searching the web.\n"
            "Customer Query: {query}\n"
            "Provide a clear and helpful answer."
        ),
        expected_output=(
            "A clear, accurate and well-structured "
            "direct answer to the customer query."
        ),
        agent=assistant_agent
    )

    # Task 2: Web search answer
    web_search_task = Task(
        description=(
            "Search the web using the available search tool "
            "for the following customer query.\n"
            "Customer Query: {query}\n"
            "Generate an independent answer based on the "
            "search results and include relevant source URLs."
        ),
        expected_output=(
            "A detailed web-based answer with relevant "
            "source links."
        ),
        agent=web_search_agent
    )

    # Task 3: Save query and both answers
    entry_task = Task(
        description=(
            "Collect the original customer query and both "
            "answers from the previous tasks.\n"
            "Customer Query: {query}\n"
            "Date and Time: {timestamp}\n\n"
            "Use the file writer tool to save the following "
            "information into answers.txt:\n"
            "1. Date and Time\n"
            "2. Customer Query\n"
            "3. Assistant Answer\n"
            "4. Web Search Assistant Answer\n\n"
            "Preserve both answers without changing them. "
            "Write the file in the current project directory. "
            "Overwrite the previous file if it exists. "
            "Return both answers and report whether the "
            "file was saved successfully."
        ),
        expected_output=(
            "The original query, both complete answers "
            "and the file-saving status."
        ),
        agent=entry_agent,
        context=[assistant_task, web_search_task]
    )

    # Create the sequential crew
    support_crew = Crew(
        agents=[
            assistant_agent,
            web_search_agent,
            entry_agent
        ],
        tasks=[
            assistant_task,
            web_search_task,
            entry_task
        ],
        process=Process.sequential,
        verbose=True
    )

    # Execute the crew
    result = support_crew.kickoff(
        inputs={
            "query": user_query,
            "timestamp": datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )
        }
    )

    # Return individual task outputs
    return {
        "assistant_answer": assistant_task.output.raw,
        "web_search_answer": web_search_task.output.raw,
        "entry_result": entry_task.output.raw
    }


print("Tasks and sequential crew configured successfully!")


# ==========================================
# STREAMLIT USER INTERFACE
# ==========================================

st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🎧",
    layout="wide"
)

# Application heading
st.title("🎧 AI Customer Support System")

st.caption(
    "Multi-Agent Intelligence | CrewAI + OpenAI + Serper"
)

st.divider()

# Dashboard metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Agents", "3")

with col2:
    st.metric("Web Search", "Enabled")

with col3:
    st.metric("Execution Mode", "Sequential")

st.divider()

# Sidebar
with st.sidebar:

    st.header("🤖 Agent Information")

    st.subheader("1. Assistant")
    st.write("Provides direct knowledge-based answers.")

    st.subheader("2. Web Search Assistant")
    st.write("Searches the web using Serper API.")

    st.subheader("3. Entry Agent")
    st.write("Saves the query and both answers.")

    st.divider()

    st.header("⚙️ Technology Stack")

    st.markdown("""
    - Python
    - CrewAI
    - OpenAI GPT-4o-mini
    - Serper API
    - Streamlit
    """)

    st.divider()

    st.info("Social Eagle - Gen AI Architect Program")

# User query input
user_query = st.text_area(
    "Enter your customer support query",
    placeholder="Example: How do I reset my password?",
    height=120
)

# Initialize session state
if "support_result" not in st.session_state:
    st.session_state.support_result = None

# Execute crew
if st.button(
    "🚀 Generate Support Answers",
    type="primary",
    use_container_width=True
):

    if not user_query.strip():

        st.warning("Please enter a customer support query.")

    else:

        st.session_state.support_result = None

        try:

            with st.spinner(
                "Three AI agents are processing your query. "
                "Please wait..."
            ):

                result = run_support_crew(user_query)

                st.session_state.support_result = result

        except Exception as e:

            st.error(f"Execution failed: {e}")

# Display results
if st.session_state.support_result is not None:

    result = st.session_state.support_result

    st.success("All three agent tasks completed!")

    st.divider()

    answer_col1, answer_col2 = st.columns(2)

    # Assistant answer
    with answer_col1:

        st.subheader("🤖 Assistant Answer")

        st.caption("Knowledge-Based Response")

        st.markdown(result["assistant_answer"])

    # Web search answer
    with answer_col2:

        st.subheader("🌐 Web Search Answer")

        st.caption("Web-Based Response")

        st.markdown(result["web_search_answer"])

    st.divider()

    # Entry Agent result
    st.subheader("📁 Entry Agent - Support Record")

    with st.expander("View Entry Agent Output"):

        st.write(result["entry_result"])


    # Verify and download the saved support record
    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "answers.txt"
    )

    if os.path.isfile(file_path):

        with open(file_path, "rb") as file:
            file_content = file.read()

        st.success(
            "Support record saved to answers.txt"
        )

        st.download_button(
            label="📥 Download Support Record",
            data=file_content,
            file_name="answers.txt",
            mime="text/plain",
            use_container_width=True
        )

    else:

        st.warning("Support record file was not found.")

# Footer
st.divider()

st.caption(
    "Social Eagle | Gen AI Architect Program | "
    "Weekly Buildathon - Multi-Agent Customer Support"
)
