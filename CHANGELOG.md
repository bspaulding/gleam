# Changelog

## Unreleased

### Compiler

- Added a scaffold for a new Python compile target. `--target python`,
  `target = "python"` in `gleam.toml`, `@target(python)`, and
  `@external(python, "module", "function")` are now recognised throughout the
  compiler, formatter, and CLI. Code generation itself is a placeholder — each
  module currently emits only a `# TODO` Python file and a stub prelude — so
  this is groundwork for a real Python backend rather than a working target on
  its own.

### Build tool

- The `gleam dev` command now accepts the `--no-print-progress` flag. When this
  flag is passed, no progress information is printed.
  ([Giacomo Cavalieri](https://github.com/giacomocavalieri))

### Language server

### Formatter

### Bug fixes

- Fixed a bug where the build tool would check for new major versions of a local
  or git dependency on Hex when running `gleam update`.
  ([Giacomo Cavalieri](https://github.com/giacomocavalieri))

- Fixed a bug where the language server wouldn't let one extract record
  constructors as variables.
  ([Giacomo Cavalieri](https://github.com/giacomocavalieri))
