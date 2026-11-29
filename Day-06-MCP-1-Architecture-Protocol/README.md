# Day 6 — MCP 1: Architecture, Protocol and Capability Model

> **In one sentence:** today SupportDesk stops carrying its tools around inside its own code and learns to plug into a separate **tool server**, using a shared standard called **MCP**.

## What You'll Learn
- Name the three roles: **host**, **client** and **server**, and say who owns what.
- Tell apart the three things a server can offer: **tools** (do), **resources** (read) and **prompts** (templates).
- Follow a conversation between a client and a server: hello, work, hang up.
- Explain the two kinds of "line" (**stdio** and **Streamable HTTP**) and what a **session** remembers.
- Decide, with four questions, when MCP is worth using and when a plain function is better.

## What Went Wrong in L2, and What We Do Today
| In L2 | Today (L3) |
| --- | --- |
| Every tool was a plain Python function inside the agent's own file | Tools live in a **separate server** the agent connects to |
| Five agents needing `lookup_balance` meant five copies to fix and secure | **One server**, shared by many agents |
| The agent only knew its tools by reading its own code | The agent **asks the server what it offers**, at run time |
| A tool call was an invisible function call | A tool call is a small, readable **message** that can be logged and audited |
| "Everything is a function" | A written **decision** for each tool: MCP or direct, with a reason |

**Production risk removed:** every agent re-building (and re-securing) the same integrations. MCP gives tools a standard, discoverable contract, and puts a wall (a separate process) between your agent and the integration.

MCP is **new in L3**, so today teaches it from the ground up. Nothing here assumes you have seen it before.

## Your Journey
- **Yesterday (Day 5):** we taught SupportDesk to fail safely: time limits, polite retries, Plan B, crowd control.
- **Today:** the pretend card company becomes a real **tool server** (`server.py`) that SupportDesk discovers and talks to.
- **Tomorrow (Day 7):** we build our own server properly: inputs are checked, outputs have a clear shape, and errors are handled.

## SupportDesk so far
- **Before today:** one SupportDesk process whose `lookup_balance` / `freeze_card` are plain functions, made reliable on Day 5 (`run_tool` retry, timeout, `fallback`).
- **Added today:** the bank MCP server `server.py` (tools `lookup_balance` and `freeze_card`, resource `policy://documents` with P1-P4, prompt `reply_prompt`) and a host that trusts it and talks to it (`HOST_TRUSTED_SERVERS`, see `01-who-is-who.ipynb`).
- **Becomes in Day 19:** `Day-19.../server.py` (`FastMCP("bank")`, same tool names) and `agent.py::call_mcp`, which `run_tool` uses to reach it.

## The Notebooks (one small notebook per concept)
Each notebook has the same shape: the idea in plain words with an everyday picture, what went wrong in L2, a tiny working LangGraph demo, a predict-then-run exercise, and a "Remember" box. No notebook depends on another, but doing them in order tells the story.

| # | Notebook | The idea | Time |
| --- | --- | --- | --- |
| 1 | `01-who-is-who.ipynb` | Host (office manager), client (phone line), server (supplier); the host keeps a trusted list | 10 min |
| 2 | `02-tools-resources-prompts.ipynb` | Tool = do, resource = read, prompt = template | 15 min |
| 3 | `03-conversation-lifecycle.ipynb` | Hello, work, hang up; request versus notification (raw messages, no helper library) | 15 min |
| 4 | `04-transports-and-sessions.ipynb` | The kind of line, and a server's memory lasting one call | 10 min |
| 5 | `05-mcp-or-direct-tool.ipynb` | Four questions: MCP or a plain function? Concept Corner | 15 min |

**Setup:** every notebook starts with a "connect to the AI model" cell (Ollama, model `gpt-oss:120b-cloud`). If it says the model is not reachable, run `ollama signin` in a terminal and restart the notebook. Notebooks 1 to 4 start `server.py` themselves, so open them with the Day 6 folder as the working directory (VS Code does this by default).

## Key Concepts (plain words)
**One idea first: tools become a shared service with a standard way to talk to it.** *Like an office manager using outside suppliers instead of doing every job at one desk.*

