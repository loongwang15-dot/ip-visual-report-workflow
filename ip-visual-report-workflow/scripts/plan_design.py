"""Prepare a real project work order for the original IP design workflows."""

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import BadZipFile, ZipFile


CONFIG = Path(__file__).resolve().parent.parent / "assets" / "design-capabilities.json"


def verify_sources(catalog, source_dir):
    recorded = {}
    digests = {}
    for key, source in catalog.items():
        path = source_dir / source["file"]
        receipt = {**source, "path": str(path), "status": "source-missing"}
        recorded[key] = receipt
        if not path.is_file():
            continue
        try:
            if path not in digests:
                digest = hashlib.sha256()
                with path.open("rb") as stream:
                    for block in iter(lambda: stream.read(1024 * 1024), b""):
                        digest.update(block)
                digests[path] = digest.hexdigest()
            if digests[path] != source["sha256"]:
                receipt["status"] = "source-hash-mismatch"
                continue
            if source.get("entry"):
                with ZipFile(path) as archive:
                    archive.getinfo(source["entry"])
            receipt["status"] = "source-verified"
        except (OSError, BadZipFile, KeyError):
            receipt["status"] = "source-unreadable"
    return recorded


def asset_paths(values, root, label, *, multiple=False):
    if not isinstance(values, dict):
        raise ValueError(f"{label} must be an object")
    result = {}
    for key, value in values.items():
        paths = value if multiple else [value]
        if not isinstance(paths, list) or not paths or any(
            not isinstance(path, str) or not path.strip() for path in paths
        ):
            raise ValueError(f"{label}.{key} must name actual files")
        result[key] = [root / path for path in paths]
    return result


def plan(project_file, source_dir):
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    project = json.loads(project_file.read_text(encoding="utf-8-sig"))
    root = (project_file.parent / project.get("project_root", ".")).resolve()
    inputs = asset_paths(project.get("inputs", {}), root, "inputs")
    results = asset_paths(project.get("reviewed_outputs", {}), root, "reviewed_outputs", multiple=True)
    references = asset_paths(project.get("stage_references", {}), root, "stage_references", multiple=True)
    if "confirmed_cover" in project:
        results["cover"] = asset_paths({"cover": project["confirmed_cover"]}, root, "confirmed_cover")["cover"]
    reviewed = {key for key, paths in results.items() if all(path.is_file() for path in paths)}
    sources = verify_sources(config["source_packages"], source_dir.resolve())
    stages = {stage["id"]: stage for stage in config["stages"]}
    requested = project.get("scope", [key for key in stages if key != "animation"])
    if not isinstance(requested, list) or any(not isinstance(key, str) for key in requested):
        raise ValueError("scope must list stage IDs")
    unknown = (set(requested) | results.keys() | references.keys()) - stages.keys()
    if unknown:
        raise ValueError(f"Unknown stage IDs: {', '.join(sorted(unknown))}")
    active = set(requested)
    for stage in reversed(list(stages.values())):
        if stage["id"] in active and stage["id"] not in reviewed:
            active.update(stage["depends"])
    work_order = []
    by_stage = {}
    for key, stage in stages.items():
        if key not in active:
            continue
        outputs = results.get(key, [])
        stage_refs = references.get(key, [])
        missing_sources = [name for name in stage["sources"] if sources[name]["status"] != "source-verified"]
        missing_inputs = [
            role for role in stage["inputs"]
            if (key not in reviewed or key == "identity") and (not inputs.get(role) or not inputs[role][0].is_file())
        ]
        missing_refs = [str(path) for path in stage_refs if not path.is_file()]
        missing_outputs = [str(path) for path in outputs if not path.is_file()]
        waiting = [
            name for name in stage["depends"]
            if key not in reviewed and by_stage[name]["state"] != "review-recorded"
        ]
        attested = key in reviewed
        state = "review-recorded" if attested else "ready-for-design"
        if missing_outputs or missing_inputs or missing_refs:
            state = "asset-missing"
        elif missing_sources and not attested:
            state = "source-blocked"
        elif waiting and not attested:
            state = "waiting-for-preceding-stage"
        elif key == "curation" and not attested and not stage_refs:
            state = "waiting-for-curation-assets"
        order = {
            "id": key,
            "name": stage["name"],
            "method": f"references/design-playbook.md#{stage['method']}",
            "state": state,
            "source_ids": stage["sources"],
            "missing_sources": missing_sources,
            "missing_inputs": missing_inputs,
            "missing_references": missing_refs,
            "missing_reviewed_outputs": missing_outputs,
            "waiting_for": waiting,
            "inputs": {role: str(inputs[role][0]) for role in stage["inputs"] if role in inputs},
            "local_references": [str(path) for path in stage_refs],
            "confirmed_cover": str(results["cover"][0]) if "cover" in reviewed and (key == "cover" or "cover" in stage["depends"]) else None,
            "reviewed_outputs": [str(path) for path in outputs],
        }
        by_stage[key] = order
        work_order.append(order)
    return {
        "version": config["version"],
        "project": str(root),
        "sources": sources,
        "stages": work_order,
        "execution": "planning-only",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Read a project design brief manifest")
    parser.add_argument("--source-dir", type=Path, default=CONFIG.parent.parent / "sources",
                        help="Resolve the original source packages; defaults to this Skill's sources folder")
    args = parser.parse_args()
    try:
        result = plan(args.project, args.source_dir)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(any(stage["state"] in {"asset-missing", "source-blocked"} for stage in result["stages"])) * 2


if __name__ == "__main__":
    raise SystemExit(main())
