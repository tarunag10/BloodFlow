# BloodFlow

**Experimental first milestone, not a full application.** Validates a workflow dependency against an established topological ranking; every accepted edge points forward. It does not compute the ranking or execute workflows.

Consumes BloodWorks 0.1.1 at immutable revision `1530f09bf38057655e7bdf5b6d4a698cc35c6191`. [BloodWorks](https://github.com/tarunag10/BloodWorks).

## Run native CLI

Requires Blood 0.0.26, Clang 16+ and Git. Run `blood pkg lock`, `blood pkg fetch`, `blood check`, `blood lint`, `blood test --engine native`, `blood build blood_flow.main -o app`, then `printf '0 1 2 1\n' | ./app`. Input is exactly four unsigned decimal fields separated by spaces; output is accept or reject, invalid input exits 2. This command is a small deterministic kernel interface, not a GUI.

## Contract

`edge_allowed(source_rank: u64, target_rank: u64, nodes: u64, enabled: u64) -> bool`

## Benchmarks

Run `blood bench` on the same pinned toolchain and hardware for repeated results. No measured results have been claimed before CI verification.

## Remaining work

DAG import and cycle detection, scheduler, persistence, retries, dry-run, sandboxed tasks, visual editor and adapters.

The compiler is pre-alpha. Use reviewed mature external components for security-sensitive networking, credentials and native sandboxing.
