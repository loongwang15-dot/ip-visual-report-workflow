"""Plan and assemble an IP report from finished PNGs and art-directed backdrops."""
import argparse
from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO
import json
from os import path as filesystem_path
from pathlib import Path, PureWindowsPath
import tempfile

from PIL import Image

PROFILE = Path(__file__).resolve().parent.parent / "assets" / "accepted-report-v1.json"
COVER_EXTENSIONS = {"PNG": ".png", "WEBP": ".webp", "JPEG": ".jpg"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def load_profile(path):
    profile = read_json(path)
    width, height = profile["size"]
    if type(width) is not int or type(height) is not int or min(width, height) <= 0 or width * 9 != height * 16:
        raise ValueError("report profile needs a positive 16:9 pixel size")
    pages = profile["pages"]
    if not isinstance(pages, list) or not pages or not isinstance(profile["id"], str) or not profile["id"]:
        raise ValueError("report profile needs an ID and a sequence of pages")
    ids, filenames = set(), set()
    specialists = profile.get("specialists", {})
    for page in pages:
        ident, name, kind = page["id"], page["filename"], page["kind"]
        if not isinstance(ident, str) or not ident.strip() or ident in ids:
            raise ValueError("report profile needs unique non-empty page IDs")
        if not isinstance(name, str) or not name.lower().endswith(".png") or any(c in name for c in '/\\:*?"<>|'):
            raise ValueError(f"{ident}: use a plain PNG output filename")
        reserved = getattr(filesystem_path, "isreserved", lambda filename: PureWindowsPath(filename).is_reserved())
        if reserved(name):
            raise ValueError(f"{ident}: use a plain PNG output filename")
        if name.casefold() in filenames:
            raise ValueError(f"{ident}: duplicate report output filename")
        if "boxes" in page:
            supported = page.get("reuse_originals") is True or kind == "expression" or kind in specialists
            if not isinstance(page["boxes"], list) or not page["boxes"] or not supported:
                raise ValueError(f"{ident}: curation requires boxes and a matching design source")
        if page.get("preserve_original") and (kind != "confirmed-cover" or "boxes" in page):
            raise ValueError(f"{ident}: source encoding preservation applies to a complete confirmed cover")
        ids.add(ident)
        filenames.add(name.casefold())
    return profile


@dataclass(frozen=True)
class Asset:
    path: Path
    data: bytes
    digest: str
    size: tuple[int, int]
    format: str
    record: dict

    def image(self):
        with Image.open(BytesIO(self.data)) as original:
            return original.convert("RGB")


def resolved_asset(assets, identifier, root, kind, loaded):
    if not isinstance(identifier, str) or identifier not in assets:
        raise ValueError(f"missing asset {identifier!r}")
    record = assets[identifier]
    if not isinstance(record, dict) or record.get("kind") != kind:
        raise ValueError(f"{identifier}: expected kind {kind!r}")
    if record.get("origin") in {"validation-only", "reference-only"}:
        raise ValueError(f"{identifier}: evidence cannot occupy a report slot")
    if identifier in loaded:
        return loaded[identifier]
    relative = Path(record.get("path", ""))
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError(f"{identifier}: path must stay under the asset root")
    path = (root / relative).resolve()
    suffixes = {".png", ".jpg", ".jpeg", ".webp"} if kind == "confirmed-cover" else {".png"}
    if not path.is_relative_to(root) or path.suffix.lower() not in suffixes:
        raise ValueError(f"{identifier}: unsupported input path under the asset root")
    data = path.read_bytes()
    digest = sha256(data).hexdigest()
    if record.get("sha256") != digest:
        raise ValueError(f"{identifier}: SHA-256 mismatch")
    with Image.open(BytesIO(data)) as original:
        formats = COVER_EXTENSIONS if kind == "confirmed-cover" else {"PNG"}
        if original.format not in formats or getattr(original, "n_frames", 1) != 1:
            raise ValueError(f"{identifier}: unsupported static image encoding")
        size = original.size
        encoding = original.format
        original.verify()
    asset = Asset(path, data, digest, size, encoding, record)
    loaded[identifier] = asset
    return asset


def source_copy(page, spec, get_asset, size):
    asset = get_asset(page.get("source"), spec["kind"])
    if spec.get("preserve_original"):
        width, height = asset.size
        if asset.record.get("review") != "approved" or abs(width / height - 16 / 9) > 0.002:
            raise ValueError("use an approved 16:9 cover or its native rounded-pixel equivalent")
    elif asset.size != size:
        raise ValueError(f"prepared page must be {size[0]}×{size[1]}")
    return asset


def require_specialist(asset, kind, expected):
    contract = asset.record
    if contract.get("origin") != "new-specialist":
        raise ValueError(f"{asset.path.name}: needs a new specialist output")
    producer = contract.get("producer", {})
    if not isinstance(producer, dict) or any(
        producer.get(key) != expected[key] for key in ("name", "version", "mode")
    ) or producer.get("execution") not in {"native", "source"}:
        raise ValueError(f"{asset.path.name}: missing matching specialist execution record")
    ratio_w, ratio_h = expected["ratio"]
    if asset.size[0] * ratio_h != asset.size[1] * ratio_w:
        raise ValueError(f"{asset.path.name}: wrong specialist aspect ratio")
    review = {"pass", "approved"}
    if kind == "merchandise":
        review.add("concept-review")
    if contract.get("review") not in review:
        raise ValueError(f"{asset.path.name}: missing applicable visual review")
    if kind == "poster" and contract.get("text_qa") != "pass":
        raise ValueError(f"{asset.path.name}: missing poster text check")
    if kind == "comic":
        dialogue = contract.get("dialogue")
        if contract.get("text_qa") != "pass" or not isinstance(dialogue, list) or not dialogue or not all(
            isinstance(line, str) and line.strip() for line in dialogue
        ):
            raise ValueError(f"{asset.path.name}: missing checked in-image dialogue")


def require_white_expression(asset):
    if asset.record.get("origin") != "supplied-original" or asset.size[0] != asset.size[1]:
        raise ValueError(f"{asset.path.name}: use the supplied 1:1 white-background original")
    with Image.open(BytesIO(asset.data)) as original:
        rgba = original.convert("RGBA")
        width, height = rgba.size
        if rgba.getchannel("A").getextrema() != (255, 255) or any(
            min(rgba.getpixel(point)[:3]) < 230
            for point in ((0, 0), (width - 1, 0), (0, height - 1), (width - 1, height - 1))
        ):
            raise ValueError(f"{asset.path.name}: white opaque background check failed")


def fitted_region(box, source_size, canvas):
    if not isinstance(box, list) or len(box) != 4 or any(type(n) is not int for n in box):
        raise ValueError("each placement box must have four integer values")
    x, y, width, height = box
    if min(x, y) < 0 or min(width, height) <= 0 or x + width > canvas[0] or y + height > canvas[1]:
        raise ValueError("placement box falls outside the page")
    sx, sy = source_size
    if width * sy <= height * sx:
        w, h = width, max(1, round(width * sy / sx))
    else:
        w, h = max(1, round(height * sx / sy)), height
    left, top = x + (width - w) // 2, y + (height - h) // 2
    return left, top, left + w, top + h


def backdrop_crop(asset, size):
    width, height = asset.size
    if width < size[0] or height < size[1] or abs(width / height - 16 / 9) > 0.002:
        raise ValueError("use an art-directed 16:9 backdrop at or above the deliverable size")
    unit = min(width // 16, height // 9)
    target_width, target_height = 16 * unit, 9 * unit
    x, y = (width - target_width) // 2, (height - target_height) // 2
    return x, y, x + target_width, y + target_height


def curation(page, spec, get_asset, profile):
    canvas = tuple(profile["size"])
    background = get_asset(page.get("background"), "backdrop")
    crop = backdrop_crop(background, canvas)
    boxes = page.get("boxes", spec["boxes"])
    identifiers = page.get("placements")
    if not isinstance(identifiers, list) or not isinstance(boxes, list) or len(identifiers) != len(spec["boxes"]) or len(boxes) != len(identifiers):
        raise ValueError(f"expected {len(spec['boxes'])} finished assets and the same number of boxes")
    layers = []
    for identifier, box in zip(identifiers, boxes):
        asset = get_asset(identifier, spec["kind"])
        if spec.get("reuse_originals") is True and asset.record.get("origin") == "approved-original":
            if asset.record.get("review") not in {"approved", "pass"}:
                raise ValueError(f"{asset.path.name}: missing reference-art review")
        elif spec["kind"] == "expression":
            require_white_expression(asset)
        else:
            specialist = profile.get("specialists", {}).get(spec["kind"])
            if specialist is None:
                raise ValueError(f"{asset.path.name}: use an approved original defined for this page")
            require_specialist(asset, spec["kind"], specialist)
        region = fitted_region(box, asset.size, canvas)
        for other_asset, (left, top, right, bottom) in layers:
            if asset.digest == other_asset.digest:
                raise ValueError(f"{asset.path.name}: duplicate asset")
            if region[0] < right and region[2] > left and region[1] < bottom and region[3] > top:
                raise ValueError(f"{asset.path.name}: overlapping image regions")
        layers.append((asset, region))
    return background, crop, layers


def build_plan(manifest, profile, root):
    if manifest.get("template") != profile["id"]:
        raise ValueError(f"manifest template must be {profile['id']!r}")
    pages = manifest.get("pages", {})
    assets = manifest.get("assets", {})
    omissions = manifest.get("omissions", {})
    if not all(isinstance(section, dict) for section in (pages, assets, omissions)):
        raise ValueError("pages, assets, and omissions must be objects")
    valid = {spec["id"] for spec in profile["pages"]}
    if set(pages).union(omissions) - valid or set(pages).intersection(omissions):
        raise ValueError("unknown, duplicate, or validation-only page in the formal sequence")

    loaded, used_assets = {}, set()
    tasks = []
    size = tuple(profile["size"])

    def asset(identifier, kind):
        return resolved_asset(assets, identifier, root, kind, loaded)

    for spec in profile["pages"]:
        ident = spec["id"]
        row = {"id": ident, "file": spec["filename"]}
        task = None
        if ident in omissions:
            reason = omissions[ident]
            if not isinstance(reason, str) or not reason.strip():
                raise ValueError(f"{ident}: an omission needs an explicit reason")
            row.update(status="omitted", reason=reason)
        else:
            try:
                page = pages.get(ident)
                if not isinstance(page, dict):
                    raise ValueError("required page or source binding is missing")
                if "boxes" in spec:
                    if "source" in page:
                        raise ValueError("curation requires original asset bindings")
                    background, crop, layers = curation(page, spec, asset, profile)
                    fingerprints = {item.digest for item, _ in layers}
                    if fingerprints & used_assets:
                        raise ValueError("an original is already included in another report slot")
                    used_assets.update(fingerprints)
                    row["layers"] = [
                        {"source": item.path.relative_to(root).as_posix(), "sha256": item.digest, "rect": region}
                        for item, region in layers
                    ]
                    task = (background, crop, layers)
                else:
                    if any(key in page for key in ("background", "placements", "boxes")):
                        raise ValueError("this slot requires a complete prepared page")
                    task = source_copy(page, spec, asset, size)
                    if spec.get("preserve_original"):
                        row["file"] = Path(row["file"]).with_suffix(COVER_EXTENSIONS[task.format]).name
                row["status"] = "ready"
            except (OSError, TypeError, ValueError, SyntaxError, Image.DecompressionBombError) as error:
                row.update(status="blocked", reason=str(error))
        tasks.append((row, task))
    declared = set()
    for record in assets.values():
        if isinstance(record, dict) and isinstance(record.get("path"), str):
            declared.add((root / record["path"]).resolve())
    return tasks, declared


def write_page(destination, task, size):
    path = None
    try:
        with tempfile.NamedTemporaryFile(dir=destination.parent, suffix=".png", delete=False) as temp:
            path = Path(temp.name)
            if isinstance(task, Asset):
                temp.write(task.data)
            else:
                background, crop, layers = task
                page = background.image().crop(crop)
                if page.size != size:
                    page = page.resize(size, Image.Resampling.LANCZOS)
                for asset, (left, top, right, bottom) in layers:
                    source = asset.image().resize((right - left, bottom - top), Image.Resampling.LANCZOS)
                    page.paste(source, (left, top))
                page.save(temp, format="PNG")
        path.replace(destination)
    finally:
        if path is not None:
            path.unlink(missing_ok=True)


def run(args):
    manifest_path = args.manifest.resolve()
    root = (args.asset_root or manifest_path.parent).resolve()
    manifest = read_json(manifest_path)
    path = getattr(args, "profile", None)
    replay = manifest.get('template') == 'accepted-report-v1'
    if replay and path and path.resolve()!=PROFILE.resolve():
        raise ValueError('use a distinct project ID for a custom profile')
    profile = load_profile(path or (PROFILE if replay else manifest_path.with_name('profile.json')))
    if not replay:
        specs = read_json(PROFILE.parent/'current-sources.json')
        for kind, record in profile.get('specialists',{}).items():
            if kind in specs and any(record.get(k)!=specs[kind][k] for k in ('name','version')):
                raise ValueError(f'{kind}: producer must match current-sources.json')
    tasks, inputs = build_plan(manifest, profile, root)
    requested = set(getattr(args, "page", None) or [])
    if requested:
        unknown = requested - {row["id"] for row, _ in tasks}
        if unknown:
            raise ValueError(f"unknown requested pages: {', '.join(sorted(unknown))}")
        tasks = [(row, task) for row, task in tasks if row["id"] in requested]
    if args.command == "compose":
        output = args.output_dir.resolve()
        output.mkdir(parents=True, exist_ok=True)
        for row, task in tasks:
            destination = output / row["file"]
            if row["status"] != "ready":
                if destination.exists() or destination.is_symlink():
                    row["existing_file_retained"] = True
                continue
            try:
                if destination.is_symlink() or destination.resolve() in inputs:
                    raise ValueError("output would replace an input or follow a symbolic link")
                write_page(destination, task, tuple(profile["size"]))
                row.update(status="written", sha256=sha256(destination.read_bytes()).hexdigest())
            except (OSError, ValueError, Image.DecompressionBombError) as error:
                row.update(status="blocked", reason=str(error))
    report = [row for row, _ in tasks]
    print(json.dumps({"template": profile["id"], "pages": report}, ensure_ascii=False, indent=2))
    return 2 if any(row["status"] == "blocked" for row in report) else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("plan", "compose"):
        command = commands.add_parser(name)
        command.add_argument("manifest", type=Path)
        command.add_argument("--asset-root", type=Path)
        command.add_argument("--profile", type=Path, help="Use an explicit 16:9 page order for another project")
        command.add_argument("--page", action="append", help="Restrict results to a page ID; repeat for other pages")
        if name == "compose":
            command.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        return run(args)
    except (AttributeError, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
