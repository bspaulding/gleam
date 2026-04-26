# Gleam Python prelude — scaffold only.
#
# This is a placeholder for the Gleam runtime support library on the Python
# target. The real prelude needs to provide implementations of the built-in
# Gleam types and helpers used by generated code, mirroring what
# `prelude.mjs` does for the JavaScript target:
#
#   - Result (Ok / Error)
#   - List (empty list and cons cell, with the iteration helpers used by
#     pattern matching and the standard library)
#   - BitArray, UtfCodepoint
#   - CustomType base class plus per-module subclasses
#   - Structural equality (`isEqual`), `divideInt`, `divideFloat`,
#     remainder semantics, `toList`, `toBitArray`, etc.
#   - A `NonEmpty` / `Empty` sentinel matching how the JS prelude exposes
#     pattern matching primitives.
#
# Until the Python code generator is written there is nothing to put here.
