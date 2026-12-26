#!/usr/bin/env python3
"""Atomically update apps.json for SideStore / BariStore / AltStore."""

import argparse
import datetime as dt
import json
import os
import tempfile
from pathlib import Path


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Update SideStore/BariStore apps.json")
    p.add_argument("--source", default="apps.json", help="Path to apps.json")
    p.add_argument("--bundle-id", required=True, help="App bundleIdentifier")
    p.add_argument("--name", required=True, help="App display name")
    p.add_argument("--version", required=True, help="Marketing version (e.g. 1.4.0)")
    p.add_argument("--build", required=True, help="Build version (e.g. 11)")
    p.add_argument("--download-url", required=True, help="Public HTTPS URL to .ipa")
    p.add_argument("--size", type=int, required=True, help="IPA file size in bytes")
    p.add_argument("--notes", default="Bug fixes and improvements.", help="Release notes")
    p.add_argument("--min-os", default="17.0", help="Minimum iOS version")
    p.add_argument("--developer", default="mind-mind-ai", help="Developer name")
    p.add_argument("--subtitle", default="", help="Short subtitle (for new apps)")
    p.add_argument("--description", default="", help="Long description (for new apps)")
    p.add_argument("--icon-url", default="", help="Icon URL (for new apps)")
    p.add_argument("--tint-color", default="#1C1C1E", help="Hex tint color")
    p.add_argument("--category", default="utilities", help="App category")
    p.add_argument("--date", default="", help="ISO-8601 UTC date (defaults to now)")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    source_path = Path(args.source).resolve()
    data = json.loads(source_path.read_text(encoding="utf-8"))

    now = args.date or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    new_ver = {
        "version": args.version,
        "buildVersion": str(args.build),
        "date": now,
        "localizedDescription": args.notes,
        "downloadURL": args.download_url,
        "size": args.size,
        "minOSVersion": args.min_os,
    }

    apps = data.setdefault("apps", [])
    app = next((a for a in apps if a.get("bundleIdentifier") == args.bundle_id), None)

    if app is None:
        app = {
            "name": args.name,
            "bundleIdentifier": args.bundle_id,
            "developerName": args.developer,
            "subtitle": args.subtitle or args.name,
            "localizedDescription": args.description or args.notes,
            "iconURL": args.icon_url,
            "tintColor": args.tint_color,
            "category": args.category,
            "versions": [],
        }
        apps.append(app)
        featured = data.setdefault("featuredApps", [])
        if args.bundle_id not in featured:
            featured.append(args.bundle_id)

    versions = [
        v for v in app.get("versions", [])
        if not (v.get("version") == args.version and str(v.get("buildVersion", "")) == str(args.build))
    ]
    versions.insert(0, new_ver)
    app["versions"] = versions[:20]

    # Legacy top-level fields for full AltStore/SideStore compatibility
    app["version"] = args.version
    app["versionDate"] = now
    app["versionDescription"] = args.notes
    app["downloadURL"] = args.download_url
    app["size"] = args.size

    fd, tmp_name = tempfile.mkstemp(dir=source_path.parent, prefix=".apps.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write("\n")
        os.replace(tmp_name, source_path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise

    print(f"Updated {args.name} ({args.bundle_id}) -> v{args.version} (build {args.build})")


if __name__ == "__main__":
    main()
