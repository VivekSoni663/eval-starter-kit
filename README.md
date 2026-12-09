# Eval Starter Kit

A small, dependency-free kit for evaluating LLM features: a test set format, scoring, and regression tracking. Python 3.9+.

## Quick start

```bash
# 1. Produce outputs for your test set (one JSON object per line: {"id": ..., "output": ...})
#    A stub is included so you can try the flow:
python -m evalkit.run --test-set data/test_set.jsonl --outputs data/sample_outputs.jsonl --run-name baseline

# 2. Change your prompt/model, produce new outputs, run again
python -m evalkit.run --test-set data/test_set.jsonl --outputs data/sample_outputs_v2.jsonl --run-name candidate

# 3. Compare runs and flag regressions
python -m evalkit.compare --baseline baseline --candidate candidate
```

## Test set format (`data/test_set.jsonl`)
```json
{"id": "t1", "input": "...", "expected_contains": ["refund"], "forbidden": ["guarantee"], "segment": "billing"}
```
- `expected_contains`: strings that must appear (case-insensitive)
- `forbidden`: strings that must not appear
- `segment`: group for reporting (averages hide segment failures)

## Scoring
Each case scores 1.0 if all `expected_contains` are present and no `forbidden` appears, else a fraction/0. Swap in your own scorer (e.g. an LLM judge or human grading) in `evalkit/scoring.py`.

## Regression tracking
Results are saved in `runs/<name>.json`. `compare` reports overall and per-segment deltas and exits non-zero if the candidate falls below the baseline by more than `--tolerance` (default 0.02), so it can gate CI.

## Test
```bash
python -m unittest discover tests
```

See the [AI Program Management Playbook](https://github.com/VivekSoni663/ai-program-management-playbook/blob/main/docs/02-go-no-go.md) for how to use results in a go/no-go.

## License
MIT
