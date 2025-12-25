# Self-Improving Assistant

This project implements a simple AI assistant that learns from its own mistakes.
The goal is that the assistant should always perform research before giving the final answer.
If it fails at any step, the error is detected, recorded, and the assistant improves its behavior in the next runs.

---

## How It Works

The assistant is given the same question across multiple runs.
Each run follows this workflow:

1. Plan what needs to be done  
2. Use the research tool  
3. Generate the final answer  
4. Evaluate mistakes  
5. Adjust future behavior

---

## Tools Used

- search_tool(): Fetches basic information about the query  
- answer_tool(): Produces the final answer using the research output  

---

## Mistakes Tracked

- SKIPPED_REQUIRED_TOOL  
- ANSWERED_BEFORE_RESEARCH  
- IGNORED_TOOL_OUTPUT  

---

## Example Logs (Improvement Proof)

========================================  
🚀 RUN 1 START  
========================================  
→ Mistakes: ['SKIPPED_REQUIRED_TOOL', 'ANSWERED_BEFORE_RESEARCH']

========================================  
🚀 RUN 2 START  
========================================  
→ Mistakes: ['IGNORED_TOOL_OUTPUT']

========================================  
🚀 RUN 3 START  
========================================  
→ Mistakes: ['IGNORED_TOOL_OUTPUT']

========================================  
🚀 RUN 4 START  
========================================  
→ Mistakes: []

---

## Architecture Overview

Planner → Tool Use → Evaluation → Learning

---

## Conclusion

✔ Shows mistake reduction  
✔ Learns correct tool usage  
✔ Task requirements achieved  

---

Created by: **Mallikarjun Sonna**
