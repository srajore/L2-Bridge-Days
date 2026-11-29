# Day 7 Trainer Guide - MCP 2: Build an MCP Server

## Audience note
Mixed room: technical and non-technical. Teach the **idea and the analogy first** (menu, doorman, tidy table, polite "no", pre-flight checklist), then run the tiny demo. Never open with code. Technical notes in the notebooks are optional reading; do not present them unless someone asks. The optional code slide is for a technical room only.

## Outcome
Everyone can say, in plain words, what makes a server trustworthy: it publishes a menu and a contract, checks every request at the door, answers in a tidy shape, says "no" helpfully and safely, and is proven by a test table with a score. Technical learners can also read `server.py`, predict which request is refused, and add rows to the table.

## What went wrong in L2 (say this early, 5 minutes)
In L2 a tool was just a function. Nothing published what it accepted, so it tried to run whatever the model sent, including wrong ids and attack strings. Answers were loose sentences, errors were crashes with internal details, and a tool was tried once by hand, so a later change could break it silently. Today is the "make the server trustworthy" layer. Do not re-teach Day 6 (host, client, server, discovery).

## The SupportDesk thread
Today the Day 6 bank server gets contracts. `lookup_balance`, `freeze_card`, `USER_ID`, `check_user` and the card number in the balance text are exactly what Day 19 `server.py` has. `recent_transactions` (the extra capability), the `Literal` reason and the `policy://documents/{doc_id}` template are Day 7 extras; Day 19's `call_mcp(tool, {"user_id": ...})` still works against them. Mention the card number is returned on purpose: the agent must redact it later (Days 8, 13, 19).

## Files
- `slides.pptx` - interactive deck (section tabs, Agenda button, predict/reveal). Use Slide Show mode so links work.
- `01-menu-and-contract.ipynb`, `02-input-validation.ipynb`, `03-structured-output.ipynb`, `04-error-handling.ipynb`, `05-test-table.ipynb` - one concept each, ~10-20 min
- `server.py` - the SupportDesk bank server (three tools, two resources, one prompt); the notebooks start it themselves
- `README.md` - handout (includes the Concept Corner)
- Quiz: `quizzes/Day-07-quiz.csv`

## Setup (cmd)
```cmd
uv sync
code Day-07-MCP-2-Build-A-Server
```
Choose the project's `.venv` as the notebook kernel (Jupyter extension). Every notebook begins with a "connect to the AI model" cell using Ollama (`gpt-oss:120b-cloud`). If it prints "not reachable", run `ollama signin` in a terminal and restart the notebook. Check this with the whole room in the first 5 minutes. Each request starts a fresh copy of the server, so a notebook takes between 40 seconds and a few minutes depending on the machine; tell the room it is normal to wait a few seconds after a cell.

## 120-Minute Flow
| Minutes | What | How |
| --- | --- | --- |
| 0-10 | Journey slide, L2 problem | Ask: "What if the AI sends a strange customer id?" Collect answers, then show the L2 vs L3 slide. |
| 10-25 | Concept 1: Menu and contract | Slide with the three menu items, analogy (restaurant menu), then `01-menu-and-contract.ipynb`. Do the "which inputs?" prediction. |
| 25-45 | Concept 2: The doorman | Slide with the four checks, then `02-input-validation.ipynb`. Stress the customer sees a safe sentence, not the raw error. Do the count 5 vs 6 prediction. |
| 45-60 | Concept 3: A tidy answer | Sticky note vs table, then `03-structured-output.ipynb`. Code adds up, the model words it. |
| 60-75 | Concept 4: Saying "no" | Four kinds of "no" slide, then `04-error-handling.ipynb`. Raw for the log, safe for the customer. |
| 75-80 | Break | |
| 80-100 | Concept 5: Test table | `05-test-table.ipynb`: predict the typo score (14/15), then run. |
| 100-110 | Assignment | One more good row, two more bad rows; all must pass. Two sentences: why the server checks. |
| 110-115 | Concept Corner | API contracts, gateways, tool schemas, error-marked results (concept only). |
| 115-120 | Exit check | Quiz slide: answer out loud first. |

## Walkthrough Questions (ask in plain words)
1. If the AI model sends the id `cust-1; DROP TABLE`, who stops it, and where?
2. Which three kinds of checks happen before the tool starts, and which one happens inside it?
3. Why must the server check, even when the agent already checks? (Another client could bypass the agent.)
4. Why is a table better than a sentence when you want to add up spending?
5. What should an error message shown to a customer never contain? Where does the raw message go instead?
6. Why does a test table exist? What happens to the score when a tool is renamed by mistake?
7. Concept Corner: what are the managed-cloud cousins of our contract and our test table?
8. Concept Corner: when a tool fails, what does the model get back, and why is the failure marked?

## Common Mistakes
- Validating only in the prompt ("please send valid ids"). The model can ignore it.
- Showing the raw error to the customer. Notebook 2 and 4 show the safe sentence next to the raw one.
- Believing every check runs before the function: schema checks (type, limit, list) do; the `user_id` pattern is a business rule inside `check_user`.
- The notebook 4 classifier reads the error wording (for example "Unknown tool", "validation error"). Wording comes from the libraries and can change; mention it only if someone asks.
- Forgetting the template `{doc_id}` name must match the function parameter name.
- Using `print()` in a stdio server: it corrupts the protocol. Server logs go to stderr (the notebooks hide them).
- Expecting a traceback on the client for tools: failures come back as an error-flagged reply. Resource and prompt failures do raise an error on the client; the test table catches it.

## Exit Check
Given a new tool `unfreeze_card(user_id)`, list its three validation rules and one invalid test (this is also the optional stretch).

## Verified status
- All five notebooks were executed end to end (Windows, Python 3.13, `mcp` 1). Results: notebook 5 scores 14/14, 14/15 with the simulated typo, and 17/17 with the assignment rows. Counts in the notebooks (550 and 150 INR spent, count 5 accepted and 6 refused) match the real output.
- **Real Ollama is untested.** The runs used a stand-in for the model, so the only unverified part is the model-written sentence on the happy path. Run each notebook once with real Ollama before class.
- Not run: `mcp dev` (the MCP Inspector, needs Node.js), other clients, concurrency, authentication. `BALANCES` and `HISTORY` are in memory and reset on every start.
- The first valid reply contains a full card number on purpose; the notebooks keep it out of the customer sentence.
