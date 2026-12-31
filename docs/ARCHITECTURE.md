# BloodFlow architecture

## Purpose

BloodFlow is a native Blood JSON CLI that validates workflow dependency edges
against an established topological ranking. It is a pure, deterministic
validation kernel: it does not compute rankings, schedule work, execute tasks,
persist state or use the network.

## Layers

1. **Domain (`workflow.blood`)** — `Edge { source, target }`,
   `Request { nodes, edges, order }`, `Response` with status, echoed `order`,
   and validation statistics. `plan(req)` is total and deterministic;
   `process_json(text)` decodes JSON, calls `plan` and encodes the response.
2. **CLI (`main.blood`)** — reads at most 1 MiB + 1 byte from stdin, rejects
   arguments and oversized input, routes JSON objects to `process_json`, keeps
   the legacy four-field single-edge path (`edge_allowed` in `engine.blood`),
   writes stdout and maps failures to exit codes: 1 for I/O, 2 for malformed
   input or arguments.
3. **Desktop (`desktop/kernel.blood`, `desktop/main.blood`)** — the domain is
   mirrored in `flow_desktop` so the UI has no dependency on the CLI package.
   `kernel.blood` exposes `plan` and `analyze_summary`; `main.blood` holds the
   `State`, `Msg` (`Edit`, `Analyze`, `LoadSample`, `Clear`), `draw` and `on`
   functions plus the desktop benchmark.
4. **Verification** — `workflow_tests.blood`, `desktop/desktop_tests.blood`,
   `evals/` (held-out cases + native scorer), `tests/integration.py` and
   `tests/host_integration.py`.

## Validation semantics

`plan` runs in this order:

1. Bounds: `nodes.len() > 4096` or `edges.len() > 4096` -> `graph limit`.
2. Node names: whitespace-only name -> `blank node name`; repeated name ->
   `duplicate node`.
3. Ranking: every `order` entry must be a known node (`unknown node in order`),
   appear once (`duplicate order entry`), and `order` must cover all nodes
   (`missing node from order`); otherwise it is not a permutation of `nodes`.
4. Edges: each endpoint must exist in the ranking (`invalid endpoint`);
   `source == target` is rejected as `self loop`; edges are counted as forward
   (`target_pos > source_pos`) or backward (`target_pos < source_pos`), and
   repeated `(source, target)` pairs increment `duplicate_edge_count`.
   Any backward edge yields `cycle`.
5. Success: `ok=true`, empty `error`, echoed `order`, `backward_edges=0`,
   `ranking_complete=true`, and `checked_edges == edge_count`.

`max_span` is the largest `target_pos - source_pos` among forward edges, 0 when
there are none. `checked_edges` counts edges examined, including the edge that
triggered a rejection.

Failure responses keep `ok=false` and `order=[]`; ranking-stage failures zero
the edge statistics, while edge-stage failures preserve the statistics
accumulated so far so callers can inspect where validation stopped.

## Benchmarks

`bench_workflow` measures JSON decode + `plan` + encode on a small valid
ranking; `bench_kernel` measures the legacy single-edge helper. Both return a
black-boxed accumulator and make no claims across hardware or toolchain
versions. Run `blood bench` on the same pinned toolchain for comparisons.

## Dependencies

- Blood toolchain 0.0.28.
- BloodWorks 0.1.1 pinned at revision
  `1530f09bf38057655e7bdf5b6d4a698cc35c6191` (`packages/core`) for bounded
  numeric helpers.
- Desktop only: the Blood UI package pinned by `desktop/package.lock`.
