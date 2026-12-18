# Stage 1: Error Taxonomy

## Claim
The initial categories can be measured with an annotated fixture set and ambiguity is visible in the confusion matrix.

## Reproduction
`PYTHONPATH=packages python -m resurge_cli classify evidence/stage1/classification-cases.json`

## Metrics

The evaluator reports accuracy, macro-F1, per-label precision and recall, and a confusion matrix. These are fixture metrics only until a real corpus exists.

## Honest degradation
The included fixture intentionally contains one `UNKNOWN` misclassification. This is a negative control, not a performance result. A category that fails to distinguish itself on real data must be removed from automatic recovery.
