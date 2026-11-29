"""Day 06 server: the SupportDesk 'bank' MCP server - two tools, one resource, one prompt (Day 19 names)."""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("bank")  # same server name as Day 19 server.py
BALANCES = {"cust-1": 1250, "cust-2": 90}
POLICIES = [  # the P1-P4 policy documents (Day 9 retrieves from these)
    "P1 (current): Lost or stolen cards must be reported within 24 hours. A frozen card is unfrozen at a branch.",
    "P2 (expired): Lost cards can be reported by phone only (rule retired in 2024).",
    "P3 (current): Personal loan prepayment charge is 2 percent after 12 months.",
    "P4 (current): The monthly account fee is waived above 10,000 INR average balance.",
]
visits = {"count": 0}  # lives in the server process, so it lives exactly as long as one session


@mcp.tool()
def lookup_balance(user_id: str) -> str:
    """Read one customer's balance (read-only, no approval needed)."""
    return f"Balance for {user_id} is {BALANCES.get(user_id, 0):,} INR"


@mcp.tool()
def freeze_card(user_id: str) -> str:
    """Freeze a customer's card (write access, high risk: a human must approve)."""
    return f"card for {user_id} frozen"


@mcp.tool()
def visit_count() -> int:
    """Teaching helper: count calls made in this session (shows that a session has its own state)."""
    visits["count"] += 1
    return visits["count"]


@mcp.resource("policy://documents")
def policy_documents() -> str:
    """The bank policy documents P1-P4 (read-only data chosen by the host, not the model)."""
    return "\n".join(POLICIES)


@mcp.prompt()
def reply_prompt(question: str) -> str:
    """The reusable SupportDesk reply template."""
    return f"You are SupportDesk, a bank support agent. Answer briefly and politely.\nCustomer question: {question}"


if __name__ == "__main__":
    mcp.run(transport="stdio")  # stdout carries only protocol messages: write nothing else to it
