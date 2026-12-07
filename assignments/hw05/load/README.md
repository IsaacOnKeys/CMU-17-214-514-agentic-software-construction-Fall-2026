# Fixed scaling measurement

From the evolving app root run `docker compose up -d --build --scale api=1`. Keep proxy/nginx.conf unchanged. Inspect app/proxy health; do not publish ports on api. Preserve the script hash and use the same host/resources/dependencies throughout.

For each replica count 1, 2 and 4, run THREE trials of `node load/scaling.mjs --replicas N --output <unique-trial.json>` after `docker compose up -d --scale api=N` stabilizes. Use a new output file per run; each trial seeds a unique channel with 100 messages and uses 32 workers, 256-byte text, 50% writes / 50% first-page reads, 10s warmup and 30s measurement. Workload traffic continues through the proxy. The app must preserve normal behavior; do not add special cases/delays for the load script.

Save machine/CPU/RAM, dependency configuration, image digests, commit, script SHA256, trial start/end, raw JSON and proxy logs. The script checks <=1% errors, X-Upstream present and distinct upstream count exactly N. Every trial must be valid; compare median useful requests/second with `python load/compare.py <all-nine-json-files>`. Ratios 1->2 and 2->4 must each be >=1.25. Different host budgets, script settings, missing replicas or short smoke runs invalidate acceptance; --seconds/--warmup exist only for tool smoke validation and mark such output ineligible.

Use one-replica raw output in the checkpoint audit, even if it fails. At final repeat all nine. A failing scaling result is evidence to investigate, not permission to change the fixed bar. This fixed procedure is a reconstructed replacement for inaccessible load/scaling.js.
