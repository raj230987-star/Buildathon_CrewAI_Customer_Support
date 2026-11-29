
# 🎧 Multi-Agent AI Customer Support System

## 📌 Project Overview

A multi-agent customer support application built using
CrewAI, OpenAI, Serper API and Streamlit.

The system uses three AI agents that execute sequentially
to provide knowledge-based and web-based answers to
customer queries and save the results into a text file.

Developed as part of the Social Eagle Gen AI Architect
Program - Weekly Buildathon.

## 🚀 Features

- Three specialized AI agents
- Sequential multi-agent execution using CrewAI
- Knowledge-based customer support answers
- Real-time web search using Serper API
- Web-based answers with source links
- Automatic support record generation
- Downloadable answers.txt file
- Interactive Streamlit dashboard
- Secure API key management using environment variables
- Error handling and session state management

## 🤖 Agent Architecture

| Agent | Responsibility | Tool |
|---|---|---|
| Assistant | Knowledge-based answer | OpenAI LLM |
| Web Search Assistant | Web-based answer | SerperDevTool |
| Entry Agent | Save query and both answers | FileWriterTool |

## 🔄 Workflow

User Query
    ↓
Agent 1 - Assistant
    ↓
Agent 2 - Web Search Assistant
    ↓
Agent 3 - Entry Agent
    ↓
Save answers.txt
    ↓
Display Both Answers in Streamlit
    ↓
Download Support Record

## 🛠️ Technology Stack

- Python
- CrewAI
- CrewAI Tools
- OpenAI GPT-4o-mini
- Serper API
- Streamlit
- Python-dotenv
- Git and GitHub

## 📂 Project Structure

```text
CrewAI_Customer_Support/
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── .env              # Local only
├── answers.txt       # Generated locally
└── venv/             # Local only
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/raj230987-star/Buildathon_CrewAI_Customer_Support.git
cd Buildathon_CrewAI_Customer_Support
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment (Windows CMD)

```cmd
venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API keys

Create a `.env` file in the project directory.

```env
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
```

Never commit actual API keys to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

Open the application at:

http://localhost:8501

## 🧪 Sample Customer Queries

- How do I reset my Gmail account password?
- How do I enable two-factor authentication?
- How do I troubleshoot Wi-Fi connectivity issues?
- How do I recover deleted files in Windows?
- How do I resolve printer connectivity issues?

## 📄 Output

The application displays:

1. Assistant knowledge-based answer
2. Web Search Assistant answer with source links
3. Entry Agent execution result
4. Downloadable support record

The generated answers.txt file contains:

- Date and time
- Customer query
- Assistant answer
- Web Search Assistant answer

The file stores the latest support query and answers.

## 🔐 Security

- API keys are loaded from environment variables.
- Sensitive files are excluded using .gitignore.
- Generated customer support records are not committed.

## 🎓 Learning Outcomes

- Multi-agent system development
- CrewAI sequential process implementation
- Agent task and context management
- External web search tool integration
- Automated file generation
- Streamlit application development
- Secure environment variable management
- GitHub project deployment workflow

## 👨‍💻 Author

Rajesh B

Social Eagle - Gen AI Architect Program

Weekly Buildathon - Multi-Agent Customer Support

## ⭐ Acknowledgement

Social Eagle - Gen AI Architect Program

Learn. Build. Operate.
