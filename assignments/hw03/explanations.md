# HW03: simple explanations

Reconstructed teaching notes; read alongside the original brief, not as an official CMU text.

Backward compatibility means a caller written for the old contract still gets what it was promised. Defaults matter as much as endpoint names: changing an omitted header's meaning can break a client without changing its code.

A tombstone keeps a message's identity and ordering while saying its content was removed. Whether it contributes to unseen/activity is a specification decision you must explain consistently.

A design smell is evidence that a specific kind of change is awkward or risky. Having to add new functionality is not by itself a smell. Name the local reason and point to code.

Evolving preserves existing internals; regeneration replaces them. Either path must preserve the observable contract, accepted data and accumulated decision history. The old client is an independent compatibility witness, not a complete proof.
