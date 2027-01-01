#!/usr/bin/env python3
"""Extract files from a standalone ArmorCreation.pck (0.81.0+) or the PCK embedded in ArmorCreation.exe (<=0.80.0), read-only.

Usage:
    python Tools/UnpackGame.py <ArmorCreation.pck|ArmorCreation.exe> <output_dir> [--all]

Default: extract reference data files (*.json, *.txt, *.cfg) and decompress
compiled GDScript (*.gdc) into Godot token buffers (*.gddec.bin).
--all: also extract every other asset (textures, models, audio, etc.).

The original executable is opened read-only and never modified.
Requires `zstandard` only when compiled scripts need decompression.
"""

from __future__ import annotations

import argparse
import json
import struct
import sys
from pathlib import Path, PurePosixPath

PACK_MAGIC = 0x43504447
DEFAULT_EXTENSIONS = {".json", ".txt", ".cfg"}


def read_pack_info(source: Path) -> dict:
    data = source.read_bytes()
    if len(data) < 0x28:
        raise ValueError("file is too small to contain a PCK")

    if data[:4] == b"GDPC":
        # Standalone .pck.
        pck_offset = 0
        trailer_size = 0
    elif data[-4:] == b"GDPC":
        # Embedded PCK: last 4 bytes 'GDPC', previous 8 bytes hold PCK size.
        pck_size = struct.unpack_from("<Q", data, len(data) - 12)[0]
        pck_offset = len(data) - 12 - pck_size
        if pck_offset < 0:
            raise ValueError("invalid embedded PCK size")
        trailer_size = pck_size
    else:
        raise ValueError("no GDPC PCK header or trailer found")

    header = struct.unpack_from("<IIIIIIQQ", data, pck_offset)
    magic, fmt, major, minor, patch, _flags, filebase, diroff = header
    if magic != PACK_MAGIC:
        raise ValueError(f"bad PCK magic: {magic:#x}")

    dir_pos = pck_offset + diroff
    count = struct.unpack_from("<I", data, dir_pos)[0]
    dir_pos += 4
    entries = []
    for _ in range(count):
        name_len = struct.unpack_from("<I", data, dir_pos)[0]
        dir_pos += 4
        raw_path = data[dir_pos : dir_pos + name_len]
        dir_pos += name_len
        res_path = raw_path.rstrip(b"\x00").decode("utf-8", "replace").replace("\\", "/")
        offset, size = struct.unpack_from("<QQ", data, dir_pos)
        dir_pos += 16
        md5 = data[dir_pos : dir_pos + 16]
        dir_pos += 16
        flags = struct.unpack_from("<I", data, dir_pos)[0]
        dir_pos += 4
        entries.append(
            {
                "path": res_path,
                "offset": offset,
                "size": size,
                "md5": md5.hex(),
                "flags": flags,
            }
        )

    return {
        "source": str(source),
        "pck_offset": pck_offset,
        "pck_size": trailer_size or len(data),
        "format": fmt,
        "engine_version": f"{major}.{minor}.{patch}",
        "filebase": filebase,
        "dir_offset": diroff,
        "data_offset": pck_offset + filebase,
        "entries": entries,
        "_bytes": data,
    }


def safe_target(root: Path, res_path: str) -> Path:
    rel = PurePosixPath(res_path)
    if rel.is_absolute() or any(part in ("", ".", "..") for part in rel.parts):
        raise ValueError(f"unsafe resource path: {res_path!r}")
    target = (root / Path(*rel.parts)).resolve()
    root_resolved = root.resolve()
    if root_resolved != target and root_resolved not in target.parents:
        raise ValueError(f"resource path escapes output directory: {res_path!r}")
    return target


def decode_gdc(blob: bytes, zstd_module) -> bytes:
    marker = blob.find(b"GDSC")
    if marker < 0:
        raise ValueError("GDSC marker not found")
    _version, raw_size = struct.unpack_from("<II", blob, marker + 4)
    payload = blob[marker + 12 :]
    decompressor = zstd_module.ZstdDecompressor()
    result = decompressor.decompress(payload, max_output_size=raw_size)
    if len(result) != raw_size:
        raise ValueError(f"size mismatch: got {len(result)}, expected {raw_size}")
    return result


