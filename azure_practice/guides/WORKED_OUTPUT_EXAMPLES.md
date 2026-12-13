# Worked output examples (hand-derived, not captured Spark output)

## 002: dense rank
Input after latest-key and non-null filtering: Ana 120, Ben 80, Cara 80, Dev 70, Eva 60.

| name | salary | rank |
|---|---:|---:|
| Ana | 120 | 1 |
| Ben | 80 | 2 |
| Cara | 80 | 2 |
| Dev | 70 | 3 |
| Eva | 60 | 4 |

Filter rank=2 gives Ben and Cara (80 each). Dense rank counts distinct salary levels.

## 007: running total
| customer | order | amount | running |
|---|---:|---:|---:|
| A | 1 | 100 | 100 |
| A | 2 | 50 | 150 |
| A | 4 | 30 | 180 |
| B | 3 | 70 | 70 |
| B | 5 | 90 | 160 |

## 032: comparison
| id | status |
|---:|---|
| 1 | update |
| 2 | unchanged |
| 3 | insert |
| 4 | insert |
| 5 | insert |
| 6 | insert |
| 7 | delete |

## 051: SCD2
| id | name | salary | valid_from | valid_to | current |
|---:|---|---:|---|---|---|
| 1 | Ana | 100 | 2026-01-01 | 2026-01-02 | false |
| 1 | Ana | 120 | 2026-01-02 | null | true |
| 2 | Ben | 80 | 2026-01-01 | null | true |
| 3 | Cara | 70 | 2026-01-01 | null | true |
| 4 | Dev | 90 | 2026-01-02 | null | true |

## 087: watermark
Old 2026-01-01; high 2026-01-03. Copy IDs 4 (30) and 5 (90), then advance only after sink success. Rerun: zero new records.

## 099: medallion
Bronze 5 raw rows; silver 5 unique order IDs; gold P1=200, P2=140; sum=340.

## Easy story (past tense)
An analyst compared intermediate tables with the expected results and used the differences to debug transformations.
