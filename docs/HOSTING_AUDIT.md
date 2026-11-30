# Hosting evidence

All 21 catalog repositories are public and have nonempty GitHub descriptions. Their Cloudflare pages, demo images, architecture, design-choice and portfolio-document URLs responded HTTP 200 during this audit. [Machine-readable observations](hosting-audit.json) record response sizes, hashes and URLs.

Eight sites are full interactive apps, three are interactive C/WebAssembly labs, and ten remain recorded-result pages. The last group still needs the work listed in [deployment requirements](../DEPLOYMENTS.md) before it can be called a full hosted application.

The three new infrastructure pages additionally passed actual Chrome interaction checks on their public Cloudflare URLs. Their native and browser CI jobs passed. Deployed WASM/runtime/proof/log hashes matched the local build, and their CSP permits WebAssembly while restricting script and worker origins. Desktop/mobile screenshots and test source are linked from each proof page.

| Project | Cloudflare | Mode | Repository evidence |
| --- | --- | --- | --- |
| Exchange Matching Engine | [Open](https://exchange-matching-engine.pages.dev) | Recorded results | [Portfolio evidence](https://github.com/victorhuii/exchange-matching-engine/blob/main/docs/PORTFOLIO.md) |
| Market Data Replay | [Open](https://market-data-replay.pages.dev) | Recorded results | [Portfolio evidence](https://github.com/victorhuii/market-data-replay/blob/main/docs/PORTFOLIO.md) |
| Walk-Forward Lab | [Open](https://walk-forward-lab.pages.dev) | Recorded results | [Portfolio evidence](https://github.com/victorhuii/walk-forward-lab/blob/main/docs/PORTFOLIO.md) |
| MarketLab | [Open](https://market-research-lab.pages.dev) | Recorded results | [Portfolio evidence](https://github.com/victorhuii/market-research-lab/blob/main/docs/PORTFOLIO.md) |
| Portfolio Risk Engine | [Open](https://portfolio-risk-engine-a7b.pages.dev) | Recorded results | [Portfolio evidence](https://github.com/victorhuii/portfolio-risk-engine/blob/main/docs/PORTFOLIO.md) |
| Optimal Execution Lab | [Open](https://optimal-execution-lab.pages.dev) | Recorded results | [Portfolio evidence](https://github.com/victorhuii/optimal-execution-lab/blob/main/docs/PORTFOLIO.md) |
| American Option Engine | [Open](https://american-option-engine.pages.dev) | Recorded results | [Portfolio evidence](https://github.com/victorhuii/american-option-engine/blob/main/docs/PORTFOLIO.md) |
| Tech Stock Lab | [Open](https://tech-stock-lab.pages.dev) | Interactive app | [Portfolio evidence](https://github.com/victorhuii/tech-stock-lab/blob/main/docs/PORTFOLIO.md) |
| Disclosure Radar | [Open](https://disclosure-radar.pages.dev) | Recorded results | [Portfolio evidence](https://github.com/victorhuii/disclosure-radar/blob/main/docs/PORTFOLIO.md) |
| MarsTerrain | [Open](https://mars-rover-terrain-segmentation.pages.dev) | Interactive app | [Portfolio evidence](https://github.com/victorhuii/Mars-Rover-Terrain-Segmentation/blob/main/docs/portfolio.md) |
| MissionGuard | [Open](https://spacecraft-anomaly-project.pages.dev) | Interactive app | [Portfolio evidence](https://github.com/victorhuii/Spacecraft-Anomaly-Project/blob/main/README.md) |
| Digit Sequence CNN | [Open](https://digit-sequence-cnn.pages.dev) | Interactive app | [Portfolio evidence](https://github.com/victorhuii/digit-sequence-cnn/blob/main/docs/PORTFOLIO.md) |
| Boston Housing Lab | [Open](https://boston-housing-lab.pages.dev) | Interactive app | [Portfolio evidence](https://github.com/victorhuii/boston-housing-lab/blob/main/docs/PORTFOLIO.md) |
| Cross-language Search | [Open](https://cross-language-search.pages.dev) | Interactive app | [Portfolio evidence](https://github.com/victorhuii/cross-language-search/blob/main/docs/PORTFOLIO.md) |
| Disaster Message Lab | [Open](https://disaster-message-lab.pages.dev) | Interactive app | [Portfolio evidence](https://github.com/victorhuii/disaster-message-lab/blob/main/docs/PORTFOLIO.md) |
| Sentinel Workbench | [Open](https://sentinel-workbench-3ey.pages.dev) | Recorded results | [Portfolio evidence](https://github.com/victorhuii/sentinel-workbench/blob/main/workbench/docs/PORTFOLIO.md) |
| Echo Canvas Lab | [Open](https://echo-canvas-lab.pages.dev) | Interactive app | [Portfolio evidence](https://github.com/victorhuii/echo-canvas-lab/blob/main/docs/PORTFOLIO.md) |
| CrossBeam Review | [Open](https://crossbeam-review.pages.dev) | Recorded results | [Portfolio evidence](https://github.com/victorhuii/crossbeam-review/blob/main/local_review/docs/PORTFOLIO.md) |
| Raw TCP HTTP Server | [Open](https://tcp-http-server.pages.dev) | Native tool | [Tests and screenshots](https://github.com/victorhuii/tcp-http-server/blob/main/docs/PROOF.md) |
| RESP Cache | [Open](https://resp-cache.pages.dev) | Native tool | [Tests and screenshots](https://github.com/victorhuii/resp-cache/blob/main/docs/PROOF.md) |
| Mini Unix Shell | [Open](https://unix-shell.pages.dev) | Native tool | [Tests and screenshots](https://github.com/victorhuii/unix-shell/blob/main/docs/PROOF.md) |

Checks are point-in-time observations, not uptime, security or performance guarantees. Direct-upload deployments require an explicit publish after GitHub changes; the per-project guides document the commands.
