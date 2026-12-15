"""Stage the shared AI Literacy 2027 modules into the AI4EL book.

Usage (from the repository root):

    python scripts/stage_shared.py                      # clone the pinned Literacy release
    python scripts/stage_shared.py --source ../AI_Literacy_2027   # use a local checkout

What it does:
1. Reads shared_modules.yml.
2. Copies each shared chapter and page into book/shared/, unchanged except for the
   "# Module N:" title line, which is renumbered for AI4EL.
3. Copies every image and data file those pages reference.
4. Extracts labelled sections (Case 6) into their own pages and zips their materials.
5. Writes book/shared/STAGED_FROM.txt with the source and commit.

book/shared/ is generated. Do not edit it by hand.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "book"
SHARED = BOOK / "shared"
ASSET_RE = re.compile(r"(?<![\w/.])((?:images|data)/[A-Za-z0-9_\-./]+\.[A-Za-z0-9]+)")
TITLE_RE = re.compile(r"^# Module \d+:", re.MULTILINE)


def fail(message: str) -> None:
    sys.exit(f"stage_shared: {message}")


def get_source(manifest: dict, source: str | None) -> tuple[Path, str]:
    """Return (literacy repo root, description of the version used)."""
    lit = manifest["literacy"]
    if source:
        root = Path(source).resolve()
        if not (root / lit["book_dir"]).is_dir():
            fail(f"{root} has no '{lit['book_dir']}' folder")
        commit = git_commit(root)
        return root, f"local checkout {root} ({commit})"
    tmp = Path(tempfile.mkdtemp(prefix="literacy_"))
    subprocess.run(
        ["git", "clone", "--quiet", "--depth", "1", "--branch", lit["ref"], lit["repository"], str(tmp)],
        check=True,
    )
    return tmp, f"{lit['repository']} @ {lit['ref']} ({git_commit(tmp)})"


def git_commit(path: Path) -> str:
    try:
        out = subprocess.run(["git", "-C", str(path), "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "no git commit"


def copy_assets(text: str, src_book: Path, dest: Path) -> list[str]:
    copied = []
    for rel in sorted(set(ASSET_RE.findall(text))):
        src = src_book / rel
        if not src.is_file():
            fail(f"referenced asset not found in Literacy book: {rel}")
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)
        copied.append(rel)
    return copied


def renumber(text: str, number: int, name: str) -> str:
    if not TITLE_RE.search(text):
        fail(f"{name}: no '# Module N:' title line to renumber")
    return TITLE_RE.sub(f"# Module {number}:", text, count=1)


def extract_section(text: str, label: str, name: str) -> str:
    """Return the section that follows '(label)=' up to the next heading of the same or higher level."""
    lines = text.splitlines()
    try:
        start = lines.index(f"({label})=")
    except ValueError:
        fail(f"{name}: label ({label})= not found")
    heading = lines[start + 1]
    level = len(heading) - len(heading.lstrip("#"))
    end = len(lines)
    for i in range(start + 2, len(lines)):
        stripped = lines[i]
        if re.match(r"^\(.+\)=$", stripped) and i + 1 < len(lines):
            nxt = lines[i + 1]
            if nxt.startswith("#") and len(nxt) - len(nxt.lstrip("#")) <= level:
                end = i
                break
        if stripped.startswith("#") and len(stripped) - len(stripped.lstrip("#")) <= level:
            end = i
            break
    return "\n".join(lines[start + 2:end]).strip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", help="path to a local AI_Literacy_2027 checkout")
    args = parser.parse_args()

    manifest = yaml.safe_load((ROOT / "shared_modules.yml").read_text(encoding="utf-8"))
    lit_root, version = get_source(manifest, args.source)
    src_book = lit_root / manifest["literacy"]["book_dir"]

    if SHARED.exists():
        shutil.rmtree(SHARED)
    SHARED.mkdir(parents=True)
    report = []

    for chapter in manifest["chapters"]:
        name = chapter["file"]
        text = (src_book / name).read_text(encoding="utf-8")
        text = renumber(text, chapter["number"], name)
        (SHARED / name).write_text(text, encoding="utf-8")
        assets = copy_assets(text, src_book, SHARED)
        report.append(f"{name} -> Module {chapter['number']} ({len(assets)} assets)")

    for name in manifest["pages"]:
        text = (src_book / name).read_text(encoding="utf-8")
        (SHARED / name).write_text(text, encoding="utf-8")
        assets = copy_assets(text, src_book, SHARED)
        report.append(f"{name} ({len(assets)} assets)")

    for ex in manifest["extracts"]:
        text = (src_book / ex["source"]).read_text(encoding="utf-8")
        body = extract_section(text, ex["label"], ex["source"])
        mat_dir = src_book / ex["materials"]
        if not mat_dir.is_dir():
            fail(f"materials folder not found: {ex['materials']}")
        zip_path = SHARED / ex["materials_zip"]
        zip_path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(mat_dir.iterdir()):
                if f.is_file():
                    zf.write(f, f"{mat_dir.name}/{f.name}")
        page = (
            f"({ex['label']})=\n# {ex['title']}\n\n"
            f"*This case is shared with the AI Literacy program, where it is Case 6 of its case-study module.*\n\n"
            f"{{download}}`Download the case materials (ZIP) <{ex['materials_zip']}>`\n\n"
            f"{body}"
        )
        (SHARED / ex["output"]).write_text(page, encoding="utf-8")
        assets = copy_assets(body, src_book, SHARED)
        report.append(f"{ex['source']}#{ex['label']} -> {ex['output']} ({len(assets)} assets + materials zip)")

    (SHARED / "STAGED_FROM.txt").write_text(
        "Generated by scripts/stage_shared.py. Do not edit files in this folder.\n"
        f"Source: {version}\n\n" + "\n".join(report) + "\n",
        encoding="utf-8",
    )
    print(f"Staged from {version}")
    print("\n".join(report))


if __name__ == "__main__":
    main()
