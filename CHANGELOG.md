# Changelog

## 1.0.0 — 2026-12-31

- Completed the domain contract: ranking validation (`order` must be a
  permutation of `nodes`), endpoint validation, forward-only edge rule,
  self-loop and backward-edge rejection with explicit error strings.
- Added response fields `node_count`, `edge_count`, `forward_edges`,
  `backward_edges`, `max_span`, `ranking_complete`, `duplicate_edge_count`
  and `checked_edges`.
- Enforced 4096 node and 4096 edge limits and rejected blank node names.
- Expanded `workflow_tests.blood` to 16 domain tests plus legacy engine tests.
- Rebuilt the native desktop app around the validator: header, description,
  editable input, Analyze / Load sample / Clear actions and a summary panel;
  expanded desktop tests to 9 cases.
- Added held-out evaluation suite (`evals/`) with native scorer, runner and
  scorer unit tests.
- Added `bench_kernel` alongside `bench_workflow`; verified `blood bench`.
- Rewrote documentation, added architecture notes, examples, MIT license,
  changelog and contributor guide.

## 0.3.0

- Added built-in deterministic workflow execution command (superseded in
  1.0.0; BloodFlow validates rankings and does not execute workflows).

## 0.2.0

- Added JSON stdin/stdout interface with structured `Response` output and
  malformed-input exit code 2.

## 0.1.0

- Initial native Blood CLI validating the single-edge contract.
