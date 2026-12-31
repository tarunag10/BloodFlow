# Contributing to BloodFlow

## Toolchain

Install Blood 0.0.28 (see the upstream release instructions), Clang 16+ and Git.
Pin `toolchain: "0.0.28"` in both `package.blood` and `desktop/package.blood`;
do not bump the toolchain or the pinned BloodWorks revision casually.

## Checks before sending a change

```sh
blood pkg lock
blood check
blood lint
blood test
blood test --engine native
blood build blood_flow.main -o app
python3 tests/integration.py
python3 tests/host_integration.py
blood bench
python3 evals/run.py
cd desktop && blood pkg lock && blood check && blood lint && blood test && blood test --engine native && cd ..
```

`blood lint` must report 0 findings. Any change to the domain contract must
update `workflow.blood`, `desktop/kernel.blood`, `workflow_tests.blood`,
`tests/cases.json`, `evals/cases.json` and this documentation together.

## Conventions

- One statement per line, `//` comments only, `pub` for exported items and
  `priv` for helpers.
- Keep error strings stable; they are part of the JSON contract and asserted by
  tests and integration fixtures.
- Tests use `std.test.assert_eq` or `assert` with explicit expected values.
- Do not claim capabilities BloodFlow does not have: it validates edges
  against a supplied ranking and never computes rankings or executes tasks.
- Never commit build outputs (`app`, `desktop/desktop-app`, `evals/eval_app`).

## License

By contributing you agree your changes are licensed under the MIT License.
