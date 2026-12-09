# Catalogue data

- `projects.json`: project/system records.
- `resources.json`: independently discoverable and downloadable resources.
- `vocabulary.json`: initial controlled vocabulary for research directions, technologies and resource kinds.
- `schemas/`: JSON Schemas for project and resource records.

Stable IDs are URL-safe slugs. Keep them stable when titles change. `source_path` is repository-relative and is used by the package builder. Do not change it without updating the source folder and checking the package workflow.
