from agent_graph import graph

print("LangGraph File Agent Ready\n")

while True:

    q = input("Ask: ")

    if q.lower() == "exit":
        break

    result = graph.invoke({
        "question": q,
        "search_results": None,
        "file_content": None,
        "answer": None
    })

    print("\nANSWER:\n")
    print(result["answer"])
    print("\n")