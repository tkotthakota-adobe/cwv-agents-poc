# CWV agents POC demo site

A tiny, customer-free site for the CWV agent-ready POC (spec 042, slice 042-07). `python3 build.py` renders
`dist/index.html` from `src/`. On `main` the render is the synthetic page A of the POC's local runner: the hero image
is added by a script after a timer, so it becomes the LCP element late.

Pull requests here are opened by the POC harness. Their measurement is a **local replay, not server-scored**: a
local arm64 run of the pinned ASV, never counted or fed to any ledger. Nothing here is customer code or data.
