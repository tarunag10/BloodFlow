# BloodFlow native desktop prototype

Native Blood desktop app for validating workflow dependency edges against an
established topological ranking. It mirrors the CLI domain kernel in
`kernel.blood` (same validation rules, error strings and counters) without
linking the CLI package.

## UI

- Header and description.
- Editable workflow JSON field preloaded with a sample ranking.
- **Analyze** validates the input, **Load sample** restores the sample, and
  **Clear** resets the editor.
- Summary panel shows the status line, node count, edge count, forward edges,
  backward edges and max span; errors show the domain error string and dashes
  for the counters.

The app is a CI-verified prototype, not a packaged desktop product: no
installer, live session testing or accessibility audit is claimed. The action
benchmark measures only the in-memory validation and summary path, not
rendering latency.

## Run and verify

```sh
cd desktop
blood pkg lock
blood check
blood lint
blood test
blood test --engine native
blood build flow_desktop.main -o desktop-app
blood bench
./desktop-app
```

Native UI host dependencies: https://github.com/anomalyco/blood/tree/v0.0.28/pkg/ui.
