# Day 9 Trainer Guide - Advanced RAG for Production

## Before you start
- Python must be installed on every learner's machine. Nothing else is needed: no model, no install, no internet.
- Run `python day09_simple_rag.py` once yourself. You should see P2 (retired) for the basic search and P1 (active) with the filter.
- Open `slides.pptx` in Slide Show mode so the clickable cards and tabs work.

## What people should walk away with
1. RAG means look up the best page first, then answer from it.
2. If the lookup returns a retired page, the AI repeats it confidently. The AI cannot tell.
3. One plain filter line fixes it. A hard rule beats a clever ranking trick.
4. Other upgrades exist (rewriting, hybrid search, reranking, GraphRAG). Add one only when a real failing question shows the need.

## What went wrong in L2
L2 taught that search finds *something*. It did not ask whether it found the *right, current* page. A word-matcher "seemed to work" until a retired policy slipped in. Today's question is not "does it find a page?" but "is it the right, current one?". Keep this to about 3 minutes.

## The SupportDesk thread
Day 8 secured the tool calls. Today adds the idea of keeping retired pages out of the results. In Day 19 this becomes `agent.py::retrieve`, which keeps only current documents so the retired page never leaks, and `decide_route`, which sends policy questions to retrieval and account questions to the tool.

## Files
- `slides.pptx` - interactive deck, 16 slides (section tabs, Agenda button, predict/reveal). Use Slide Show mode.
- `day09_simple_rag.py` - the whole working example, about 35 lines, plain Python
- `README.md` - handout (includes the Concept Corner)
- Quiz: `quizzes/Day-09-quiz.csv`

## Setup (cmd)
```cmd
cd Day-09-Advanced-RAG-Production
python day09_simple_rag.py
```
Ask everyone to run this in the first 3 minutes. If it prints two lines starting `BASIC search` and `WITH the filter`, they are ready.

## Flow
| Step | What | How |
| --- | --- | --- |
| 1. The idea | Slides: objectives, journey, RAG in three steps | Ask: "If the AI gives a wrong answer, who is to blame: the AI or the page it was given?" |
| 2. The problem | Predict slide, then reveal | Vote A to D, a minute of debate, then reveal. The AI trusts what it is handed. |
| 3. See it run | Code slide, then output slide | Walk through the script, then run it live. Ask the room which answer they would trust. |
| 4. Other upgrades | "Other upgrades, for later" slide | Vocabulary only. Each adds time or money, so add one only when a test needs it. |
| 5. Try it yourself | Lab slide | Learners edit the lists in the file and re-run. |
| 6. Wrap-up | Checklist, Concept Corner (README), quiz | Learners answer the quiz out loud first, then click Show model answers. |

## Walkthrough Questions (ask in plain words)
1. Which line stops the retired page? (`if skip_retired and page["status"] == "retired": continue`)
2. Why did the basic search pick P2? (It shares more words with the question. Word matching knows nothing about "retired".)
3. If P1 were also retired, what would the filtered search return? (Nothing good. A real agent should say it cannot find a current policy, not guess.)
4. Why does a balance question not use the binder? (Live, personal data comes from a tool.)

## Common Mistakes
- Thinking the AI will "notice" a retired page. It will not unless we keep it out.
- Adding every upgrade "because it is modern". Each one costs time or money.
- Using the binder for live account data instead of a tool.

## Exit check
Ask each learner, out loud: What does RAG mean? Why can a retired page cause a wrong answer? What stops it in today's script? When would you add hybrid search or reranking?

## Honest Limits
Four pages and a word-counting search are written for teaching. A real system measures quality on a fixed set of test questions and uses an embedding model for meaning-based search.
