"""Day 07 server: the SupportDesk 'bank' server with validated inputs, structured output, a resource template and a prompt."""

import json
import re
from typing import Literal

from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field

mcp = FastMCP("bank")  # same server name as Day 19 server.py
BALANCES = {"cust-1": 1250, "cust-2": 90}
USER_ID = re.compile(r"^cust-\d{1,6}$")  # business rule lives in the server, same pattern as Day 19
POLICIES = {
    "P1": "Lost or stolen cards must be reported within 24 hours. A frozen card is unfrozen at a branch.",
    "P2": "Lost cards can be reported by phone only (rule retired in 2024).",
    "P3": "Personal loan prepayment charge is 2 percent after 12 months.",
    "P4": "The monthly account fee is waived above 10,000 INR average balance.",
}
HISTORY = {"cust-1": [("2026-10-01", -400), ("2026-10-03", 1500), ("2026-10-09", -120), ("2026-10-12", -30)],
           "cust-2": [("2026-10-05", -10)]}


class Transaction(BaseModel):
    date: str
    amount_inr: int


class Statement(BaseModel):
    user_id: str
    transactions: list[Transaction]


def check_user(user_id):
    if not USER_ID.match(user_id):
        raise ValueError("user_id must look like cust-123")


@mcp.tool()
def lookup_balance(user_id: str) -> str:
    """Read one customer's balance (read-only). The text includes a card number on purpose: the agent must redact it."""
    check_user(user_id)
    return f"Balance for {user_id} is {BALANCES.get(user_id, 0):,} INR (card 4111111111111111)"


@mcp.tool()
def freeze_card(user_id: str, reason: Literal["lost", "stolen", "fraud"] = "lost") -> str:
    """Freeze a customer's card (write access, high risk: a human must approve). Reason is one of a fixed list."""
    check_user(user_id)
    return f"card for {user_id} frozen ({reason})"


@mcp.tool()
def recent_transactions(user_id: str, count: int = Field(ge=1, le=5, default=3)) -> Statement:
    """Extra capability: the last 1-5 transactions as a structured Statement (read-only)."""
    check_user(user_id)
    if user_id not in HISTORY:
        raise ValueError(f"no history for {user_id}")
    return Statement(user_id=user_id, transactions=[Transaction(date=d, amount_inr=a) for d, a in HISTORY[user_id][-count:]])


@mcp.resource("policy://documents")
def policy_documents() -> str:
    """All bank policy documents P1-P4 (static, read-only)."""
    return "\n".join(f"{doc_id}: {text}" for doc_id, text in POLICIES.items())


@mcp.resource("policy://documents/{doc_id}")
def policy_document(doc_id: str) -> str:
    """One policy document as JSON (a resource template: the id is part of the URI)."""
    if doc_id not in POLICIES:
        raise ValueError(f"policy {doc_id} not found")
    return json.dumps({"id": doc_id, "text": POLICIES[doc_id]})


@mcp.prompt()
def reply_prompt(question: str, tone: Literal["formal", "friendly"] = "formal") -> str:
    """The reusable SupportDesk reply template, with a typed tone."""
    return f"You are SupportDesk, a bank support agent. Reply in a {tone} tone, briefly.\nCustomer question: {question}"


if __name__ == "__main__":
    mcp.run(transport="stdio")
