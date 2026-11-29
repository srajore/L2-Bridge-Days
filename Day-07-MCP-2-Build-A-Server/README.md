# Day 7 — MCP 2: Build an MCP Server

> **In one sentence:** today we make the bank's server safe to depend on: it publishes a clear menu, checks every request at the door, answers in a tidy shape, says "no" helpfully, and proves all of it with a test table.

## What You'll Learn
- Read a server's **menu** (tools, resources, prompts) and the **contract** each tool publishes.
- Check every request at the door (**input validation**): type, limit, fixed list, business rule.
- Return answers in a fixed shape (**structured output**) so code can rely on them.
- Say "no" helpfully and safely (**error handling**): four kinds of "no", and a safe message for the customer.
- Replay good and bad requests after every change (**a test table**) and read the score.

Builds on Day 6 (who is who, how a server is discovered), which is not repeated.

## What Went Wrong in L2, and What We Do Today
| In L2 | Today (L3) |
| --- | --- |
| A tool was a function that accepted anything | A tool has a published contract: types and limits |
| Only actions | Actions, readable resources and reusable prompts |
| Bad data (a wrong id, an attack string) reached the business logic | Bad data is stopped at the server's door |
| Answers were loose sentences, so sums could be guessed wrong | Answers have a fixed shape; code does the maths |
| A failure was a crash with technical details | Failures are classified; customers see a safe sentence |
| Tried once by hand; later breakage went unnoticed | A test table is replayed every time and gives a score |

**Production risk removed:** a tool that trusts whatever the model sends. Models produce malformed or hostile input; checking at the server stops it before it touches business logic. A server without a test table breaks silently when someone changes a rule.

## Your Journey
- **Yesterday (Day 6):** we learned who is who in MCP (host, client, server) and how a server is discovered.
- **Today:** we build the server side properly, so it can be trusted.
- **Tomorrow (Day 8):** the LangGraph agent connects to this server with sign-in, permissions and an audit trail.

## SupportDesk so far
- **Before today:** the Day 6 bank server (`lookup_balance`, `freeze_card`, `policy://documents`, `reply_prompt`) that validated nothing.
- **Added today:** validation and contracts in `server.py` (`USER_ID` pattern + `check_user`, `Literal` freeze reason, a structured `Statement` from the extra tool `recent_transactions`, template `policy://documents/{doc_id}`) and a 14-row test table (see `05-test-table.ipynb`).
- **Becomes in Day 19:** `Day-19-Capstone-Production-Build/server.py` keeps `USER_ID`, `check_user`, `lookup_balance` (with the card number the agent must redact) and `freeze_card`; the optional `reason` of `freeze_card` and `recent_transactions` are Day 7 only, and Day 19's calls (`{"user_id": ...}`) stay valid.

## The Notebooks (one small notebook per concept)
Each notebook has the same shape: the idea in plain words, what went wrong in L2, a tiny working LangGraph demo that talks to the real `server.py`, a predict-then-run exercise, and a "Remember" box. Doing them in order tells the story.

| # | Notebook | The idea | Time |
| --- | --- | --- | --- |
| 1 | `01-menu-and-contract.ipynb` | A server publishes a menu; every tool has a contract | 10 min |
| 2 | `02-input-validation.ipynb` | The doorman: type, limit, fixed list, business rule | 15 min |
| 3 | `03-structured-output.ipynb` | A tidy answer: code does the maths, the model does the words | 10 min |
| 4 | `04-error-handling.ipynb` | Four kinds of "no"; raw message for the log, safe message for the customer | 15 min |
| 5 | `05-test-table.ipynb` | Everything together; the 14-row test table; assignment; Concept Corner | 20 min |

`server.py` stays in this folder; each notebook starts it for you and shuts it down afterwards.

**Setup:** every notebook starts with a "connect to the AI model" cell (Ollama, model `gpt-oss:120b-cloud`). If it says the model is not reachable, run `ollama signin` in a terminal and restart the notebook.

## Key Concepts (plain words)
**One idea first: a trustworthy server is clear about what it offers, strict about what it accepts, and tidy about what it returns.** *Like a good restaurant: a printed menu, a doorman, a neat bill.*

