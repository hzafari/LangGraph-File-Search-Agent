# LangGraph File Search Agent

A lightweight **AI Agent built with LangGraph** that searches local files, reads relevant documents, and generates answers using an LLM.

This project demonstrates how to build a **tool-using AI agent pipeline** using:

- **LangGraph** for agent orchestration
- **Custom tools** for file operations
- **Local document retrieval**
- **LLM reasoning**

It is designed as a **learning and portfolio project** to demonstrate how modern AI agents work internally.

---

# Features

- Keyword-based **file search**
- **File reader tool**
- Optional **LLM summarization**
- **LangGraph agent workflow**
- Modular **tool architecture**
- Built-in **debug tracing**

---

# How the Agent Works

The agent follows a simple **three-step pipeline**:

```
User Question
      │
      ▼
Search Node
Find relevant files
      │
      ▼
Read Node
Extract file contents
      │
      ▼
LLM Node
Generate final answer
```

LangGraph manages the **state flow between nodes**.

---

# Agent Graph

```
           +-------------+
           |   Question  |
           +-------------+
                  |
                  v
           +--------------+
           |  search_node |
           +--------------+
                  |
                  v
           +--------------+
           |   read_node  |
           +--------------+
                  |
                  v
           +--------------+
           |    llm_node  |
           +--------------+
                  |
                  v
                Answer
```

---

# Project Structure

```
LangGraph_agent_fileSearch/

main.py
agent_graph.py
tools.py
fileSearch.py
fileReader.py

docs/
    invitation.txt
    meeting_notes.txt
    Report.txt
```

---

# File Descriptions

| File | Purpose |
|-----|--------|
| `main.py` | Entry point to run the agent |
| `agent_graph.py` | LangGraph workflow definition |
| `tools.py` | Tool registry |
| `fileSearch.py` | Keyword-based document search |
| `fileReader.py` | Reads file contents |
| `docs/` | Sample documents used by the agent |

---

# Installation

## Clone the repository

## Install dependencies

## Running the Agent

Start the program:

```bash
python main.py
```

Example:

```
LangGraph File Agent Ready

Ask: who are invited?
```

Example output:

```
Answer:
John, Sarah, and Alex are invited to the meeting.
```

---

# Tools

The agent uses **custom tools**.

## File Search Tool

Finds relevant files using keyword expansion.

Example:

```
Query: invited

Expanded keywords:
invite, invited, invitation, guest

Matching files:
invitation.txt
meeting_notes.txt
```

---

## File Reader Tool

Reads document content from the `docs` directory.

Example:

```
File: invitation.txt

Content:
You are invited to the annual meeting.
```

---


# Key Concepts Demonstrated

This project demonstrates several **AI engineering concepts**:

- Agent design
- Tool integration
- Retrieval pipelines
- LangGraph workflows
- Debugging agent state
- Modular architecture

---

# Possible Improvements

Future enhancements could include:

- Vector search (FAISS or Chroma)
- Document embeddings
- Multi-document reasoning
- Memory support
- Streaming responses
- Web search integration
- Simple UI (Streamlit or React)
- LangSmith tracing

---

# Technologies Used

| Technology | Purpose |
|--------|--------|
| Python | Core programming language |
| LangGraph | Agent workflow engine |
| LangChain (optional) | LLM integration |
| Ollama (optional) | Local LLM inference |

---

# Learning Goals

This project was created to explore:

- How **AI agents use tools**
- How **LangGraph orchestrates workflows**
- How to design **modular AI systems**

---


# 👤 Author

**Hasan Zafari**
