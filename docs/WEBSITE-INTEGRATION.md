# Website integration notes

The JSON files in `catalog/` are the source of truth for the public catalogue metadata.

## Recommended WordPress model

Use two content types:
- **Project**: title, summary, project type, research directions, technologies, status, related resources and publications.
- **Resource**: title, summary, resource kind, project relationships, research directions, technologies, requirements, version, citation, licence/access status and download URL.

Taxonomies should be reusable and editable:
- Research direction
- Technology/platform
- Resource type
- Availability/licensing status

A Project can have many Resources. A Resource can be associated with multiple Projects and multiple taxonomy terms.

## Download links

After a GitHub Release is created, each ZIP is available as a release asset. Use the release asset URL as the Resource download URL. Do not hard-code a URL until the release exists. The catalogue's `id` is the stable key for matching WordPress records to GitHub assets.

## Important implementation detail

Do not make the website infer permission from a resource's public visibility. Display the `licensing` status and access terms from the catalogue. `pending-clearance` items should not be advertised as cleared for download/use until the rights review is complete.