- **Menu:** three kinds of items. A **tool** is an *action* the model picks (`lookup_balance`, `freeze_card`, `recent_transactions`). A **resource** is something to *read* (`policy://documents`, the bank rules P1-P4; a **template** has a blank to fill in: `policy://documents/{doc_id}`). A **prompt** is a *reusable message template* (`reply_prompt`).
- **Contract:** the exact inputs a tool needs, with types and limits. It is built automatically from how the code is written, and published so the caller can read it first. *The "steak: rare, medium or well done" on the menu.*
- **Input validation:** four checks at the door. *Type* (`count` is a whole number), *limit* (`count` is 1 to 5), *fixed list* (`reason` is `lost`, `stolen` or `fraud`), *business rule* (`user_id` must look like `cust-123`). Schema checks run before the tool starts; the business rule is checked inside by `check_user`. *A doorman checking the guest list.*
- **Why the server checks, not only the agent:** another client of the same server could bypass the agent.
- **Structured output:** a fixed shape with named fields (`recent_transactions` returns a `Statement`: a user id and a list of transactions with `date` and `amount_inr`), published in advance. *A table instead of a sticky note.*
- **Four kinds of "no":** *wrong shape* (a schema error), *business rule* (no history for `cust-9`), *unknown name* (no such tool), *missing item* (policy `P9` does not exist). Tools report an error as a normal reply with an error flag; resources and prompts raise a protocol error. *A shop assistant who says "we do not stock that", not "ERROR 0x7F".*
- **Safe messages:** helpful to the caller, silent about internals (no stack traces, paths or secrets). Raw message to the log; safe sentence to the customer.
- **Test table:** a list of requests, each marked "should work" or "should be refused", replayed after every change, with a score such as 14/14. *A pre-flight checklist.*

## Concept Corner: the same ideas in other places
*Concept only. Nothing here changes today's lab; it shows that the vocabulary is shared across the industry.*

**The idea.** A service others depend on publishes a clear description of what it accepts and returns, rejects what does not match, reports failures in a predictable way, and is tested on every change.

**In a managed cloud.** Services publish an **API contract** (a description of every request and reply, often called an OpenAPI or schema document). Gateways in front of the service **reject requests that do not match the contract**, and teams run **contract tests** on every release, which is our test table at larger scale.

**In Claude's world.** MCP is an open standard, started by Anthropic, for connecting models to tools. When Claude uses a tool, each tool is described to the model by a **name, a description and a JSON schema for its inputs**, the same contract we built today. Tool arguments chosen by the model are **untrusted**, so the server must validate them. When a tool fails, the result is passed back to the model marked as an **error**, so the model can adjust, the same idea as our error flag.

**How we do it locally.** Same ideas, no cloud account needed:

| Today's idea | Today's name | Managed / Claude name (concept only) |
| --- | --- | --- |
| Menu and contract | `tools/list`, input schema | API contract, tool schema |
| Doorman | `check_user`, `Field`, `Literal` | request validation, gateway checks |
| Tidy answer | `Statement` | structured output, response schema |
| Error flag | `isError` | tool result marked as an error |
| Test table | `TESTS` in notebook 5 | contract tests, release checks |

## Lab Steps
Open each notebook in VS Code (Jupyter extension), choose the project's `.venv` as the kernel, and run the cells from top to bottom with Shift + Enter.
```cmd
uv sync
code Day-07-MCP-2-Build-A-Server
```
1. Run notebooks 1 to 4. In each, answer the **Your turn** question *before* running the cell.
2. In notebook 5, run the 14-row table, then the "typo" run (14/15), and say why the score dropped.
3. Add your own rows (the assignment below).
4. Optional stretch (edit `server.py`): change the `count` limit of `recent_transactions` to 1-3 and add a test for 4; or add a tool `unfreeze_card` with its own validation and two tests (decide first: should it need a human, like `freeze_card`?).

## Assignment (server with 2-3 capabilities, test valid and invalid requests)
In `05-test-table.ipynb`, add one more valid and two more invalid rows to `TESTS` and show all pass. Then explain in two sentences why validation lives on the server, not only in the agent (hint: Day 8's `check_policy` can be bypassed by another client of the same server).

## Production Checklist
- Every tool has constrained, typed inputs, and the published input contract was read and reviewed.
- Outputs are structured models (an output contract exists), not free text.
- Business rules (`USER_ID`, history exists) are enforced in the server, not by trusting the model, and each rule has an invalid test.
- Error messages help the caller but leak no internals (no stack traces, paths, secrets) in what the customer sees.
- Every tool, resource and prompt has at least one valid and one invalid test in a table that runs before release, with a score (e.g. 14/14).

> Note for the lab: the balance text contains a full card number on purpose. The server returns it; the agent must redact it (Day 8 `sanitize`, Day 13 `redact`, Day 19 `guard_output`).
