# Day 8 Trainer Guide - MCP 3: LangGraph Integration, Security and Production Patterns

## Audience note
Mixed room: technical and non-technical. Teach the **idea and the analogy first** (front desk, badge, key cabinet, letter from a stranger, visitor log), then run the tiny demo. Never open with code. Technical notes in the notebooks are optional reading; do not present them unless someone asks. Words to explain on first use: *session*, *token*, *role*, *prompt injection*.

## Outcome
Everyone can say, in plain words, how SupportDesk uses the tool server safely: it asks what is on offer, checks who is asking, checks what they may do, does not trust what comes back, cuts off a hanging tool, and writes everything down. Technical learners can also change the settings (roles, timeout, new tool) and predict the result.

## What went wrong in L2 (say this early, 5 minutes)
In L2 the tools were plain functions inside the agent. There was no gate: any request could use any tool, whatever a tool returned went straight to the model, a frozen tool froze the request, and nobody could say afterwards who did what. Day 6 and 7 gave us a proper tool server; today is the "make it safe to connect" layer. Do not re-teach MCP basics (Day 6), server building (Day 7) or retries (Day 5).

## The SupportDesk thread
Today builds the secured client whose names carry into Day 19: `ROLE_TOOLS` / `TOOL_POLICY` in `agent.py::check_policy`, `run_tool` + `call_mcp`, the `INJECTION` regex, `guard_output` / `redact`, `agent.py::audit`. Mention only if asked: tokens are a teaching device, Day 19 gets `user` and `team` from the `/ask` API; Day 19 opens a fresh session per call while the notebooks keep one open; Day 18 adds the keyed `user_hash` to the audit line.

## Files
- `slides.pptx` - interactive deck (section tabs, Agenda button, predict/reveal). Use Slide Show mode so links work.
- `01-plug-in-the-tool-server.ipynb` ... `07-secured-supportdesk-client.ipynb` - one concept each, ~10-20 min
- `server.py` - the bank tool server the notebooks start (`lookup_balance`, `freeze_card`, `monthly_report`; `cust-3` has the injected note)
- `README.md` - handout (includes the Concept Corner)
- Quiz: `quizzes/Day-08-quiz.csv`

## Setup (cmd)
```cmd
uv sync
code Day-08-MCP-3-LangGraph-Integration-Security
```
- Choose the project's `.venv` as the notebook kernel (Jupyter extension).
- **Open the day's folder in VS Code**: the notebooks start `server.py` using the kernel's working directory, which must be this folder (VS Code's default for a notebook).
- Every notebook begins with a "connect to the AI model" cell using Ollama (`gpt-oss:120b-cloud`). If it prints "not reachable", run `ollama signin` in a terminal and restart the notebook. Check this with the whole room in the first 5 minutes.
- The server's own log lines are hidden on purpose (a notebook has no real error stream).
- Notebooks 6 and 7 create and delete a file `audit_day08.jsonl` in this folder; if a run is interrupted, delete it by hand.
- Each notebook takes 30 to 70 seconds the first time (starting the server dominates); notebooks 5 and 7 also wait out a 1-second timeout on purpose.

## 120-Minute Flow
| Minutes | What | How |
| --- | --- | --- |
| 0-10 | Journey slide, L2 problem | Ask: "If an agent can use every tool a server offers, what could go wrong?" Then the L2 vs L3 slide. |
| 10-20 | Concept 1: Plug in | Hotel front desk analogy, then `01-plug-in-the-tool-server.ipynb`. Point out the card number in the tool answer: "remember this". |
| 20-30 | Concept 2: Who are you? | Badge analogy, then `02-authentication.ipynb`. Do the empty-token prediction. |
| 30-45 | Concept 3: What may you do? | Key cabinet analogy and the table, then `03-authorization.ipynb`. Stress "the server was reached only twice". |
| 45-60 | Concept 4: Untrusted output | Letter-from-a-stranger story, then `04-untrusted-tool-output.ipynb`. Compare the raw line with what the model may see. |
| 60-70 | Concept 5: Safe failure | Day 5 idea on the tool connection, then `05-timeouts-and-safe-failure.ipynb`. |
| 70-75 | Concept 6: Audit | Visitor log, then `06-audit-trail.ipynb` (find the refused request). |
| 75-80 | Break | |
| 80-100 | Put it together | `07-secured-supportdesk-client.ipynb`: predict each of the eight outcomes, then run. Show the audit trail and the MCP vs direct timing. |
| 100-110 | Assignment | A fourth tool for one role only; evidence from the audit lines. |
| 110-115 | Concept Corner | Gateway, roles, secret store, approval prompts, audit log (concept only). |
| 115-120 | Exit check | Quiz slide: answer out loud first. |

## Walkthrough Questions (ask in plain words)
1. Why does the agent ask the server for its tool list every time instead of remembering it?
2. What is the difference between "who are you?" and "what may you do?"
3. Why is a denied request never allowed to reach the server? What did the counter in notebook 3 show?
4. Raj is a supervisor, yet his first `freeze_card` is denied. Why? What changed on the second try?
5. `cust-3` wrote an instruction into their own profile. Why must the model never see it as an order?
6. What does the customer see when the tool hangs, and why is the raw error not shown?
7. Why do refused and failed requests belong in the audit log too?
8. Concept Corner: what is the managed cousin of our `ROLE_TOOLS`? Of `needs_human`?

## Common Mistakes
- Confusing authentication with authorization (a valid badge is not permission to do everything).
- Letting the model decide what is allowed; the guard is code outside the model.
- Giving every role every tool "to be safe"; default deny means a tool is off until it is listed.
- Showing tool output to the model before cleaning it; hide the card number and withhold suspicious text first.
- Believing a keyword check stops prompt injection; it is one layer (Day 13 adds more).
- Logging the token or full personal data in the audit line.
- Over stdio there is no network login: the server trusts the program that started it, so the host's check is the only gate. A remote server also checks a token.
- Timing numbers: MCP vs direct differ run to run; the point is the gap, not the digits.

## Verified status
All seven notebooks were executed end to end against the real `server.py` with a stand-in for the Ollama model. **Not verified:** the model-written sentences with real Ollama (`gpt-oss:120b-cloud`) and running inside the VS Code Jupyter UI. Run them once with real Ollama before class. The quiz and deck were checked for format only.
