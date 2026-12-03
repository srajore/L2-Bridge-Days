"""Day 9 - Simple RAG: find the right page, skip the retired one.
Run:  python day09_simple_rag.py   (no installs, no model needed)
"""

# 1. Our "library": each page has text and a status
pages = [
    {"id": "P1", "status": "active",  "text": "Lost or stolen cards must be reported within 24 hours."},
    {"id": "P2", "status": "retired", "text": "Lost cards can be reported by phone only."},
    {"id": "P3", "status": "active",  "text": "Personal loan prepayment charge is 2 percent after 12 months."},
    {"id": "P4", "status": "active",  "text": "The monthly account fee is waived above 10,000 INR balance."},
]

# 2. Search = count how many question words appear on each page
def search(question, skip_retired):
    words = question.lower().replace("?", "").split()
    best = None
    for page in pages:
        if skip_retired and page["status"] == "retired":
            continue                      # the one-line fix (metadata filter)
        score = sum(w in page["text"].lower() for w in words)
        if best is None or score > best[0]:
            best = (score, page)
    return best[1]

question = "Can I report my lost card by phone?"

# 3. Before vs after
before = search(question, skip_retired=False)
after = search(question, skip_retired=True)

print("Question:", question)
print(f"\nBASIC search     -> {before['id']} ({before['status']}): {before['text']}")
print(f"WITH the filter  -> {after['id']} ({after['status']}): {after['text']}")
