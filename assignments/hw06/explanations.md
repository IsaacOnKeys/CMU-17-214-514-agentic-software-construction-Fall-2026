# HW06: simple explanations

Reconstructed teaching notes; read alongside the original brief, not as an official CMU text.

A pipeline is a gate, not a screenshot of a green badge. Each deployed commit needs evidence that its checks ran and that health reports that exact built commit.

Logs describe individual events; a metric summarizes changing behavior; an alert calls attention to a user-visible symptom. Correlation IDs let you follow a DM from acceptance to an outbound notification and delivery evidence without guessing from timestamps alone.

A 202 means the service accepted the request. It does not prove a phone notification arrived. Independent delivery/receipt observations help distinguish latency, explicit errors and silent loss.

An incident report explains what happened using retained evidence, including what you could not see. An accurate account of a missed degradation is more useful than an invented successful detection. Capture before destroying resources.
