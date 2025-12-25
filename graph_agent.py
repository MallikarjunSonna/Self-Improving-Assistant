from typing import Dict
from langgraph.graph import StateGraph, END
from tools import search_tool, answer_tool
from evaluator import evaluate
from memory import MistakeMemory

memory = MistakeMemory()

State = Dict[str, any]


def planner(state: State):
    if state["run"] == 1:
        state["final_answer"] = "Answer without research."
        state["answered_early"] = True
    return state


def tool_node(state: State):
    if state["final_answer"] is None:
        state["search_output"] = search_tool(state["query"])
        state["tool_used"] = True

        if memory.frequent("SKIPPED_REQUIRED_TOOL") or memory.frequent("IGNORED_TOOL_OUTPUT"):
            state["final_answer"] = answer_tool(state["search_output"])
            state["used_tool_output"] = True
        else:
            state["final_answer"] = "Answered without using research properly."
    return state



def evaluation(state: State):
    success, mistakes = evaluate(state)
    state["mistakes"] = mistakes

    for m in mistakes:
        memory.record(m)

    print(f"\nRun {state['run']} Evaluation")
    print(" → Answer:", state["final_answer"])
    print(" → Mistakes:", mistakes)
    print(" → Memory:", memory.get())

    return state


# Graph Definition
graph = StateGraph(State)
graph.add_node("PLAN", planner)
graph.add_node("TOOL", tool_node)
graph.add_node("EVAL", evaluation)

graph.set_entry_point("PLAN")
graph.add_edge("PLAN", "TOOL")
graph.add_edge("TOOL", "EVAL")
graph.add_edge("EVAL", END)

workflow = graph.compile()


def init_state(query, run_no):
    return {
        "query": query,
        "run": run_no,
        "tool_used": False,
        "answered_early": False,
        "used_tool_output": False,
        "search_output": None,
        "final_answer": None,
        "mistakes": []
    }
