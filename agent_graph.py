from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from tools import TOOLS

# -------------------------
# STATE - Keys must match what nodes return!
# -------------------------
class AgentState(TypedDict):
    question: str
    search_results: List[str]  # Changed name to be consistent
    file_contents: dict        # Changed to dict to store {filename: text}
    answer: str

# -------------------------
# NODE 1 — SEARCH
# -------------------------
def search_node(state: AgentState):
    print("\n--- [NODE: SEARCH] ---")
    query = state["question"]
    
    # Run the tool
    raw_result = TOOLS["file_search"].run(query)
    
    # Fix: Extract the list from the dictionary returned by your tool
    # Your tool returns: {'files': ['a.txt', 'b.txt']}
    file_list = raw_result.get('files', []) if isinstance(raw_result, dict) else []
    
    print(f"Found files: {file_list}")
    
    # RETURN KEY MUST MATCH AgentState
    return {"search_results": file_list}

# -------------------------
# NODE 2 — READ FILE
# -------------------------
def read_node(state: AgentState):
    print("\n--- [NODE: READ] ---")
    files = state.get("search_results", [])
    
    contents = {}
    for f in files:
        print(f"Reading: {f}")
        content = TOOLS["file_reader"].run(f)
        contents[f] = content
    
    return {"file_contents": contents}

# -------------------------
# NODE 3 — ANSWER (Simple Logic for now)
# -------------------------

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

# Initialize the LLM (Mistral or Llama3 work great for this)
llm = ChatOllama(model="llama3", temperature=0)

def answer_node(state: AgentState):
    print("\n--- [NODE: GENERATING CLEAN ANSWER] ---")
    
    question = state["question"]
    # Combine the contents of all files into one context block

    # context = state.get("knowledge_base", [])
    # if not context:
    #     context_str = "No relevant documents found."
    # else:
    #     context_str = "\n".join(context)

    context = ""
    for filename, text in state.get("file_contents", {}).items():
        #print(f"******************* {filename} ::: {text} ***************")
        context += f"Source ({filename}):\n{text}\n\n"

    # 1. THE PROMPT
    prompt = ChatPromptTemplate.from_template("""
    You are a helpful assistant. Use the provided context to answer the user's question accurately.
    
    CONTEXT:
    {context}
    
    USER QUESTION:
    {question}
    
    INSTRUCTIONS:
    - Provide a clean, concise summary.
    - If the context mentions names (like invited guests), list them clearly.
    - If no answer is found in the context, say "I'm sorry, I couldn't find that information in the files."
    - DO NOT mention the filenames unless it's necessary for clarity.
    """)

    # 2. THE CHAIN
    chain = prompt | llm

    # 3. THE EXECUTION
    response = chain.invoke({"context": context, "question": question})
    
    return {"answer": response.content}

# -------------------------
# GRAPH BUILD
# -------------------------
builder = StateGraph(AgentState)

builder.add_node("search", search_node)
builder.add_node("read", read_node)
builder.add_node("answer", answer_node)

builder.set_entry_point("search")
builder.add_edge("search", "read")
builder.add_edge("read", "answer")
builder.add_edge("answer", END)

graph = builder.compile()

# Test it
# result = graph.invoke({"question": "invite", "search_results": [], "file_contents": {}, "answer": ""})
# print(result["answer"])