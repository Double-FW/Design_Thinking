# Semantic retrieval trial results — Design_Thinking

Run: 20 December 2026. Local CPU inference using pinned pretrained model files, not simulated embeddings. [Trial protocol](Semantic_Trial.md) · [Machine-readable results](semantic_trial_results.json).

Corpus and question hashes match the checked-in lexical baseline. No questions, evidence labels, chunks, regression floors or source selection were modified.

## Development

| Engine | Hit@5 | Evidence recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| BM25 | 71.4% | 58.2% | 44.9% | 0.614 | 0.0% |
| Fielded lexical | 81.6% | 68.4% | 55.1% | 0.587 | 21.1% |
| Lexical fusion | 77.6% | 62.2% | 46.9% | 0.618 | 0.0% |
| MiniLM | 65.3% | 53.1% | 40.8% | 0.514 | 10.5% |
| MiniLM + BM25 | 79.6% | 62.2% | 44.9% | 0.669 | 0.0% |
| BGE | 81.6% | 70.4% | 59.2% | 0.679 | 15.8% |
| BGE + BM25 | 87.8% | 71.4% | 55.1% | 0.722 | 10.5% |

49 evidence-bearing questions; 19 paired question families. 3 unavailable cases excluded from retrieval metrics.

Best lexical (Fielded lexical): 55.1% complete; best experimental (BGE): 59.2% complete. Difference: +4.1 percentage points. This is descriptive, not a significance test or model selection.

## Challenge

| Engine | Hit@5 | Evidence recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| BM25 | 66.7% | 50.0% | 33.3% | 0.440 | 0.0% |
| Fielded lexical | 66.7% | 45.8% | 25.0% | 0.518 | 0.0% |
| Lexical fusion | 75.0% | 50.0% | 25.0% | 0.489 | 0.0% |
| MiniLM | 58.3% | 41.7% | 25.0% | 0.385 | 0.0% |
| MiniLM + BM25 | 75.0% | 62.5% | 50.0% | 0.436 | 0.0% |
| BGE | 75.0% | 58.3% | 41.7% | 0.622 | 0.0% |
| BGE + BM25 | 75.0% | 62.5% | 50.0% | 0.637 | 20.0% |

12 evidence-bearing questions; 5 paired question families. 2 unavailable cases excluded from retrieval metrics.

Best lexical (BM25): 33.3% complete; best experimental (MiniLM + BM25, BGE + BM25): 50.0% complete. Difference: +16.7 percentage points. This is descriptive, not a significance test or model selection.

## Decision

Retain lexical regression gates and review-only status. Compare failure IDs and independently review missing/alternative evidence before tuning. Challenge results are small and public; do not select a production system from these scores. No answer generation or abstention was evaluated.
