# HW01: simple explanations

Reconstructed teaching notes; read alongside the original brief, not as an official CMU text.

An audit compares a promise with observations. A status-200 response is only one observation: the browser, restart behavior and other users can still be wrong. Write a reproduction another person can run.

A testability refactor changes structure while preserving behavior. For example, separating a dependency from a business rule can make testing easier; you must diagnose the actual friction before choosing a change. A repair changes behavior to meet a claim. Separate commits let a reviewer distinguish the two.

A property-based test generates many inputs and checks an invariant. It is valuable when the invariant describes your system; asserting that a generator produces strings does not test the app. A seed lets you reproduce a failure.

Severity is an engineering judgement: explain whose data or workflow is affected, how often and how recoverable it is. Suspicious code is not automatically a bug.
