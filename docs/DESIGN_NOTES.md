# Profile design

The profile is a GitHub-native index: one JSON registry, two generated Markdown views and two small static SVG headers. Python’s standard library handles generation and validation. There is no frontend build, analytics service, external badge service or paid API.

## Reference review

The supplied [first Reel](https://www.instagram.com/reels/Dayxg4FImIV/) cover shows the `Houria-hs` GitHub profile. The cover and [public profile repository](https://github.com/Houria-hs/Houria-hs) were inspectable; the full video was not. Its useful hierarchy is a visual header, a short identity statement, then grouped information. Its animated header, badges, skill grids and activity widgets are presentation choices, not evidence of project quality.

The supplied [second Reel](https://www.instagram.com/reels/Df5LQltONCq/) cover contains the text “GitHub profiles can’t look good” and a person. It does not show enough of a profile to support a specific layout analysis. The full video and creator’s complete profile could not be verified. No claim is made about details hidden in either video.

This profile borrows the general hierarchy, with original restrained header art and project evidence in place of decorative widgets. No assets or copy were taken from the references.

## Decisions

| Choice | Reason | Tradeoff |
| --- | --- | --- |
| Six selected projects | Give a reviewer a short entry point across systems, quant and ML | Selection is editorial rather than a claim that the other work is less valid |
| Categorized full catalog | Keep all 18 curated technical projects discoverable | Personal and legacy repositories remain outside the curated list |
| JSON as source of truth | Allow GitHub web editing and future website reuse without maintaining two descriptions | This is a registry, not a query database; browser Find handles simple search |
| Existing source-repository images | Reuse real screenshots and labeled result figures without copies drifting | Source paths on `main` must remain valid |
| Explicit ownership and limits | Separate original implementation, educational studies and fork extensions | A little more text than a pure visual gallery |
| Static light/dark headers | Keep a clear identity with off-white, navy and teal | No animation or live activity counters |
| Generated Markdown | Render directly in a username-matching GitHub profile repository | GitHub controls table rendering and mobile layout |
| Minimal CI | Validate and refresh the index without training models or fetching data | Adding a project still requires checking its evidence and links |

## Publishing and verification

GitHub displays the root README from a public repository named after the account: [profile README documentation](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme). Linked architecture documents use [GitHub-supported Mermaid diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams).

The selected-work gallery is part of the README. It does not modify GitHub’s separate native pinned-repository controls. Documentation checks confirm paths, image assets and generated output; they do not imply a new model evaluation, browser screenshot session or live-demo uptime check.
