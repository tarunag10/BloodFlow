# BloodFlow

**Status: complete v1.0.0** — native Blood JSON CLI that validates workflow dependency
edges against an established topological ranking. Every accepted edge must point
forward in the supplied ranking; BloodFlow validates that contract and does not
compute the ranking or execute workflows.

Built with Blood toolchain 0.0.28. Depends on BloodWorks 0.1.1 at immutable
revision `1530f09bf38057655e7bdf5b6d4a698cc35c6191`
([BloodWorks](https://github.com/tarunag10/BloodWorks)).

## Capabilities

- Validates that `order` is a complete permutation of `nodes` (no duplicates,
  no unknown or missing nodes, no blank names).
- Validates every edge endpoint exists in the ranking.
- Accepts an edge only when `target` appears strictly after `source` in `order`;
  rejects self loops and backward edges with explicit error strings.
- Reports `node_count`, `edge_count`, `forward_edges`, `backward_edges`,
  `max_span`, `ranking_complete`, `duplicate_edge_count` and `checked_edges`.
- Deterministic, bounded and read-only: nodes and edges are capped at 4096 and
  stdin at 1 MiB.

## JSON contract

Input (`Request`):

```json
{
  "nodes": ["fetch", "build", "test", "deploy"],
  "order": ["fetch", "build", "test", "deploy"],
  "edges": [
    { "source": "fetch", "target": "test" },
    { "source": "build", "target": "test" },
    { "source": "test", "target": "deploy" }
  ]
}
```

Output (`Response`):

```json
{
  "ok": true,
  "error": "",
  "order": ["fetch", "build", "test", "deploy"],
  "node_count": 4,
  "edge_count": 3,
  "forward_edges": 3,
  "backward_edges": 0,
  "max_span": 2,
  "ranking_complete": true,
  "duplicate_edge_count": 0,
  "checked_edges": 3
}
```

Rejections set `ok=false` with a fixed `error` string:

| Error | Cause |
| --- | --- |
| `graph limit` | more than 4096 nodes or more than 4096 edges |
| `blank node name` | a node name is empty or whitespace |
| `duplicate node` | the same node appears twice in `nodes` |
| `unknown node in order` | `order` contains a name not in `nodes` |
| `duplicate order entry` | `order` repeats a node |
| `missing node from order` | `order` is shorter than `nodes` |
| `invalid endpoint` | an edge references a node not in the ranking |
| `self loop` | an edge has `source == target` |
| `cycle` | an edge points backward in the supplied ranking |

On success `backward_edges` is always 0 and `ranking_complete` is true. On
failure `order` is empty; edge-stage failures still report `node_count`,
`edge_count`, `forward_edges`, `backward_edges`, `max_span`,
`ranking_complete`, `duplicate_edge_count` and `checked_edges` up to the
detected failure. `max_span` is the largest `target_position - source_position`
over forward edges. `duplicate_edge_count` counts repeated `(source, target)`
pairs after their first occurrence.

## Limits

- `nodes` length <= 4096, `edges` length <= 4096.
- Input size <= 1 MiB (1,048,576 bytes); larger input is rejected with exit 2.
- Node names are opaque non-blank strings; no semantic name validation.

## Commands

Requires Blood 0.0.28, Clang 16+ and Git.

```sh
blood pkg lock
blood pkg fetch
blood check
blood lint
blood test
blood test --engine native
blood build blood_flow.main -o app
./app < examples/valid.json
python3 tests/integration.py
python3 tests/host_integration.py
blood bench
python3 evals/run.py
```

CLI behavior: JSON object on stdin -> JSON response on stdout, exit 0 on
successful processing (including domain rejection), exit 1 on I/O failure,
exit 2 on malformed input or arguments. The legacy four-field command
(`source_rank target_rank nodes enabled`, e.g. `0 1 2 1`) still prints
`accept`/`reject` for the single-edge contract.

## Desktop app

`desktop/` contains a native Blood UI prototype driven by the same domain
kernel (`desktop/kernel.blood`). It provides a header, description, editable
workflow input, **Analyze**, **Load sample** and **Clear** buttons, and a
summary panel with node count, edge count, forward/backward edges, max span and
a status line. See `desktop/README.md`.

```sh
cd desktop
blood pkg lock && blood check && blood lint
blood test && blood test --engine native
blood build flow_desktop.main -o desktop-app
blood bench
```

## Architecture

- `workflow.blood` — domain structs (`Edge`, `Request`, `Response`) and
  `plan`, `process_json`, `bench_workflow`.
- `main.blood` — bounded stdin/stdout CLI wrapper and exit-code mapping.
- `engine.blood` — legacy single-edge contract helper and `bench_kernel`.
- `evals/` — held-out cases, native eval scorer and runner.
- `desktop/` — native UI app with mirrored domain kernel.
- `tests/` — black-box fixtures and integration scripts.
- `docs/ARCHITECTURE.md` — layer and validation semantics.

## Evaluation

`evals/cases.json` holds 18 held-out cases. `python3 evals/run.py` builds
`evals/eval_app` from `blood_flow.eval_main` (through the `blood_flow.eval_app`
entry shim required by the toolchain), runs the native binary on the case file
and requires a pass rate of at least 9000 bps (90%).

## Limitations

- BloodFlow does not derive a ranking, detect cycles beyond ranking violations,
  schedule tasks, execute workflows, persist state or access the network.
- The desktop app is a prototype UI host with no installer, packaging,
  accessibility audit or live multi-window session testing.
- Benchmarks measure in-memory validation only; run `blood bench` on the same
  pinned toolchain and hardware for comparable numbers.
- Blood is pre-alpha: use reviewed mature external components for
  security-sensitive networking, credentials and native sandboxing.

## Blood fleet

Part of the [BloodWorks](https://github.com/tarunag10/BloodWorks) Blood fleet — hub README, [catalog](https://github.com/tarunag10/BloodWorks/blob/main/catalog.json) and the generated [verification ledger](https://github.com/tarunag10/BloodWorks/blob/main/docs/FLEET_VERIFICATION.md).

<details>
<summary>All 30 Blood repositories</summary>

- [BloodWorks](https://github.com/tarunag10/BloodWorks) — hub: catalog, ledger, shared packages
- [Blood-AI-Switchboard](https://github.com/tarunag10/Blood-AI-Switchboard)
- [BloodAPI](https://github.com/tarunag10/BloodAPI)
- [BloodAgentOS](https://github.com/tarunag10/BloodAgentOS)
- [BloodBenchmark](https://github.com/tarunag10/BloodBenchmark)
- [BloodBrowser](https://github.com/tarunag10/BloodBrowser)
- [BloodBuild](https://github.com/tarunag10/BloodBuild)
- [BloodCache](https://github.com/tarunag10/BloodCache)
- [BloodCode](https://github.com/tarunag10/BloodCode)
- [BloodContextForge](https://github.com/tarunag10/BloodContextForge)
- [BloodContract](https://github.com/tarunag10/BloodContract)
- [BloodDB](https://github.com/tarunag10/BloodDB)
- [BloodDeploy](https://github.com/tarunag10/BloodDeploy)
- [BloodDocument](https://github.com/tarunag10/BloodDocument)
- [BloodDrive](https://github.com/tarunag10/BloodDrive)
- [BloodEvidence](https://github.com/tarunag10/BloodEvidence)
- [BloodFlow](https://github.com/tarunag10/BloodFlow)
- [BloodGit](https://github.com/tarunag10/BloodGit)
- [BloodInference](https://github.com/tarunag10/BloodInference)
- [BloodLegalLint](https://github.com/tarunag10/BloodLegalLint)
- [BloodObserve](https://github.com/tarunag10/BloodObserve)
- [BloodQueue](https://github.com/tarunag10/BloodQueue)
- [BloodReason](https://github.com/tarunag10/BloodReason)
- [BloodRegulatory](https://github.com/tarunag10/BloodRegulatory)
- [BloodResearch](https://github.com/tarunag10/BloodResearch)
- [BloodStudio](https://github.com/tarunag10/BloodStudio)
- [BloodTerminal](https://github.com/tarunag10/BloodTerminal)
- [BloodTest](https://github.com/tarunag10/BloodTest)
- [BloodTransaction](https://github.com/tarunag10/BloodTransaction)
- [BloodVector](https://github.com/tarunag10/BloodVector)

</details>

## License

MIT — see `LICENSE`.
