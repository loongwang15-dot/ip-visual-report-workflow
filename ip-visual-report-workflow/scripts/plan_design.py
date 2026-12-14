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


def fingerprint(d, normalize_example=False):
    files={}
    for p in d.rglob('*'):
        if not p.is_file() or '__pycache__' in p.parts or p.suffix=='.pyc':
            continue
        key=p.relative_to(d).as_posix()
        if normalize_example and key.startswith('examples/') and key.endswith('.md') and 'Σ' in key:
            try:
                fixed=key.encode('cp437').decode('utf-8')
                if fixed=='examples/两个表情的动作规划.md':
                    key=fixed
            except UnicodeError:
                pass
        if key in files:
            raise ValueError('Duplicate source path')
        files[key]=hashlib.sha256(p.read_bytes()).hexdigest()
    return hashlib.sha256('\n'.join(k+':'+files[k] for k in sorted(files)).encode()).hexdigest()


def current_source(key, ref, source_dir, skills_root):
    row={**ref, 'status':'source-missing'}
    if skills_root is not None:
        folder=skills_root/ref['name']
        entry=folder/'SKILL.md'
        row.update(path=str(entry),origin='local')
        if entry.is_file():
            try:
                row['actual_sha256']=fingerprint(folder,key=='animation')
                row['status']='source-verified' if row['actual_sha256'] in {ref['sha256'],ref.get('native_sha256')} else 'source-hash-mismatch'
            except (ValueError,OSError):
                row['status']='source-unreadable'
        return row
    path=source_dir/ref['file']
    row.update(path=str(path),origin='bundled')
    if not path.is_file():
        return row
    try:
        row['actual_archive_sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
        if row['actual_archive_sha256']!=ref['archive_sha256']:
            row['status']='source-hash-mismatch'
            return row
        with ZipFile(path) as archive:
            archive.getinfo(ref['entry'])
            if archive.testzip() is not None:
                raise BadZipFile('CRC mismatch')
        row['status']='source-verified'
    except (OSError,BadZipFile,KeyError):
        row['status']='source-unreadable'
    return row


def unpack_current(result, destination):
    """Extract only the requested, verified current sources into a fresh directory."""
    if result['edition']!='current':
        raise ValueError('Use --unpack-to with current only')
    if destination.exists() or destination.is_symlink():
        raise ValueError('Choose a new directory for --unpack-to')
    import tempfile
    needed={s for stage in result['stages'] for s in stage['source_ids']}
    bundled=[(k,v) for k,v in result['sources'].items() if k in needed and v.get('origin')=='bundled' and v['status']=='source-verified']
    if not bundled:
        return
    destination.parent.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        out=Path(tmp)/'work'
        out.mkdir()
        for k,v in bundled:
            from io import BytesIO
            content=Path(v['path']).read_bytes()
            if hashlib.sha256(content).hexdigest()!=v['archive_sha256']:
                raise ValueError('Changed archive')
            with ZipFile(BytesIO(content)) as z:
                for member in z.namelist():
                    p=Path(member)
                    if p.anchor or '..' in p.parts or '\\' in member or ':' in member or p.parts[0]!=v['name']:
                        raise ValueError('Invalid member')
                z.extractall(out)
            if fingerprint(out/v['name'])!=v['sha256']:
                raise ValueError('Extracted file mismatch: '+k)
            v['extracted_entry']=str(destination/v['entry'])
        if destination.exists() or destination.is_symlink():
            raise ValueError('Destination already exists')
        out.rename(destination)


def plan(project_file, source_dir, skills_root=None):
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
    edition = project.get('edition','current')
    if edition not in ('current','replay'):
        raise ValueError('edition must be current or replay')
    if edition=='current':
        local=json.loads((CONFIG.parent/'current-sources.json').read_text(encoding='utf-8'))
        for key, ref in local.items():
            sources[key]=current_source(key, ref, source_dir.resolve(), skills_root)
        # Standalone specialists have no dependency on the legacy coordinator.
        for stage in config['stages']:
            if stage['id'] in local:
                stage['sources']=[stage['id']]
    stages = {stage["id"]: stage for stage in config["stages"]}
    fallback = [key for key in stages if key != 'animation'] if edition=='replay' else ['identity','cover']
    requested = project.get('scope',fallback)
    if not requested:
        raise ValueError('scope cannot be empty')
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
        "version": "2.0.1",
        "edition": edition,
        "catalog_version": config["version"],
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
    parser.add_argument('--skills-root', type=Path, help='Verified local skill parent folder')
    parser.add_argument('--unpack-to',type=Path,help='Extract verified bundled specialists to a new working directory')
    args = parser.parse_args()
    try:
        if args.skills_root and args.unpack_to:
            raise ValueError('Use either --skills-root or --unpack-to')
        result = plan(args.project, args.source_dir, args.skills_root)
        if args.unpack_to:
            unpack_current(result,args.unpack_to.resolve())
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(any(stage["state"] in {"asset-missing", "source-blocked"} for stage in result["stages"])) * 2


if __name__ == "__main__":
    raise SystemExit(main())
