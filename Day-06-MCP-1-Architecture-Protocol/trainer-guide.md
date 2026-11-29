# Day 6 Trainer Guide - MCP 1: Architecture, Protocol and Capability Model

## Audience note
Mixed room: technical and non-technical. Teach the **idea and the analogy first** (office manager, phone line, supplier), then run the tiny demo. Never open with code or message formats. The technical notes in the notebooks are optional reading; do not present them unless someone asks. MCP is brand new in L3, so assume nobody knows it.

## Outcome
Everyone can say, in plain words, what MCP is for and name the three roles, the three kinds of offering, the three phases of a conversation and what a session remembers. They can apply the four-question test to a tool. Technical learners can also read the raw messages and predict a counter.

## What went wrong in L2 (say this early, 5 minutes)
In L2 every tool was a plain function inside the agent's file. That works for one agent. But if five agents need `lookup_balance`, there are five copies to fix and secure, the agent only knows its tools by reading its own code, and a tool call is invisible. Today is the "share it, discover it, inspect it" layer. Do not re-teach L2 tools.

## The SupportDesk thread
Before: `lookup_balance` and `freeze_card` are plain functions, made reliable on Day 5. Today: they live behind `server.py` (`FastMCP("bank")`), together with the resource `policy://documents` (P1-P4) and the prompt `reply_prompt`. Notebook 1 shows the host's trusted list (`HOST_TRUSTED_SERVERS`). Becomes in Day 19: the same `server.py` names and `agent.py::call_mcp`, which opens a fresh session per call (notebook 4 shows why that matters). The pretend card company of Day 5 is replaced by this server.

## Files
- `slides.pptx` - interactive deck (section tabs, Agenda button, predict/reveal). Use Slide Show mode so links work.
- `01-who-is-who.ipynb`, `02-tools-resources-prompts.ipynb`, `03-conversation-lifecycle.ipynb`, `04-transports-and-sessions.ipynb`, `05-mcp-or-direct-tool.ipynb` - one concept each, 10-15 min
- `server.py` - the bank MCP server the notebooks launch (do not edit during class except the optional `branch_hours` exercise)
- `README.md` - handout (includes the Concept Corner)
- Quiz: `quizzes/Day-06-quiz.csv`

## Setup (cmd)
```cmd
uv sync
code Day-06-MCP-1-Architecture-Protocol
```
- Choose the project's `.venv` as the notebook kernel (Jupyter extension).
- **Working directory matters:** notebooks 1 to 4 find `server.py` through the current folder. Open the Day 6 folder in VS Code (as above) so the notebook runs from there. If a notebook says it cannot find `server.py`, that is the cause.
- Every notebook begins with a "connect to the AI model" cell using Ollama (`gpt-oss:120b-cloud`). If it prints "not reachable", run `ollama signin` in a terminal and restart the notebook. Check this with the whole room in the first 5 minutes.
- Notebooks 1 to 4 start the server in the background, so each takes a few seconds per connection (more on a slow laptop). If something looks stuck, wait about 30 seconds before restarting the kernel.
- `print` output of the server itself is hidden on purpose to keep the notebooks tidy.

## 120-Minute Flow
| Minutes | What | How |
| --- | --- | --- |
| 0-10 | Journey slide, L2 problem | Ask: "Five agents need the same balance lookup. What would you do?" Then show the L2 vs L3 slide. |
| 10-25 | Concept 1: Who is who | Slide, office-manager analogy, then `01-who-is-who.ipynb`. Do the "weather" prediction (refused). |
| 25-45 | Concept 2: Tools, resources, prompts | Do / read / template, then `02-tools-resources-prompts.ipynb`. Ask who chooses each. |
| 45-65 | Concept 3: The conversation | Hello, work, hang up; request versus notification; `03-conversation-lifecycle.ipynb`. |
| 65-75 | Concept 4: Line and call memory | Intercom versus public number, then `04-transports-and-sessions.ipynb`. Predict the three counters. |
| 75-80 | Break | |
| 80-95 | Concept 5: MCP or direct? | Four questions, then `05-mcp-or-direct-tool.ipynb`. Predict the `send_sms` verdict. |
| 95-105 | Assignment | Capability table and the half-page trace of one tool call. |
| 105-115 | Concept Corner | Gateway or catalogue, Claude as an MCP host (concept only). |
| 115-120 | Exit check | Quiz slide: answer out loud first. |

## Walkthrough Questions (ask in plain words)
1. In our office picture, who is the host, the client and the server? Who decides which suppliers are trusted?
2. Why is it better that the agent *asks* the server what it can do, instead of knowing it in advance?
3. Tool, resource, prompt: which one does the AI model choose, which does the application choose?
4. Why does the server refuse any request before the hello?
5. What is the difference between a request and a notification? Which message in our call gets no reply?
6. If a server counts calls in its own memory, why does a fresh session per call always see "1"? Where should something important be remembered instead?
7. Name one tool that should be MCP and one that should stay a plain function. Which of the four questions decided it?
8. Concept Corner: what is the managed-cloud cousin of our server with a wall? Who stays in control of which servers are trusted in Claude's world?

## Common Mistakes
- Treating MCP as always better. It adds a process and a delay; tiny private helpers should stay plain functions (notebook 5, and `send_sms` is a deliberate borderline case: 2 of 4 votes direct, and a team may still choose MCP).
- Confusing the three offerings: a **resource** is data the application fetches, not something the model "calls".
- Storing something important in a server session. A new session forgets it (notebook 4: `['1','1','1']`). Keep it in the agent's saved state (Day 2).
- Printing to the output of a stdio server: that channel carries the protocol and the connection breaks.
- Expecting the same version number everywhere: client and server *agree* on a protocol version during the hello.
- Forgetting the working directory, so `server.py` is not found.

## Verified status
All five notebooks were executed end to end with a stand-in for the Ollama model. The server connections, counters, raw messages and verdicts are real; the sentences written by the model are the only part **not** exercised against real Ollama. Run all five once with real Ollama before class. On a slow or busy laptop, notebooks 2 to 4 can take 1 to 2 minutes in total because each starts the server; this is normal. The Concept Corner statements about managed clouds and Claude are concept-level; check product names against current vendor docs before delivery.
