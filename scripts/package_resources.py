#!/usr/bin/env python3
"""Build one ZIP package per resource in catalog/resources.json."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog" / "resources.json"
DIST = ROOT / "dist"
EXCLUDED_PARTS = {".git", "__pycache__", ".idea"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}

def safe_files(folder: Path):
    for path in sorted(folder.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(folder)
        if any(part in EXCLUDED_PARTS for part in rel.parts):
            continue
        if path.suffix.lower() in EXCLUDED_SUFFIXES or path.name.lower().endswith(".log"):
            continue
        yield path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--resource", help="Package only this resource ID")
    args = parser.parse_args()
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    resources = data["resources"]
    if args.resource:
        resources = [r for r in resources if r["id"] == args.resource]
        if not resources:
            raise SystemExit(f"Unknown resource ID: {args.resource}")
        if resources[0].get("release_status") != "approved-existing-licence":
            raise SystemExit(f"Resource {args.resource} is on hold pending rights clearance.")
    else:
        resources = [r for r in resources if r.get("release_status") == "approved-existing-licence"]

    DIST.mkdir(exist_ok=True)
    for resource in resources:
        source = (ROOT / resource["source_path"]).resolve()
        if ROOT.resolve() not in source.parents or not source.is_dir():
            raise SystemExit(f"Invalid or missing source_path for {resource['id']}: {resource['source_path']}")
        target = DIST / f"{resource['id']}.zip"
        metadata = {
            "id": resource["id"], "title": resource["title"],
            "kind": resource["kind"], "source_path": resource["source_path"],
            "summary": resource["summary"],
            "research_directions": resource.get("research_directions", []),
            "technologies": resource.get("technologies", []),
            "licensing": resource.get("licensing", {}),
            "catalogue_version": data.get("catalogue_version", "unknown"),
            "release_status": resource.get("release_status", "hold-pending-clearance")
        }
        with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            for file in safe_files(source):
                archive.write(file, Path(resource["source_path"]) / file.relative_to(source))
            archive.writestr(
                str(Path(resource["source_path"]) / "RADARMIMO-RESOURCE.json"),
                json.dumps(metadata, ensure_ascii=False, indent=2)
            )
        print(f"Created {target.name} ({target.stat().st_size:,} bytes)")

if __name__ == "__main__":
    main()
