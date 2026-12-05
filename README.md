# DeSci Navigator

A practical guide from a scientist's research needs to decentralized science opportunities.

[Landing page](https://no-hive.github.io/de-sci_skill/) · [Skill](SKILL.md) · [Opportunity template](sources/opportunity.template.json) · [Catalog guide](sources/README.md)

The curated catalog is intentionally empty. Maintainer-selected opportunities can be added later. The skill already defines intake, eligibility gates, verification, comparison and application preparation.

## Install
Use the agent selector on the landing page, or follow adapters/. Download docs/downloads/desci-navigator.zip for root-layout imports or docs/downloads/desci-navigator-claude.zip for Claude's folder-layout upload. Packages include SKILL.md, references/, sources/ and MIT LICENSE. No chat prompt fallback is supplied.

Run python3 scripts/package_skill.py after changing the skill or catalog to refresh website downloads. Uploaded packages are snapshots. Web tools are needed to verify current opportunities. Product access and workspace policies apply; exact steps may change.

## Maintain
Edit sources/opportunities.json using the template and source guide. Keep references separate from catalog records. Record changes in CHANGELOG.md. Run manual evaluations in evals/ before releasing changed behavior. MIT applies to repository content; linked third-party sources retain their rights.

## Publish this site
In Settings → Pages choose Deploy from a branch, main, /docs and Save. The site is static HTML/CSS/JS from this same repository. No build dependencies or secrets. The URL above becomes available after GitHub Pages deployment. Relative links support the repository subpath.

## Layout
SKILL.md is the entry point; references/ holds workflows; sources/ holds the empty catalog and template; adapters/ holds product setup notes; evals/ holds scenarios; docs/ is the website. No automatic applications, transactions or background monitoring.

