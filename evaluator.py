def evaluate(state):
    mistakes = []

    if not state["tool_used"]:
        mistakes.append("SKIPPED_REQUIRED_TOOL")

    if state["answered_early"]:
        mistakes.append("ANSWERED_BEFORE_RESEARCH")

    if state["tool_used"] and not state["used_tool_output"]:
        mistakes.append("IGNORED_TOOL_OUTPUT")

    return len(mistakes) == 0, mistakes
