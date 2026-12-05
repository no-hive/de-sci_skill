# Curated opportunity catalog

The catalog intentionally starts empty. Copy opportunity.template.json, fill it and append the object to opportunities.json. The template is not a real opportunity and must not enter the catalog unchanged.

Use stable unique IDs. kind: funding, infrastructure, data, publishing, community, collaboration, equipment, other. status: open, active, upcoming, closed, inactive, unknown. Use ISO 8601 dates and timestamps; record deadline timezone explicitly. Null means unknown or not applicable, explained in notes. Empty countries never implies worldwide: set geography_scope to worldwide, restricted or unknown. Separate general organizations from specific dated calls.

Every actionable claim needs a source object: {"url":"https://official.example/path","claim":"eligibility / deadline / availability / terms","checked_at":"ISO timestamp","publisher":"name"}. Prefer primary sources. Never invent dates or requirements. Verification means reading the relevant content, not checking HTTP status.

Review open calls weekly and again before recommendation; review ongoing services monthly. These are maintainer defaults, not guarantees. Past deadlines override an old open label. Archive closed records by changing status rather than deleting provenance. Conflicts require notes and unknown status until resolved.

Only the maintainer selects and approves catalog additions. Web-discovered suggestions remain outside the curated catalog until approved. No user or laboratory private data belongs here.

