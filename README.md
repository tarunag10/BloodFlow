# BloodFlow

**Experimental v0.2 JSON CLI; not a finished desktop application.** Validates a workflow dependency against an established topological ranking; every accepted edge points forward. It does not compute the ranking or execute workflows.

Consumes BloodWorks 0.1.1 at immutable revision `1530f09bf38057655e7bdf5b6d4a698cc35c6191`. [BloodWorks](https://github.com/tarunag10/BloodWorks).

## Run native CLI

Requires Blood 0.0.26, Clang 16+ and Git. Run `blood pkg lock`, `blood pkg fetch`, `blood check`, `blood lint`, `blood test --engine native`, `blood build blood_flow.main -o app`, then `printf '0 1 2 1\n' | ./app`. The legacy command accepts four unsigned decimal fields separated by spaces. The v0.2 command accepts a JSON object on stdin, returning a structured JSON result. Malformed input exits 2. Domain rejection returns an object with ok=false. This command is a small deterministic kernel interface, not a GUI.

## Structured workflow

Deterministic workflow DAG planner. Returns a topological execution order, or rejects invalid endpoints and cycles. This is a planning operation, not a command executor.

```sh
./app < tests/example.json
```

Input and expected response examples are in `tests/cases.json`. The CLI is read-only and does not execute external applications. The maximum input size is 1 MiB. Verify the full JSON output and malformed input handling with `python3 tests/integration.py` after building.

## Contract

`edge_allowed(source_rank: u64, target_rank: u64, nodes: u64, enabled: u64) -> bool`

## Benchmarks

Run `blood bench` on the same pinned toolchain and hardware for repeated results. No measured results have been claimed before CI verification.

## Remaining work

DAG import and cycle detection, scheduler, persistence, retries, dry-run, sandboxed tasks, visual editor and adapters.

The compiler is pre-alpha. Use reviewed mature external components for security-sensitive networking, credentials and native sandboxing.

## Execute built-in deterministic workflows (v0.3)

`./app execute < execution.json` accepts `{"steps":[{"operation":"constant","value":7,"inputs":[]},{"operation":"constant","value":3,"inputs":[]},{"operation":"sum","value":0,"inputs":[0,1]}]}` and returns execution order and values. Supported operations: constant, sum, product, max. Inputs reference step IDs by array index. Rejects cycles, invalid dependencies, unknown operations and unsigned arithmetic overflow. This engine cannot run arbitrary shell commands or send network requests. Durable distributed execution and third-party adapters remain unimplemented.