- **Host:** the app you run (our SupportDesk agent). It owns the AI model and keeps a list of servers it trusts. *The office manager.*
- **Client:** a connector the host creates. One client talks to exactly one server. *A dedicated phone line to one supplier.*
- **Server:** a separate program that offers abilities. Ours is `server.py`, the bank. *The supplier.*
- **MCP (Model Context Protocol):** the agreed way of talking on that line, so any host can talk to any server.
- **Tool, resource, prompt:** a **tool** is an action the AI model chooses (`lookup_balance`). A **resource** is read-only data the application fetches (`policy://documents`, the policies P1-P4). A **prompt** is a reusable template (`reply_prompt`). *Teller who does things, rule book on the shelf, ready-made letter.*
- **Discovery:** the client asks the server what it offers (`list` calls) at run time, so new abilities appear without changing the agent.
- **The conversation:** (1) hello (`initialize`: versions and abilities are agreed, then the client says "initialized"), (2) work (list, then call), (3) hang up. A **request** has an id and gets a reply; a **notification** has no id and gets none. Nothing may happen before the hello.
- **Transport:** how messages physically travel. **stdio**: the host starts the server on the same computer, like an internal intercom. **Streamable HTTP**: a server elsewhere behind a web address, like a public phone number (security on Day 8). The messages are the same either way.
- **Session:** one connected call, hello to hang up. What the server remembers (the teaching tool `visit_count`) lasts only that long. A new call starts blank.
- **MCP or direct?** Ask four questions: shared by many agents? owned by another team? needs run-time discovery? needs a wall (separate process)? **Three or more yeses: MCP.** A tiny private helper stays a plain function.
- **One rule for stdio servers:** nothing but protocol messages may be printed on the server's output; logs go elsewhere.

## Concept Corner: the same ideas in other places
*Concept only. Nothing here changes today's lab; it shows that these ideas are shared across the industry.*

**The idea.** Shared tools live behind a standard doorway, with a list of who is allowed to use them.

**In a managed cloud.** Companies often put shared tools behind an *API gateway or tool catalogue*: one place that lists approved tools, who owns them, and who may call them. A tool server on a platform runs as its own service, with its own identity and logs. That is the same "supplier with a wall" idea as an MCP server.

**In Claude's world.** MCP is an open standard that started at Anthropic. Claude's apps and the Agent SDK can act as an MCP **host**: they connect to servers (local ones over stdio, remote ones over HTTP) and discover tools, resources and prompts exactly as we do today. The Claude API can also reach remote MCP servers for you. The model chooses tools, but the host stays in control of which servers are trusted.

**How we do it locally.** Same ideas, no cloud account needed:

| Today's idea | Managed / Claude name (concept only) |
| --- | --- |
| Host with a trusted list | the app (Claude app, Agent SDK, IDE) that connects to approved servers |
| Server | tool server / connector |
| Tool, resource, prompt | actions, read-only data, templates |
| stdio / Streamable HTTP | local connector / remote connector |
| "MCP or direct?" decision | build-versus-connect decision |

## Lab Steps
Open each notebook in VS Code (Jupyter extension), choose the project's `.venv` as the kernel, and run the cells from top to bottom with Shift + Enter.
```cmd
uv sync
code Day-06-MCP-1-Architecture-Protocol
```
1. Run notebooks 1 to 5. In each, answer the **Your turn** question *before* running the cell.
2. In notebook 2, find which line came from the tool, which from the resource and which from the prompt.
3. In notebook 3, find the one message that gets no reply (the notification).
4. Optional: in `server.py` add a tool `branch_hours` that returns a fixed string, then rerun notebook 2 and see it appear in the tools list with no change to the agent.
5. Optional: in notebook 5 add a candidate from your own project and see which way the four questions vote.

## Assignment (inspect a server, identify capabilities, trace client -> server -> capability)
Using notebook 2, fill a table of the bank server's capabilities (name, kind: tool / resource / prompt, inputs). Then write a half-page trace of one tool call: who sends what, to whom, and what comes back (use the messages from notebook 3 as evidence). List two cases in your own project where MCP is better than a plain function and one where it is not.

## Production Checklist
- The host keeps an explicit list of trusted servers and launches only those, with a fixed command (never typed in by a user).
- Every tool, resource and prompt has a clear name, description and typed inputs, and the discovery output has been reviewed.
- Nothing but protocol messages goes to the output of a stdio server (logs go elsewhere).
- Anything that must be remembered (a conversation, an approval) is kept in the agent's saved state, never in a server session.
- Each new integration has a written "MCP or direct tool" decision with the four-question result recorded.
- The line is chosen on purpose: stdio for local, Streamable HTTP with authentication for remote.
