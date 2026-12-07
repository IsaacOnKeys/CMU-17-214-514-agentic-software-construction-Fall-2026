# Characterization evidence

Each NEW test class must begin with concrete pinned behavior and deliberately unpinned behavior with one-sentence reasons. Add new classes and fixtures in the existing test trees; existing test modifications, junit-platform.properties and META-INF are not copied by the evaluator. Do not pin private implementation layout.

| Behavior | New test / fixture | Original result | Refactor result | Broken control caught | Correct control accepted | Evidence |
|---|---|---|---|---|---|---|

Preserve known bugs. Commit proposal and passing characterization before refactoring. Run the clean evaluator so out-of-scope dependencies cannot accidentally pass.
