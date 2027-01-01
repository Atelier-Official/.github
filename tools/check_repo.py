#!/usr/bin/env python3
"""Health checks for the Atelier-Official .github repository.

Checks required community health files, forbidden public contact tokens,
forbidden fork-project listings on the org profile, Markdown/HTML local links
and images, YAML template syntax (when PyYAML is available), and external links.
By default external links are checked; pass --no-external for offline runs.
"""
from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_TOKENS = ("cdpixel", "gmail.com", "mailto:")
FORBIDDEN_PROFILE_NAMES = (
    "QuestEngine",
    "SkyBlockEarth",
    "PF-CoreLib",
    "RplPlaceholderAPI",
    "AccrueAward",
)
REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "SUPPORT.md",
    "profile/README.md",
    "profile/assets/org-hero.svg",
    "assets/org-hero.svg",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/DISCUSSION_TEMPLATE/announcements.yml",
    ".github/DISCUSSION_TEMPLATE/ideas.yml",
    ".github/DISCUSSION_TEMPLATE/q-a.yml",
    ".github/DISCUSSION_TEMPLATE/show-and-tell.yml",
)
TEXT_SUFFIXES = {".md", ".yml", ".yaml"}
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")
REFERENCE_LINK_RE = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)", re.MULTILINE)
HTML_LINK_RE = re.compile(r"(?:src|href)=[\"']([^\"']+)[\"']", re.IGNORECASE)
URL_RE = re.compile(r"https?://[^\s\"'<>)\]]+")


def iter_text_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in TEXT_SUFFIXES:
            files.append(path)
    return sorted(files)


def github_slugs(text: str) -> set[str]:
    slugs: set[str] = set()
    for line in text.splitlines():
        match = re.match(r"^#{1,6}\s+(.*)$", line)
        if not match:
            continue
        title = re.sub(r"<[^>]+>", "", match.group(1)).strip().lower()
        title = re.sub(r"[^\w\s\-\u4e00-\u9fff]", "", title)
        title = re.sub(r"\s+", "-", title.strip())
        slugs.add(title)
    return slugs


def extract_links(text: str) -> list[str]:
    found: list[str] = []
    found.extend(MARKDOWN_LINK_RE.findall(text))
    found.extend(REFERENCE_LINK_RE.findall(text))
    found.extend(HTML_LINK_RE.findall(text))
    for match in URL_RE.findall(text):
        found.append(match.rstrip(".,;:"))
    return found


def check_local_target(source: Path, raw: str, errors: list[str]) -> None:
    parts = urlsplit(raw)
    if parts.scheme or raw.startswith("//"):
        return
    decoded = unquote(parts.path)
    if not decoded:
        if parts.fragment and not (raw.startswith("#") and parts.fragment in github_slugs(source.read_text(encoding="utf-8", errors="replace"))):
            errors.append(f"{source.relative_to(ROOT)}: missing anchor #{parts.fragment}")
        return
    if decoded.startswith("/"):
        target = ROOT / decoded.lstrip("/")
    else:
        target = (source.parent / decoded).resolve()
    if not target.exists():
        errors.append(f"{source.relative_to(ROOT)}: missing local target {raw!r}")
        return
    if parts.fragment and target.is_file() and target.suffix.lower() == ".md":
        if parts.fragment not in github_slugs(target.read_text(encoding="utf-8", errors="replace")):
            errors.append(f"{source.relative_to(ROOT)}: missing anchor #{parts.fragment} in {raw!r}")


def check_external(url: str, timeout: float = 15.0) -> tuple[bool, str]:
    headers = {"User-Agent": "Atelier-Repo-Checker/1.0 (+https://atelier-official.github.io/)"}
    last = "unknown error"
    clean_url = url.split("#", 1)[0]
    for attempt in range(2):
        for method in ("HEAD", "GET"):
            req = Request(clean_url, method=method, headers=headers)
            try:
                with urlopen(req, timeout=timeout) as resp:
                    return True, f"{resp.status} ({method})"
            except HTTPError as exc:
                if exc.code in (403, 404, 405, 429) and method == "HEAD":
                    continue
                if exc.code in (404, 410):
                    return False, f"{exc.code} ({method})"
                return True, f"warning HTTP {exc.code} ({method})"
            except (URLError, TimeoutError, OSError) as exc:
                last = str(exc)
                continue
        if attempt == 0:
            time.sleep(1)
    return True, f"warning unreachable: {last}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-external", action="store_true", help="skip external HTTP link checks")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            errors.append(f"missing required file: {rel}")

    text_files = iter_text_files()
    for path in text_files:
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        lowered = text.lower()
        for token in FORBIDDEN_TOKENS:
            if token in lowered:
                errors.append(f"{rel}: forbidden public contact token {token!r}")
        if rel == "profile/README.md":
            for name in FORBIDDEN_PROFILE_NAMES:
                if name.lower() in lowered:
                    errors.append(f"{rel}: fork project listed on org profile: {name}")

    for svg_rel in ("profile/assets/org-hero.svg", "assets/org-hero.svg"):
        svg_path = ROOT / svg_rel
        if svg_path.exists() and "<svg" not in svg_path.read_text(encoding="utf-8", errors="replace").lower():
            errors.append(f"{svg_rel}: not a valid SVG document")

    try:
        import yaml  # type: ignore
    except ImportError:
        warnings.append("PyYAML is not installed; skipped YAML template syntax checks")
    else:
        for path in text_files:
            if path.suffix.lower() not in {".yml", ".yaml"}:
                continue
            rel = path.relative_to(ROOT).as_posix()
            try:
                yaml.safe_load(path.read_text(encoding="utf-8"))
            except Exception as exc:  # noqa: BLE001 - report parser detail
                errors.append(f"{rel}: invalid YAML: {exc}")

    external_urls: set[str] = set()
    for path in text_files:
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        for raw in extract_links(text):
            link = raw.strip()
            if not link or link.startswith(("data:", "javascript:", "mailto:")):
                continue
            parts = urlsplit(link)
            if parts.scheme in ("http", "https") or link.startswith("//"):
                external_urls.add(link if parts.scheme else "https:" + link)
                continue
            if parts.scheme:
                continue
            check_local_target(path, link, errors)

    if not args.no_external:
        for url in sorted(external_urls):
            ok, detail = check_external(url)
            label = "ok" if ok else "FAIL"
            print(f"  [{label}] {url} -> {detail}")
            if not ok:
                errors.append(f"external link broken: {url} -> {detail}")
            elif detail.startswith("warning"):
                warnings.append(f"{url}: {detail}")

    print(
        f"Checked {len(REQUIRED_FILES)} required files, {len(text_files)} text files, "
        f"{len(external_urls)} external links."
    )
    for warning in warnings:
        print(f"  [warn] {warning}")
    if errors:
        print("\nRepo check failed:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("Repo check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
