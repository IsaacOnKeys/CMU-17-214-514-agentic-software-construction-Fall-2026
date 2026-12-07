# Reconstructed local notification service

Run `python assignments/hw05/notifier/service.py --db <new-or-existing-notifier.sqlite> --port 3905` from course root, or build notifier/Dockerfile inside your app stack. No third-party Python packages. Data persists in the selected SQLite file/volume. Do not reset a shared service; use unique run/user/message IDs and GET /received?after=<cursor>. Binding defaults to loopback; Docker binds 0.0.0.0 internally and publishes only a loopback host port.

Protocol and quota are fixed in core-api-v3.md. Check health at /health, submit /notify, inspect /received and /stats. Duplicate IDs with identical payloads are idempotent and do not consume quota; different payload gives 409. Five new accepts per rolling second; extra new requests get 429 and Retry-After: 1. Receipts retain acceptedAt/deliveredAt, user/message IDs and seq across restart. This service simulates delivery and is not a real phone/push provider.

No local faults by default. Fault options exist for assessor calibration; never ship an operational fault schedule to the learner. HW6 uses a keyed service on a separate operator-controlled host and different inspection routes.