def extract(source: Path, output_dir: Path, extract_all: bool = False) -> dict:
    info = read_pack_info(source)
    data = info.pop("_bytes")
    output_dir.mkdir(parents=True, exist_ok=True)

    zstd_module = None
    needs_zstd = any(entry["path"].endswith(".gdc") for entry in info["entries"])
    if needs_zstd:
        try:
            import zstandard as zstd_module  # type: ignore
        except ImportError as exc:
            raise SystemExit(
                "缺少依赖 zstandard：请先运行 `python -m pip install -r requirements-tools.txt`"
            ) from exc

    stats = {
        "total_entries": len(info["entries"]),
        "data_files": 0,
        "script_buffers": 0,
        "all_assets": 0,
        "skipped": 0,
        "failed": [],
    }

    for entry in info["entries"]:
        res_path = entry["path"]
        ext = PurePosixPath(res_path).suffix.lower()
        is_script = res_path.endswith(".gdc")
        is_data = ext in DEFAULT_EXTENSIONS
        if not (is_script or extract_all or is_data):
            stats["skipped"] += 1
            continue

        if entry["flags"] & 1:
            stats["failed"].append({"path": res_path, "reason": "encrypted entry"})
            continue

        start = info["data_offset"] + entry["offset"]
        blob = data[start : start + entry["size"]]
        try:
            if is_script:
                out_path = safe_target(output_dir, res_path[: -len(".gdc")] + ".gddec.bin")
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_bytes(decode_gdc(blob, zstd_module))
                stats["script_buffers"] += 1
            else:
                out_path = safe_target(output_dir, res_path)
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_bytes(blob)
                if is_data:
                    stats["data_files"] += 1
                else:
                    stats["all_assets"] += 1
        except Exception as exc:  # noqa: BLE001 - report per-file failures
            stats["failed"].append({"path": res_path, "reason": str(exc)})

    meta_dir = output_dir / "_meta"
    meta_dir.mkdir(parents=True, exist_ok=True)
    index_path = meta_dir / "pck-index.json"
    index_path.write_text(
        json.dumps(
            {"format": info["format"], "engine_version": info["engine_version"], "entries": info["entries"]},
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    report = {
        "source": info["source"],
        "mode": "all" if extract_all else "reference",
        "engine_version": info["engine_version"],
        "pck_format": info["format"],
        "pck_offset": info["pck_offset"],
        **stats,
    }
    report_path = meta_dir / "extract-report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Extract reference data and compiled scripts from ArmorCreation.pck or an embedded-PCK ArmorCreation.exe (read-only)."
    )
    parser.add_argument("source", type=Path, help="ArmorCreation.exe or a standalone .pck")
    parser.add_argument("output_dir", type=Path, help="directory for extracted files")
    parser.add_argument("--all", action="store_true", help="extract every file, including binary assets")
    args = parser.parse_args(argv)

    if not args.source.is_file():
        parser.error(f"source file not found: {args.source}")

    report = extract(args.source, args.output_dir, extract_all=args.all)
    print(
        "PCK {fmt} (Godot {ver}): {total} entries; data={data}, scripts={scripts}, "
        "assets={assets}, skipped={skipped}, failed={failed}".format(
            fmt=report["pck_format"],
            ver=report["engine_version"],
            total=report["total_entries"],
            data=report["data_files"],
            scripts=report["script_buffers"],
            assets=report["all_assets"],
            skipped=report["skipped"],
            failed=len(report["failed"]),
        )
    )
    print(f"index: {args.output_dir / '_meta' / 'pck-index.json'}")
    print(f"report: {args.output_dir / '_meta' / 'extract-report.json'}")
    return 0 if not report["failed"] else 1


if __name__ == "__main__":
    sys.exit(main())
