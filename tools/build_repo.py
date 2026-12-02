"""Build the local Windows package repository from its source recipes."""

from __future__ import annotations

import hashlib
import json
import sys
import zipfile
import argparse
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT / "windows-x86_64"
SOURCES = REPO / "packages"
ARCHIVES = REPO / "archives"
INDEX = REPO / "packages.json"
DEFAULT_BASE_URL = (
    "https://raw.githubusercontent.com/Tylerpro09/termuxwin-packages/main/"
    "windows-x86_64/archives"
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Construye el índice y ZIP de paquetes TermuxWin")
    parser.add_argument(
        "--local",
        action="store_true",
        help="genera URLs relativas para probar instalaciones desde una copia local",
    )
    parser.add_argument(
        "--base-url",
        default=DEFAULT_BASE_URL,
        help="URL HTTPS pública donde se publicarán los ZIP",
    )
    args = parser.parse_args()

    ARCHIVES.mkdir(parents=True, exist_ok=True)
    packages: dict[str, dict] = {}

    for manifest_path in sorted(SOURCES.glob("*/*/package.json")):
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        name = manifest_path.parents[1].name
        version = manifest_path.parent.name
        files = manifest.get("files", [])
        if not files:
            raise ValueError(f"{manifest_path}: 'files' no puede estar vacío")

        archive_name = f"{name}-{version}-windows-x86_64.zip"
        archive_path = ARCHIVES / archive_name
        digest = hashlib.sha256()
        with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for relative in files:
                source = (manifest_path.parent / relative).resolve()
                if not source.is_relative_to(manifest_path.parent.resolve()) or not source.is_file():
                    raise ValueError(f"Archivo de receta inválido o inexistente: {relative}")
                archive.write(source, Path(relative).as_posix())

        with archive_path.open("rb") as built:
            while chunk := built.read(64 * 1024):
                digest.update(chunk)

        archive_url = (
            f"archives/{archive_name}"
            if args.local
            else f"{args.base_url.rstrip('/')}/{archive_name}"
        )
        packages[name] = {
            "version": version,
            "description": manifest["description"],
            "platform": "windows-x86_64",
            "archive": {
                "url": archive_url,
                "format": "zip",
                "sha256": digest.hexdigest(),
            },
            "binaries": manifest.get("binaries", {}),
            "dependencies": manifest.get("dependencies", []),
        }
        print(f"Built {name} {version}: {archive_path.relative_to(ROOT)}")

    index = {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "packages": packages,
    }
    INDEX.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {INDEX.relative_to(ROOT)} ({len(packages)} packages)")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        print(f"build_repo: {error}", file=sys.stderr)
        raise SystemExit(1)
