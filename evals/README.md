# BloodFlow evals

Held-out evaluation cases for the BloodFlow domain kernel. The eval binary runs
`blood_flow.process_json` on each case input and compares the decoded `Response`
against the expected response field by field (including `order`, all counters and
`ranking_complete`).

## Files

- `cases.json` — 18 held-out cases (`id`, `input` as a JSON string, `expected`).
- `eval.blood` — native scorer: `blood_flow.eval_main() -> u8`, prints a JSON
  report `{total, passed, failed, pass_rate_bps, failed_ids}` and exits 0 iff
  `pass_rate_bps >= 9000`.
- `eval_tests.blood` — unit tests for `score_bps`, `threshold_ok` and
  `responses_equal`.
- `run.py` — builds `evals/eval_app` from `blood_flow.eval_main`, runs it against
  `evals/cases.json`, and asserts the threshold.

## Run

```sh
python3 evals/run.py
# or against a different case file:
python3 evals/run.py path/to/cases.json
```

Cases are held out from `tests/cases.json`; the unit tests in
`workflow_tests.blood` cover the same contract, while the eval set provides an
independent pass-rate signal.
