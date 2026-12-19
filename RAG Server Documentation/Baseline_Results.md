# Offline keyword baseline

Python 3.12; reference BM25. Public challenge set is not a secret holdout. No-answer and answer behaviours are not scored.

## eval_questions.json

    OK: 27 questions valid (26 scored, 1 no-answer) against 364 chunks.
    group       n  src@1 chunk@1 evrec@1  src@3 chunk@3 evrec@3  src@5 chunk@5 evrec@5  src@10 chunk@10 evrec@10  MRR
    ALL        26   0.69    0.54    0.54   0.85    0.81    0.81   0.92    0.85    0.85   0.96    0.85    0.85  0.66
    fact        7   1.00    1.00    1.00   1.00    1.00    1.00   1.00    1.00    1.00   1.00    1.00    1.00  1.00
    routing    19   0.58    0.37    0.37   0.79    0.74    0.74   0.89    0.79    0.79   0.95    0.79    0.79  0.54
    text-only  26   0.69    0.54    0.54   0.85    0.81    0.81   0.92    0.85    0.85   0.96    0.85    0.85  0.66
    

## eval_holdback.json

    OK: 4 questions valid (3 scored, 1 no-answer) against 364 chunks.
    group       n  src@1 chunk@1 evrec@1  src@3 chunk@3 evrec@3  src@5 chunk@5 evrec@5  src@10 chunk@10 evrec@10  MRR
    ALL         3   0.67    0.33    0.33   0.67    0.33    0.33   1.00    0.33    0.33   1.00    0.67    0.67  0.38
    evidence_   1   1.00    0.00    0.00   1.00    0.00    0.00   1.00    0.00    0.00   1.00    0.00    0.00  0.00
    qualifica   2   0.50    0.50    0.50   0.50    0.50    0.50   1.00    0.50    0.50   1.00    1.00    1.00  0.57
    text-only   3   0.67    0.33    0.33   0.67    0.33    0.33   1.00    0.33    0.33   1.00    0.67    0.67  0.38
    

Development top-five hit floor: 22/26. No tuning on challenge set.
