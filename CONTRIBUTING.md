# Contributing

Thank you for helping scientists find useful decentralized science opportunities. Contributions are reviewed by the maintainers. Please write in English and submit only public information. Do not share personal data, private research, credentials, wallet seed phrases, or unpublished results.

## Choose a contribution

- **Improve the skill:** suggest a change to the matching workflow, explanations, safety, accessibility, or documentation using the [skill improvement form](https://github.com/no-hive/de-sci_skill/issues/new?template=skill-improvement.yml).
- **Add or revise an opportunity:** use the [opportunity form](https://github.com/no-hive/de-sci_skill/issues/new?template=opportunity.yml) to submit the details without editing JSON. Use one form for each distinct opportunity, program, or use, even if they belong to the same organization. You can also report an opportunity that has closed or become inactive.

The forms create **public GitHub issues**. They do not automatically create files, commits, or pull requests. Maintainers review the evidence, may ask questions, and can create or request a pull request. A suggestion is not a promise of inclusion. Pull requests are welcome if you prefer to make the changes yourself.

## Make an opportunity pull request

1. Fork the repository and create a branch.
2. Copy `sources/opportunity.template.json` to `sources/opportunities/<id>.json` for a new opportunity, or edit the existing JSON file for a revision. Keep IDs unique and use a lowercase hyphenated file name matching the ID. Record one opportunity per file.
3. Fill the fields in English using the [catalog guide](sources/README.md). Use official sources where possible, identify what each source supports, and mark unknown facts as unknown. Include public contact channels only. Separate source dates, the verification date, and the latest observed project activity. A project update does not establish that a particular program is open.
4. From the repository root run:

   ```bash
   python3 scripts/build_catalog_index.py
   python3 scripts/package_skill.py
   ```

5. Commit the changed record, regenerated `sources/index.json` and both files under `docs/downloads/`. Open a pull request and link any related issue. Explain the changes and cite sources.

For a skill improvement, update the relevant instructions or references, rebuild the skill packages with `python3 scripts/package_skill.py`, and describe an example of the changed behavior in your PR. Site-only changes do not require repackaging the skill.

## Pull request templates

GitHub provides a default PR template. To use a focused template, first create a branch and open its compare page, then append the corresponding query parameter to the compare URL (use `&` instead of `?` if the URL already has a query string):

- Skill improvement: `?template=skill-improvement.md`
- Opportunity addition or revision: `?template=opportunity.md`

GitHub does not automatically offer a dropdown for these multiple PR templates. Choose the parameter yourself or use the default PR template. Contributors using the issue forms do not need to create a PR.

## Maintainer review

Check primary sources and each claim, eligibility, geography, status, deadlines, contacts, costs, wallet and token requirements, data and IP terms. Record the date checked separately from each source's publication or update date and the latest observed project activity. Keep unresolved information unknown. Rebuild the index and packages after accepting catalog changes. Close or mark outdated records without erasing useful provenance; never auto-merge an unreviewed submission.
