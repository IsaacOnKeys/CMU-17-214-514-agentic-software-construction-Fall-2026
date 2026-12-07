# HW04: simple explanations

Reconstructed teaching notes; read alongside the original brief, not as an official CMU text.

Characterization records what the current code does, including bugs. It protects a refactor from silently changing behavior; it does not assert that every existing behavior is desirable.

Decision archaeology joins code with historical evidence. A current web page may describe a later design, so cite the record revision relevant to your snapshot. If nobody recorded a reason, distinguish an observed consequence from a guessed intention.

A structural refactor changes responsibility or organization while preserving outside interfaces and behavior. Public/protected methods and extension conventions are contracts used by code you cannot edit.

The clean evaluator is a boundary check. If your change only works with a helper edit outside the allowed subsystem, that helper does not exist when the evaluator copies your diff into the original tree. Tests coupled to private fields can reject a correct restructure; prefer observable behavior.
