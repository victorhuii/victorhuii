# Update the portfolio

`projects.json` is the single source of truth. `README.md` and `CATALOG.md` are generated; edit the registry rather than those pages.

## Quick update on GitHub

1. Open [projects.json](projects.json) and select the pencil icon.
2. Edit a summary, stack, evidence statement, or document/image path. Add a project by copying one complete entry and changing its fields.
3. Commit to `main` with a short lowercase message, such as `update project evidence`.
4. The **Project catalog** workflow validates the registry and refreshes both pages. Open the Actions tab if it reports an error.

New images and documentation must already be committed in the linked project repository. Paths are relative to that repository’s `main` branch, use `/`, and are case-sensitive. Images remain in their source repositories, so updating an existing image does not require copying it here.

The profile leads with four featured projects, then lists every remaining registered project by category. Screenshots, detailed evidence and limitations stay in CATALOG.md. Set or remove `featured` to change the highlights; all projects remain visible on the profile.

## Fields

| Field | What to enter |
| --- | --- |
| `repo` | Repository name under `victorhuii`; no URL |
| `title`, `summary` | Short display name and concrete implementation description |
| `category` | `Data Science`, `Software Engineering`, or `Quant` |
| `stack` | Array of the main implementation technologies |
| `ownership` | Original implementation, independent educational study/recreation, or attributed fork extension |
| `evidence` | What was actually measured or checked; name the population and units where relevant |
| `limitation` | A material boundary a reviewer should know |
| `image`, `image_kind` | Existing image path and an honest label such as “Actual interface screenshot” or “Generated result figure” |
| `image_credit` | Optional credit when imagery requires it |
| `architecture`, `decisions`, `portfolio` | Existing Markdown paths in the project repository |
| `featured` | Optional unique rank from 1 through 6; omit for the compact categorized list |
| `deployment` | Deployment guide path in the project repository |
| `demo_kind`, `demo_status` | Interactive app, recorded results, or native tool; precise live/prepared status |
| `live_demo` | Optional HTTPS URL; omit unless there is a deployed demo |

Do not add credentials, private data, unverified achievements, unsupported model claims, or copied assets without the required permission. Keep upstream authorship and dataset attribution in each project’s README. A displayed demo link is not a guarantee that a free backend is awake.

## Local update

Python 3.11 or later; no package installation or API keys are required.

```sh
python3 scripts/build.py
python3 -m unittest discover -s tests -v
python3 scripts/build.py --check
git add projects.json README.md CATALOG.md
git commit -m "update project catalog"
git push
```

The generator validates schema, unique repository names, safe relative paths and featured ranks. It does not fetch remote repositories or verify their claims. Before adding a project, open its linked documents and preview image yourself. Pull requests validate the rendered output in memory; main-branch updates regenerate it automatically using GitHub’s built-in token. No personal token is stored here.

## Reuse on a website

Read the public `projects.json` as data. Repository URLs follow `https://github.com/victorhuii/{repo}` and raw image URLs follow `https://raw.githubusercontent.com/victorhuii/{repo}/main/{image}`. Cache that response rather than requesting it for every card. A small JSON registry keeps the portfolio portable without a hosted database.

## Public repository directory

Run `python3 scripts/update_repositories.py` to refresh `repositories.json` and `REPOSITORIES.md` from public GitHub metadata. No credentials or private repositories are used. Run with `--check` to verify the saved directory offline. The detailed project case studies remain in `projects.json`.
