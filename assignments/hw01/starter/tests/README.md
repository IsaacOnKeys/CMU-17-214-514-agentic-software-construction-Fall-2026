# Your adequacy note

Replace this paragraph with what your tests target, what they deliberately skip, and why that is adequate for the six README claims. The smoke tests are plumbing examples, not evidence that the six claims hold. The skipped property is unfinished learner work.

Run `npm test`. The smoke harness starts and stops the server on an available loopback port. State currently lives in server/data.sqlite, including test state; tests use unique names. Diagnose test friction before changing the starter. Preserve green tests on both sides of the testability refactor, then add repair regressions. Use fast-check for a meaningful invariant exercised through your system, document its limits, retain failing seeds, and do not replace system assertions with generator-only checks.
