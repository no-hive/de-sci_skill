# DeSci Navigator

A practical guide from a scientist's research needs to decentralized science opportunities.

[Landing page](https://no-hive.github.io/de-sci_skill/) · [Skill](SKILL.md) · [Opportunity template](sources/opportunity.template.json) · [Catalog guide](sources/README.md)

The curated catalog is intentionally empty. Maintainer-selected opportunities can be added later. The skill already defines intake, eligibility gates, verification, comparison and application preparation.

## Use
Download the repository ZIP from Code → Download ZIP. For native skills, package SKILL.md, references/ and sources/ together using the target product's documented upload layout. A standalone SKILL.md loses its supporting files. See adapters/ for instructions. No account credentials or wallet are required to use these instructions.

For a browser-only chat use docs/portable-guide.md as context. This is a compact fallback and does not install a native skill. Web access is required to verify current opportunities. Uploaded packages are snapshots; reinstall after updates.

## Maintain
Edit sources/opportunities.json using the template and source guide. Keep references separate from catalog records. Record changes in CHANGELOG.md. Run manual evaluations in evals/ before releasing changed behavior. MIT applies to repository content; linked third-party sources retain their rights.

## Publish this site
In Settings → Pages choose Deploy from a branch, main, /docs and Save. The site is static HTML/CSS/JS from this same repository. No build dependencies or secrets. The URL above becomes available after GitHub Pages deployment. Relative links support the repository subpath.

## Layout
SKILL.md is the entry point; references/ holds workflows; sources/ holds the empty catalog and template; adapters/ holds product setup notes; evals/ holds scenarios; docs/ is the website. No automatic applications, transactions or background monitoring.

