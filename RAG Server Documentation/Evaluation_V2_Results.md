# Evaluation v2 measured results

66 authored cases: 52 development, 14 published challenge (49 and 12 with expected evidence; 3 and 2 unavailable). V1 tests remain intact. These are task-specific preliminary judgements, not independent or participant evaluations.

Corpus SHA-256: 335fc332f6a123a4b17743dfd8ad9a8db4b8c08bbdacc46bcda65fe9c8a6f679

| Engine | Set | Hit @5 | Evidence recall @5 | Complete @5 | MRR |
| --- | --- | ---: | ---: | ---: | ---: |
| bm25 | development | 71.4% | 58.2% | 44.9% | 0.614 |
| bm25 | challenge | 66.7% | 50.0% | 33.3% | 0.440 |
| fielded_lexical | development | 81.6% | 68.4% | 55.1% | 0.587 |
| fielded_lexical | challenge | 66.7% | 45.8% | 25.0% | 0.518 |
| lexical_fusion | development | 77.6% | 62.2% | 46.9% | 0.618 |
| lexical_fusion | challenge | 75.0% | 50.0% | 25.0% | 0.489 |

## Development category results

| Engine | Category | Evidence cases | Hit @5 | Complete @5 |
| --- | --- | ---: | ---: | ---: |
| bm25 | authority | 1 | 100.0% | 100.0% |
| bm25 | conflict | 2 | 50.0% | 0.0% |
| bm25 | identifier | 8 | 100.0% | 100.0% |
| bm25 | intention | 2 | 50.0% | 50.0% |
| bm25 | multi_evidence | 28 | 75.0% | 32.1% |
| bm25 | practical | 2 | 50.0% | 50.0% |
| bm25 | qualification | 6 | 33.3% | 33.3% |
| fielded_lexical | authority | 1 | 100.0% | 100.0% |
| fielded_lexical | conflict | 2 | 50.0% | 0.0% |
| fielded_lexical | identifier | 8 | 100.0% | 100.0% |
| fielded_lexical | intention | 2 | 100.0% | 100.0% |
| fielded_lexical | multi_evidence | 28 | 82.1% | 42.9% |
| fielded_lexical | practical | 2 | 50.0% | 50.0% |
| fielded_lexical | qualification | 6 | 66.7% | 50.0% |
| lexical_fusion | authority | 1 | 100.0% | 100.0% |
| lexical_fusion | conflict | 2 | 50.0% | 0.0% |
| lexical_fusion | identifier | 8 | 100.0% | 100.0% |
| lexical_fusion | intention | 2 | 50.0% | 50.0% |
| lexical_fusion | multi_evidence | 28 | 82.1% | 35.7% |
| lexical_fusion | practical | 2 | 50.0% | 50.0% |
| lexical_fusion | qualification | 6 | 50.0% | 33.3% |

## Failure diagnostics (development)

| Engine | No expected source | Source found, passage missing | Mandatory evidence missing |
| --- | ---: | ---: | ---: |
| bm25 | 8 | 6 | 13 |
| fielded_lexical | 6 | 3 | 13 |
| lexical_fusion | 7 | 4 | 15 |

No adapter made an explicit answer or abstention decision. Answer behaviour, real semantic retrieval, runtime permissions and comparable human outcomes were not evaluated. The public challenge set has only 12 evidence cases; do not generalise percentages. Full per-question ranks, missing groups, dataset hash and breakdowns are available using the documented JSON output command. Compact machine-readable summaries and failure IDs are saved as eval_v2_results.json.
