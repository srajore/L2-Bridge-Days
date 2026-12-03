# Day 9 — Advanced RAG for Production

> Today the agent learns to find the *right, current* policy page. One small script shows why it matters.

## What You'll Learn
- What **RAG** is: look up the best page first, then answer from it (an open-book exam).
- Why a **retired page** in the results gives a confident but wrong answer.
- How one **filter line** keeps retired pages out.
- Which extra upgrades exist (**query rewriting, hybrid search, reranking, GraphRAG**) and when to reach for them.

## The Idea in Plain Words
Picture a help desk with a binder of bank policies. A customer asks a question, and the helper flips to a page and reads it out. If the helper opens a page that was cancelled last year, the answer is wrong, however clever the AI is.

| Step | What happens | What can go wrong |
| --- | --- | --- |
| Ask | A customer asks in their own words | Nothing yet |
| Find | Search the binder, pick the best page | A retired page can win |
| Answer | The AI answers using only that page | It repeats the retired rule with confidence |

**Production risk removed:** "the agent answered from a wrong or outdated policy".

## Your Journey
- **Yesterday (Day 8):** the agent's tool calls became secure.
- **Today:** the agent's *knowledge* becomes right and current.
- **Tomorrow (Day 10):** what the AI actually reads (context engineering).

## The Working Example
One file, `day09_simple_rag.py`, about 35 lines. No model, no install, plain Python.

```cmd
cd Day-09-Advanced-RAG-Production
python day09_simple_rag.py
```

It holds four policy pages, and one (P2) is marked `retired`. It searches by counting the words a page shares with the question, and runs the same question twice:

```
BASIC search     -> P2 (retired): Lost cards can be reported by phone only.
WITH the filter  -> P1 (active):  Lost or stolen cards must be reported within 24 hours.
```

The only difference is one switch, `skip_retired`. That single line (`if skip_retired and page["status"] == "retired": continue`) is the whole lesson.

| File | What it is |
| --- | --- |
| `day09_simple_rag.py` | The working example above |
| `slides.pptx` | Interactive deck (use Slide Show mode so links work) |
| `trainer-guide.md` | Talking points and flow for the trainer |

## Key Concepts (plain words)
| Idea | In plain words | Production meaning |
| --- | --- | --- |
| RAG | Flip to the right page, then answer | Retrieval quality caps answer quality |
| Retired (stale) page | A cancelled policy still in the binder | It must never reach the model |
| Status filter | Skip pages marked retired | A hard rule beats a clever ranking trick |
| Query rewriting | Turn "login" into "password" | Helps when customers use different words |
| Hybrid search | Match exact words and meaning, then blend | Finds pages that use different wording |
| Reranking | Re-read the top few pages | Puts the best page first, but costs time |
| GraphRAG | A map of how documents connect | Only for questions that need several documents; costly to build |

Add an upgrade only when a real failing question shows you need it. Account questions (a balance, freezing a card) are live and personal, so they go to a **tool**, not the policy binder.

## Concept Corner: the same ideas in other places
*Concept only. Nothing here changes today's script; it shows that the vocabulary is shared across the industry.*

**In a managed cloud.** Services offer a hosted knowledge base or search index, typically with hybrid search, metadata filters (only current documents), a reranking model and access controls.

**In Claude's world.** A long prompt can hold many pages, but sending everything is slow and costly, so retrieval still matters. Anthropic has described *contextual retrieval* (adding a short note about where each chunk came from before indexing), and the Claude API can return answers with *citations*. Check current vendor docs for exact names and availability.

| Today's idea | Managed / Claude name (concept only) |
| --- | --- |
| Status filter | metadata filtering |
| Rewrite the question | query rewriting / expansion |
| Blend words and meaning | hybrid search |
| Re-read the best few | reranking |
| Map of how documents connect | GraphRAG |
| Point back to the source | citations |

## Try It Yourself
Open `day09_simple_rag.py` and edit the lists near the top:
1. Run it and read both answers.
2. Change the question to `"Is there a loan prepayment charge?"`. Which page wins?
3. Add a new page `P5` and a question that finds it.
4. Mark `P1` as `retired` too. What does the filtered search return now, and what should a real agent say?

## Production Checklist (reused as release-checklist lines on Day 19)
- Retired or expired pages are filtered out before the AI sees them.
- Test questions exist for the cases that matter.
- Each extra upgrade is added only when a test question needs it.
- Account questions use a tool, not the policy binder.

## Honest Limits
Four pages and a word-counting search are written for teaching. A real system uses many more pages and an embedding model, and measures quality with a fixed set of test questions (hit rate and MRR, which is how much credit the right page gets for coming first).
