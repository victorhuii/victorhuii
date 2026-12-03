# Demo hosting and deployment readiness

[Project catalog](CATALOG.md) · [Editable registry](projects.json) · [Hosting audit and proof](docs/HOSTING_AUDIT.md)

## What is ready

Two existing Pages frontends responded HTTP 200: [MarsTerrain](https://mars-rover-terrain-segmentation.pages.dev/) and [MissionGuard](https://spacecraft-anomaly-project.pages.dev/). MissionGuard’s Render `/health`, `/channels` and `/models` endpoints responded successfully; its data responses allow the exact Pages origin through CORS. A health check does not establish uninterrupted service or browser/device correctness.

8 projects now have working interactive applications: [Tech Stock Lab](https://tech-stock-lab.pages.dev), [MarsTerrain](https://mars-rover-terrain-segmentation.pages.dev), [MissionGuard](https://spacecraft-anomaly-project.pages.dev), [Digit Sequence CNN](https://digit-sequence-cnn.pages.dev), [Boston Housing Lab](https://boston-housing-lab.pages.dev), [Cross-language Search](https://cross-language-search.pages.dev), [Disaster Message Lab](https://disaster-message-lab.pages.dev), [Echo Canvas Lab](https://echo-canvas-lab.pages.dev). Thirteen sites serve recorded evidence or walkthroughs, and three provide interactive native-core browser labs.

## Recorded retrieval walkthroughs

| Project | Walkthrough | Arbitrary queries |
| --- | --- | --- |
| GridCrosswalk | [FERC mapping review](https://gridcrosswalk.pages.dev) | [Local Python, SQLite, and stdio MCP](https://github.com/victorhuii/gridcrosswalk/blob/main/DEPLOYMENT.md) |
| SceneLedger | [Sentinel-2 snapshot replay](https://scene-ledger.pages.dev) | [Local Python, SQLite, Shapely, and stdio MCP](https://github.com/victorhuii/scene-ledger/blob/main/DEPLOYMENT.md) |
| Transit Reconcile | [Archived MBTA case review](https://transit-reconcile.pages.dev) | [Local Python, DuckDB, and stdio MCP](https://github.com/victorhuii/transit-reconcile/blob/main/DEPLOYMENT.md) |

Cloudflare Pages serves recorded cases and measured results. Each project contains a verified local install and a read-only MCP interface.

## Pages alone

- **MarsTerrain:** browser ONNX inference; already deployed.
- **Echo Canvas:** geometry, editing, workers and audio stay in the browser; deployed.
- **Recorded-result demos for the other research projects:** static figures, source links, engineering choices and evaluation limits. These need no server when published in this explicitly limited mode.

## Full interactive application requirements

| Project | Public demo mode | Full application backend | Setup |
| --- | --- | --- | --- |
| Exchange Matching Engine | [Recorded demo](https://exchange-matching-engine.pages.dev) | Python HTTP bridge plus compiled C++20 engine | [Guide](https://github.com/victorhuii/exchange-matching-engine/blob/main/docs/DEPLOYMENT.md) |
| Market Data Replay | [Recorded demo](https://market-data-replay.pages.dev) | None for the report; a native C++ job runner for uploaded captures | [Guide](https://github.com/victorhuii/market-data-replay/blob/main/docs/DEPLOYMENT.md) |
| Walk-Forward Lab | [Recorded demo](https://walk-forward-lab.pages.dev) | None for the report; Python batch worker for new studies | [Guide](https://github.com/victorhuii/walk-forward-lab/blob/main/docs/DEPLOYMENT.md) |
| MarketLab | [Recorded demo](https://market-research-lab.pages.dev) | Python research/exchange service | [Guide](https://github.com/victorhuii/market-research-lab/blob/main/docs/DEPLOYMENT.md) |
| Portfolio Risk Engine | [Recorded demo](https://portfolio-risk-engine-a7b.pages.dev) | None for the report; Python/NumPy API for custom portfolios | [Guide](https://github.com/victorhuii/portfolio-risk-engine/blob/main/docs/DEPLOYMENT.md) |
| Optimal Execution Lab | [Recorded demo](https://optimal-execution-lab.pages.dev) | None for the report; Python/NumPy compute API for custom inputs | [Guide](https://github.com/victorhuii/optimal-execution-lab/blob/main/docs/DEPLOYMENT.md) |
| American Option Engine | [Recorded demo](https://american-option-engine.pages.dev) | None for the report; compiled C++ pricing worker for custom inputs | [Guide](https://github.com/victorhuii/american-option-engine/blob/main/docs/DEPLOYMENT.md) |
| Tech Stock Lab | [Interactive app](https://tech-stock-lab.pages.dev) | None: date-range calculations run in the browser on hash-verified upstream snapshots | [Guide](https://github.com/victorhuii/tech-stock-lab/blob/main/docs/DEPLOYMENT.md) |
| Disclosure Radar | [Recorded demo](https://disclosure-radar.pages.dev) | Python service and scheduled refresh worker | [Guide](https://github.com/victorhuii/disclosure-radar/blob/main/docs/DEPLOYMENT.md) |
| MarsTerrain | [Live demo](https://mars-rover-terrain-segmentation.pages.dev/) | None: ONNX Runtime Web executes the frozen model in the browser | [Guide](https://github.com/victorhuii/Mars-Rover-Terrain-Segmentation/blob/main/docs/DEPLOYMENT.md) |
| MissionGuard | [Live demo](https://spacecraft-anomaly-project.pages.dev) | Existing FastAPI demo API; PyTorch only for full local research/inference | [Guide](https://github.com/victorhuii/Spacecraft-Anomaly-Project/blob/main/docs/DEPLOYMENT.md) |
| Digit Sequence CNN | [Interactive app](https://digit-sequence-cnn.pages.dev) | None: the complete frozen CNN evaluates example and uploaded strips in a browser worker | [Guide](https://github.com/victorhuii/digit-sequence-cnn/blob/main/docs/DEPLOYMENT.md) |
| Boston Housing Lab | [Interactive app](https://boston-housing-lab.pages.dev) | None: the frozen forest evaluates new inputs in the browser | [Guide](https://github.com/victorhuii/boston-housing-lab/blob/main/docs/DEPLOYMENT.md) |
| Cross-language Search | [Interactive app](https://cross-language-search.pages.dev) | None: full-collection BM25 and learned translation expansion execute in a browser worker | [Guide](https://github.com/victorhuii/cross-language-search/blob/main/docs/DEPLOYMENT.md) |
| Disaster Message Lab | [Interactive app](https://disaster-message-lab.pages.dev) | None: the frozen TF-IDF and 35 logistic models classify new messages in a browser worker | [Guide](https://github.com/victorhuii/disaster-message-lab/blob/main/docs/DEPLOYMENT.md) |
| Sentinel Workbench | [Recorded demo](https://sentinel-workbench-3ey.pages.dev) | Python scanner/workbench service for live scans and private notes | [Guide](https://github.com/victorhuii/sentinel-workbench/blob/main/workbench/docs/DEPLOYMENT.md) |
| Echo Canvas Lab | [Interactive app](https://echo-canvas-lab.pages.dev) | None: geometry worker and Web Audio run in the browser | [Guide](https://github.com/victorhuii/echo-canvas-lab/blob/main/docs/DEPLOYMENT.md) |
| CrossBeam Review | [Recorded demo](https://crossbeam-review.pages.dev) | Python PDF/import/export and review API | [Guide](https://github.com/victorhuii/crossbeam-review/blob/main/local_review/docs/DEPLOYMENT.md) |

## Production readiness boundary

The generated static bundles contain public project evidence or browser-local app code. They have explicit output directories, checked relative asset links, a real 404 page, security headers, file-size checks and lightweight build CI. They do not contain credentials, raw training data, executable Python pickles, databases or private uploads. Build steps do not train models or call paid services.

The original Python HTTP servers are designed for loopback/local use. They are **not marked ready for public service deployment**. Moving them to `0.0.0.0` does not add tenant isolation, authentication, process management, persistent storage, resource limits or backups. The per-project guides list the specific work required for full Internet-facing functionality. Native C++ jobs need suitable worker/container hosting; static Pages does not run those binaries. A Workers port requires separate implementation and validation.

Cross-language Search now serves attributed historical Wikipedia excerpts and derived index segments for browser retrieval; raw parallel text, relevance judgments and the executable pickle remain local. Disaster Message Lab now serves numeric fitted parameters with dataset-author attribution; raw messages, SQLite and the executable pickle remain local.

## Update the published demos

1. Authenticate locally with `npx wrangler login`, or connect the repository in the Cloudflare dashboard. Never paste a token into GitHub or the registry.
2. Follow the project guide’s exact root, build command and output directory. Each repository has `wrangler.jsonc`; its build uses only the listed public assets.
3. Deploy and check the **returned** HTTPS URL, assets, security headers and user paths. Keep the previous successful deployment available for rollback.
4. Add that verified URL to the project’s `live_demo` in `projects.json`, set `demo_status` to `Deployment verified by HTTP`, and keep `demo_kind` as `Recorded results` for report sites. The profile workflow refreshes the index automatically.

For Git-connected Pages, future pushes trigger builds. For direct uploads, publish a new build explicitly. The GitHub demo workflow validates and uploads a downloadable bundle; it does not itself authenticate to Cloudflare or deploy.

For the older 18 sites, browser visual QA and actual-device listening were unavailable during that earlier audit. The new native-core labs have separate actual Chrome checks described below. A static build or healthy API cannot establish those checks. Cloudflare publishing access was available and the 16 new direct-upload deployments completed. Future direct-upload updates still require an authenticated local session.

Sources: [Pages static HTML](https://developers.cloudflare.com/pages/framework-guides/deploy-anything/), [build configuration](https://developers.cloudflare.com/pages/configuration/build-configuration/), [headers](https://developers.cloudflare.com/pages/configuration/headers/), [asset limits](https://developers.cloudflare.com/pages/platform/limits/).

## Native infrastructure tools with live browser labs

The three native executables now each have a Cloudflare page running their original C core through WebAssembly. These are interactive inputs and computed results. They share parser/algorithm source with the native tools; the browser does not run POSIX listeners, threads or child processes.

| Project | Live lab | Native-only behavior | Evidence |
| --- | --- | --- | --- |
| Raw TCP HTTP Server | [Try HTTP/gzip](https://tcp-http-server.pages.dev) | TCP listener and pthread scheduling | [Proof and screenshots](https://github.com/victorhuii/tcp-http-server/blob/main/docs/PROOF.md) |
| RESP Cache | [Try cache commands](https://resp-cache.pages.dev) | Non-blocking poll/TCP loop and concurrent connections | [Proof and screenshots](https://github.com/victorhuii/resp-cache/blob/main/docs/PROOF.md) |
| Mini Unix Shell | [Try parsing and descriptor plans](https://unix-shell.pages.dev) | fork/exec, real pipes, descriptor operations and command execution | [Proof and screenshots](https://github.com/victorhuii/unix-shell/blob/main/docs/PROOF.md) |

All three were tested in real Chrome on desktop and a 390-pixel mobile viewport, in addition to 17 native integration tests and 23 C/WebAssembly behavior assertions. Browser CI repeats UI/core checks and uploads a static-site bundle and screenshots. Their Pages projects use direct upload; deploy changes explicitly using the per-project guide.

The catalog has 24 verified Cloudflare URLs across 8 interactive apps, 3 browser labs and 13 recorded demos. See each project’s setup guide for its live local functionality.
