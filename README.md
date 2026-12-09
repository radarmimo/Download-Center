# RadarMIMO Download Center

The RadarMIMO Download Center provides independently discoverable research software, applications, course materials, tutorials and presentations. The catalogue is designed around **projects and resources**, rather than only programming languages or file formats.

**Website:** https://radarmimo.com/  
**Repository:** https://github.com/radarmimo/Download-Center

## Find resources

- **Research code and software:** browse `MATLAB/`, `Python/` and `Qt C++/`.
- **Courses:** browse `Short Courses/`.
- **Talks:** browse `Talks/`.
- **Tutorials:** browse `Tutorials/`.
- **Machine-readable catalogue:** [`catalog/resources.json`](catalog/resources.json).
- **Project index:** [`catalog/projects.json`](catalog/projects.json).

The catalogue describes each resource's topic, technology, source folder, use instructions and licensing-review status. A resource can be connected to several research directions and technologies without duplicating its files.

## Download one resource (without cloning everything)

1. Open the resource's source folder in GitHub and use **Code → Download ZIP** only if you want the complete repository snapshot; or
2. Use the individual ZIP attached to a [RadarMIMO Download Center GitHub Release](https://github.com/radarmimo/Download-Center/releases).

To generate a release containing one ZIP per catalogue resource, create and push a tag such as:

```bash
git tag catalog-v1.0.0
git push origin catalog-v1.0.0
```

The GitHub Actions workflow packages resources marked `approved-existing-licence` in `catalog/resources.json` and attaches each package to a GitHub Release. Resources marked `hold-pending-clearance` remain in the catalogue but are not released as downloadable ZIP assets until rights are cleared. See [Packaging guide](docs/PACKAGING.md).

## Repository organization

The current source folders are intentionally retained to preserve existing GitHub paths and reduce migration risk. The catalogue provides the new project-centric discovery layer; files can be moved into a normalized folder structure later, after the website and external links have been migrated.

```text
.
├── MATLAB/                 # Research code and simulation packages
├── Python/                 # Python applications and research code
├── Qt C++/                 # C++/Qt applications
├── Short Courses/          # Course slides, code and exercises
├── Talks/                  # Talk presentations
├── Tutorials/              # Tutorial presentations
├── catalog/
│   ├── projects.json       # Project-level records
│   ├── resources.json      # Downloadable resource records
│   └── schemas/            # Metadata schemas
├── docs/                   # Contribution and packaging guidance
├── scripts/                # Release package builder
└── .github/workflows/      # GitHub Actions automation
```

## How to cite and use

Read the README and licence notice inside each resource before use. Cite the associated paper and acknowledge the authors/contributors. Do not assume that a copyright notice alone grants permission to use, modify or redistribute a resource.

The RadarMIMO academic-use policy is described in [`LICENSING-POLICY.md`](LICENSING-POLICY.md). The policy is a repository-level direction; it does not override an existing licence or grant rights that RadarMIMO or the University does not own.

## Adding a new project or resource

Use the templates in `docs/templates/`. Add a record to `catalog/projects.json` and/or `catalog/resources.json`. A single project can include MATLAB, Python, SDR, mmWave, PCB, firmware, mechanical design, datasets and documentation resources. Each component can be packaged separately, while the project can also be offered as a complete bundle in a future release.

Before publishing, check ownership, co-authors, funder agreements, University approval, third-party material and dependencies. See `CONTRIBUTING.md`.

## Important

This repository is a research and education resource. Hardware/software packages may require specific devices, SDKs, toolboxes or third-party software. Review the resource README for requirements and safety considerations. No package is represented as production-ready unless its own documentation explicitly says so.
