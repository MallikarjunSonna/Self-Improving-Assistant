from graph_agent import workflow, init_state

question = "What is LangGraph?"

for i in range(1, 5):
    print("\n" + "=" * 40)
    print(f"🚀 RUN {i} START")
    print("=" * 40)

    state = init_state(question, i)
    workflow.invoke(state)
