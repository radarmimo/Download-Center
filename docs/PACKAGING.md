# Individual resource packages

The repository retains its original source directories for compatibility. `scripts/package_resources.py` reads `catalog/resources.json` and creates one ZIP per resource, using each record's `source_path`.

## Run locally

```bash
python scripts/package_resources.py
```

The ZIP files are written to `dist/`. The package builder also includes a small `RADARMIMO-RESOURCE.json` metadata file inside each ZIP.

Only resources marked `release_status: approved-existing-licence` are included in public Release assets. Resources marked `hold-pending-clearance` remain listed in the catalogue but are not attached to releases until their rights and permissions have been reviewed. The `--resource` option also refuses to package a held resource.

## Create a GitHub Release

After committing catalogue/source updates, create a version tag:

```bash
git tag catalog-v1.0.0
git push origin catalog-v1.0.0
```

The workflow `.github/workflows/package-resources.yml` builds all resource ZIPs and attaches them to a GitHub Release. Users can then download only the resource they need.

## Adding a multi-component instrument

For a project containing, for example, PCB design, firmware, Python, MATLAB, SDR and mmWave components:
- Create one project record in `catalog/projects.json`.
- Add separate resource records for each independently downloadable component.
- Each component points to its own `source_path`.
- A future `complete-bundle` resource can point to a dedicated folder containing the complete, tested system package.

This keeps project identity unified while allowing individual component downloads.
