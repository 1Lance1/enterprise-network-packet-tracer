#!/usr/bin/env python3
"""Verify Markdown image references and PNG files in the network project."""

from collections import Counter
from pathlib import Path
from urllib.parse import unquote
import re
import struct
import sys
import zlib

ROOT = Path.cwd().resolve()
DOCS_DIR = ROOT / "docs"
IMAGES_DIR = ROOT / "images"
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\((.*?)\)")

def check_png(path: Path):
    """Validate PNG signature, chunk CRCs, IHDR, IDAT decompression, and IEND."""
    try:
        data = path.read_bytes()
    except OSError as exc:
        return False, f"cannot read file: {exc}"

    signature = b"\x89PNG\r\n\x1a\n"
    if not data.startswith(signature):
        return False, "invalid PNG signature"

    offset = len(signature)
    saw_ihdr = False
    saw_iend = False
    idat_chunks = []
    width = height = 0

    while offset < len(data):
        if offset + 12 > len(data):
            return False, "truncated PNG chunk"

        length = struct.unpack(">I", data[offset:offset + 4])[0]
        chunk_type = data[offset + 4:offset + 8]
        chunk_start = offset + 8
        chunk_end = chunk_start + length
        crc_end = chunk_end + 4

        if crc_end > len(data):
            return False, "truncated PNG chunk data"

        chunk_data = data[chunk_start:chunk_end]
        expected_crc = struct.unpack(">I", data[chunk_end:crc_end])[0]
        actual_crc = zlib.crc32(chunk_type + chunk_data) & 0xffffffff

        if actual_crc != expected_crc:
            return False, f"CRC mismatch in {chunk_type.decode('latin1')} chunk"

        if chunk_type == b"IHDR":
            if saw_ihdr or length != 13:
                return False, "invalid IHDR chunk"
            width, height = struct.unpack(">II", chunk_data[:8])
            if width == 0 or height == 0:
                return False, "zero image dimensions"
            saw_ihdr = True
        elif chunk_type == b"IDAT":
            idat_chunks.append(chunk_data)
        elif chunk_type == b"IEND":
            if length != 0:
                return False, "invalid IEND chunk"
            saw_iend = True
            offset = crc_end
            break

        offset = crc_end

    if not saw_ihdr:
        return False, "missing IHDR chunk"
    if not idat_chunks:
        return False, "missing IDAT data"
    if not saw_iend:
        return False, "missing IEND chunk"

    try:
        zlib.decompress(b"".join(idat_chunks))
    except zlib.error as exc:
        return False, f"IDAT decompression failed: {exc}"

    if offset != len(data):
        return False, "unexpected data after IEND"

    return True, f"{width}x{height}"

def main():
    if not DOCS_DIR.is_dir() or not IMAGES_DIR.is_dir():
        print("ERROR: Run this script from the project root.")
        print(f"Expected: {DOCS_DIR} and {IMAGES_DIR}")
        return 2

    docs = sorted(DOCS_DIR.rglob("*.md"))
    if not docs:
        print("ERROR: No Markdown files found under docs/.")
        return 2

    errors = []
    warnings = []
    local_refs = []
    external_refs = []
    malformed_obsidian = []
    malformed_backslashes = []

    print(f"Project root: {ROOT}")
    print(f"Markdown documents: {len(docs)}")
    print()

    for doc in docs:
        text = doc.read_text(encoding="utf-8")
        if "![[" in text:
            malformed_obsidian.append(str(doc.relative_to(ROOT)))

        if r"]\(" in text:
            malformed_backslashes.append(str(doc.relative_to(ROOT)))

        for match in IMAGE_RE.finditer(text):
            raw_dest = match.group(2).strip()

            # Remove optional angle brackets around a Markdown destination.
            if raw_dest.startswith("<") and ">" in raw_dest:
                raw_dest = raw_dest[1:raw_dest.index(">")]
            else:
                # Markdown title text, if present, follows the destination.
                raw_dest = raw_dest.split()[0] if raw_dest.split() else ""

            raw_dest = unquote(raw_dest)
            if not raw_dest:
                errors.append(f"{doc.relative_to(ROOT)}: empty image destination")
                continue

            if raw_dest.startswith(("http://", "https://", "data:")):
                external_refs.append((doc, raw_dest))
                continue

            if raw_dest.startswith("/"):
                errors.append(f"{doc.relative_to(ROOT)}: absolute image path: {raw_dest}")
                continue

            target = (doc.parent / raw_dest).resolve()
            try:
                target.relative_to(ROOT)
            except ValueError:
                errors.append(f"{doc.relative_to(ROOT)}: image path escapes project: {raw_dest}")
                continue

            if not target.is_file():
                errors.append(f"{doc.relative_to(ROOT)}: missing image: {raw_dest}")
                continue

            if target.suffix.lower() not in IMAGE_EXTENSIONS:
                warnings.append(f"{doc.relative_to(ROOT)}: unusual image extension: {raw_dest}")

            local_refs.append((doc, target))

    if malformed_obsidian:
        errors.extend(f"{doc}: remaining Obsidian image embed syntax (![[...]])." for doc in malformed_obsidian)

    if malformed_backslashes:
        errors.extend(f"{doc}: malformed Markdown image destination contains ]\\(." for doc in malformed_backslashes)

    referenced_counts = Counter(target for _, target in local_refs)
    image_files = sorted(
        p.resolve() for p in IMAGES_DIR.rglob("*")
        if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
    )
    referenced_set = set(referenced_counts)
    image_set = set(image_files)

    missing_from_docs = sorted(image_set - referenced_set)
    duplicate_refs = sorted((p, count) for p, count in referenced_counts.items() if count > 1)

    print(f"Local Markdown image references found: {len(local_refs)}")
    print(f"Unique image files referenced: {len(referenced_set)}")
    print(f"Image files under images/: {len(image_files)}")
    print(f"External image references: {len(external_refs)}")
    print()

    print("Checking PNG file integrity...")
    png_files = [p for p in image_files if p.suffix.lower() == ".png"]
    valid_pngs = 0
    for path in png_files:
        ok, detail = check_png(path)
        if ok:
            valid_pngs += 1
        else:
            errors.append(f"{path.relative_to(ROOT)}: {detail}")

    print(f"Valid PNG files: {valid_pngs}/{len(png_files)}")

    if duplicate_refs:
        print()
        print("Images referenced more than once:")
        for path, count in duplicate_refs:
            print(f"  {path.relative_to(ROOT)} — {count} references")

    if missing_from_docs:
        print()
        print("Image files not referenced by any Markdown document:")
        for path in missing_from_docs:
            print(f"  {path.relative_to(ROOT)}")

    if warnings:
        print()
        print("Warnings:")
        for warning in warnings:
            print(f"  - {warning}")

    if errors:
        print()
        print("ERRORS:")
        for error in errors:
            print(f"  - {error}")
        print()
        print("RESULT: CHECK FAILED. Do not publish yet.")
        return 1

    print()
    if missing_from_docs:
        print("RESULT: All references resolve, but some image files are unreferenced.")
        print("Review the unreferenced list before publishing.")
        return 1

    if duplicate_refs:
        print("RESULT: All references resolve and PNG files are valid.")
        print("Review repeated references; they may be intentional.")
    else:
        print("RESULT: PASS — all local image references resolve and all PNG files passed integrity checks.")

    if len(local_refs) != len(image_files):
        print("NOTE: Reference count and image-file count differ; review the counts above.")

    return 0

if __name__ == "__main__":
    sys.exit(main())
