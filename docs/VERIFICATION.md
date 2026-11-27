# Verification

This update changes project documentation and the profile index. It does not retrain models, regenerate project results, or establish live-demo uptime.

- Registry: 18 unique repositories across four categories; six selected projects.
- Generator: eight unit tests cover required fields, unsafe paths/Markdown, duplicate names/ranks, HTTPS URLs, complete links, categories and deterministic output.
- Documentation: checked source image PNGs, navigation links, architecture/decision links and source-map paths in all 18 prepared repositories.
- Existing behavior: matching-engine, MarketLab, five educational labs, Sentinel workbench, CrossBeam local review and Echo Canvas checks passed. Local HTTP tests required loopback permission; Echo’s locked DOM test dependency was installed in the temporary checkout.
- Images: reused existing screenshots and labeled generated result figures. No new browser screenshots were produced for this update.
- References: inspected Reel covers and the matching first public GitHub profile; full Instagram videos were unavailable. See [design notes](DESIGN_NOTES.md).

The publishing audit verifies the committed registry paths against GitHub, including image files and repository descriptions. The profile CI independently validates and regenerates the pages. These checks verify documentation delivery; project-specific evaluation claims remain in each linked evidence document.
