#!/usr/bin/env python3
"""Validate dictionary content, lookup maps, and generated reading views."""

from __future__ import annotations

import re
import sys
from typing import Any

import build

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TAG_RE = re.compile(r"^[a-z][a-z0-9-]*$")
URL_RE = re.compile(r"^https?://[^\s]+$")
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|FIXME|XXX)\b")
LOREM_RE = re.compile(r"lorem ipsum", re.IGNORECASE)

REQUIRED_FIELDS = {
    "slug",
    "term",
    "category",
    "short",
    "what",
    "useWhen",
    "how",
    "tradeoffs",
    "example",
    "tags",
    "related",
}
REQUIRED_STRING_FIELDS = (
    "slug",
    "term",
    "category",
    "short",
    "what",
    "useWhen",
    "how",
    "tradeoffs",
    "example",
)
BODY_FIELDS = ("what", "useWhen", "how", "tradeoffs", "example")
OPTIONAL_STRING_FIELDS = ("misconception", "whereYouMeetIt")
ALL_ENTRY_FIELDS = REQUIRED_FIELDS | set(OPTIONAL_STRING_FIELDS) | {"aka", "references"}

SHORT_MIN_CHARS = 40
SHORT_MAX_CHARS = 220
SHORT_MIN_WORDS = 12
SHORT_MAX_WORDS = 32
BODY_MIN_CHARS = 80
BODY_MAX_CHARS = 2500
OPTIONAL_MIN_CHARS = {"misconception": 20, "whereYouMeetIt": 10}
OPTIONAL_MAX_CHARS = {"misconception": 700, "whereYouMeetIt": 300}
TARGET_MIN_WORDS = 220
TARGET_MAX_WORDS = 450
HARD_MIN_WORDS = 180
HARD_MAX_WORDS = 600


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def normalize_name(value: str) -> str:
    return " ".join(value.split()).casefold()


def has_newline(value: str) -> bool:
    return "\n" in value or "\r" in value


def is_text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def check_text_hygiene(
    location: str, field: str, value: str, report: Report
) -> None:
    if value != value.strip():
        report.error(f"{location}: '{field}' has leading or trailing whitespace")
    if PLACEHOLDER_RE.search(value) or LOREM_RE.search(value):
        report.error(f"{location}: '{field}' contains a placeholder marker")


def validate_categories(data: Any, report: Report) -> set[str]:
    category_ids: set[str] = set()
    labels: dict[str, str] = {}
    if not isinstance(data, list) or not data:
        report.error("categories.json: must contain a non-empty JSON array")
        return category_ids

    expected = {"id", "label", "description"}
    for index, category in enumerate(data):
        location = f"categories[{index}]"
        if not isinstance(category, dict):
            report.error(f"{location}: must be an object")
            continue

        missing = sorted(expected - category.keys())
        extra = sorted(category.keys() - expected)
        if missing:
            report.error(f"{location}: missing field(s): {', '.join(missing)}")
        if extra:
            report.error(f"{location}: unexpected field(s): {', '.join(extra)}")

        for field in ("id", "label", "description"):
            if field not in category:
                continue
            value = category[field]
            if not is_text(value):
                report.error(f"{location}: '{field}' must be a non-empty string")
            elif has_newline(value):
                report.error(f"{location}: '{field}' must be a single line")

        category_id = category.get("id")
        if isinstance(category_id, str) and category_id.strip():
            location = f"categories[{index}] ({category_id})"
            if not SLUG_RE.fullmatch(category_id):
                report.error(
                    f"{location}: id must be kebab-case (lowercase letters, digits, hyphens)"
                )
            elif category_id in category_ids:
                report.error(f"{location}: duplicate category id")
            else:
                category_ids.add(category_id)

        label = category.get("label")
        if is_text(label):
            normalized = normalize_name(label)
            if normalized in labels:
                report.error(
                    f"{location}: label '{label}' duplicates category "
                    f"'{labels[normalized]}'"
                )
            else:
                labels[normalized] = str(category.get("id"))

    return category_ids


def validate_tags(data: Any, report: Report) -> set[str]:
    tags: set[str] = set()
    if not isinstance(data, list) or not data:
        report.error("tags.json: must contain a non-empty JSON array")
        return tags

    for index, tag in enumerate(data):
        location = f"tags[{index}]"
        if not isinstance(tag, str) or not TAG_RE.fullmatch(tag):
            report.error(
                f"{location}: tag must be lowercase kebab-case "
                "(letters, digits, hyphens)"
            )
            continue
        if tag in tags:
            report.error(f"{location}: duplicate tag '{tag}'")
            continue
        tags.add(tag)
    return tags


def validate_entries(
    entries: Any,
    category_ids: set[str],
    allowed_tags: set[str],
    report: Report,
) -> dict[str, Any]:
    stats: dict[str, Any] = {
        "slugs": set(),
        "used_categories": set(),
        "alias_count": 0,
        "related_links": 0,
        "tagged_entries": 0,
    }
    if not isinstance(entries, list) or not entries:
        report.error("entries.json: must contain a non-empty JSON array")
        return stats

    seen_slugs: set[str] = set()
    terms_norm: dict[str, str] = {}
    alias_records: list[tuple[str, str, str, str | None]] = []
    related_records: list[tuple[str, str, list[str]]] = []
    inbound: dict[str, int] = {}
    used_categories: set[str] = set()

    for index, entry in enumerate(entries):
        location = f"entries[{index}]"
        if not isinstance(entry, dict):
            report.error(f"{location}: must be an object")
            continue

        slug = entry.get("slug")
        if isinstance(slug, str) and slug.strip():
            location = f"entries[{index}] ({slug})"

        missing = REQUIRED_FIELDS - entry.keys()
        extra = entry.keys() - ALL_ENTRY_FIELDS
        if missing:
            report.error(f"{location}: missing required field(s): {', '.join(sorted(missing))}")
        if extra:
            report.error(f"{location}: unexpected field(s): {', '.join(sorted(extra))}")

        for field in REQUIRED_STRING_FIELDS:
            if field not in entry:
                continue
            value = entry[field]
            if not is_text(value):
                report.error(f"{location}: '{field}' must be a non-empty string")
            elif has_newline(value):
                report.error(f"{location}: '{field}' must be a single line")
            else:
                check_text_hygiene(location, field, value, report)

        for field in OPTIONAL_STRING_FIELDS:
            if field not in entry:
                continue
            value = entry[field]
            if not is_text(value):
                report.error(f"{location}: optional '{field}' must be a non-empty string")
            elif has_newline(value):
                report.error(f"{location}: '{field}' must be a single line")
            else:
                check_text_hygiene(location, field, value, report)

        term = entry.get("term")
        own_term_norm: str | None = None
        if isinstance(slug, str) and slug.strip():
            if not SLUG_RE.fullmatch(slug):
                report.error(
                    f"{location}: slug must be kebab-case (lowercase letters, digits, hyphens)"
                )
            elif slug in seen_slugs:
                report.error(f"{location}: duplicate slug")
            else:
                seen_slugs.add(slug)

        if is_text(term):
            if not 2 <= len(term) <= 100:
                report.error(f"{location}: 'term' must be 2-100 characters")
            normalized_term = normalize_name(term)
            own_term_norm = normalized_term
            if normalized_term in terms_norm:
                report.error(
                    f"{location}: term '{term}' duplicates term of "
                    f"'{terms_norm[normalized_term]}'"
                )
            elif isinstance(slug, str) and slug.strip():
                terms_norm[normalized_term] = slug

        category = entry.get("category")
        if is_text(category):
            if category not in category_ids:
                report.error(f"{location}: unknown category '{category}'")
            else:
                used_categories.add(category)

        short = entry.get("short")
        if is_text(short):
            short_words = len(short.split())
            if not SHORT_MIN_CHARS <= len(short) <= SHORT_MAX_CHARS:
                report.error(
                    f"{location}: 'short' must be {SHORT_MIN_CHARS}-{SHORT_MAX_CHARS} "
                    f"characters (currently {len(short)})"
                )
            if not SHORT_MIN_WORDS <= short_words <= SHORT_MAX_WORDS:
                report.error(
                    f"{location}: 'short' must be {SHORT_MIN_WORDS}-{SHORT_MAX_WORDS} "
                    f"words (currently {short_words})"
                )
            if not short.rstrip().endswith((".", "!", "?")):
                report.error(f"{location}: 'short' must be a complete sentence ending in punctuation")

        for field in BODY_FIELDS:
            value = entry.get(field)
            if is_text(value) and not BODY_MIN_CHARS <= len(value) <= BODY_MAX_CHARS:
                report.error(
                    f"{location}: '{field}' must be {BODY_MIN_CHARS}-{BODY_MAX_CHARS} "
                    f"characters (currently {len(value)})"
                )
        for field in OPTIONAL_STRING_FIELDS:
            value = entry.get(field)
            if is_text(value) and not (
                OPTIONAL_MIN_CHARS[field] <= len(value) <= OPTIONAL_MAX_CHARS[field]
            ):
                report.error(
                    f"{location}: '{field}' must be {OPTIONAL_MIN_CHARS[field]}-"
                    f"{OPTIONAL_MAX_CHARS[field]} characters (currently {len(value)})"
                )

        if "aka" in entry and isinstance(entry["aka"], list):
            aka = entry["aka"]
            if not 1 <= len(aka) <= 10:
                report.error(f"{location}: 'aka' must contain 1-10 aliases when present")
            seen_here: set[str] = set()
            for alias in aka:
                if not is_text(alias):
                    report.error(f"{location}: every alias must be a non-empty string")
                    continue
                if has_newline(alias):
                    report.error(f"{location}: alias '{alias}' must be a single line")
                    continue
                if not 2 <= len(alias) <= 80:
                    report.error(f"{location}: alias '{alias}' must be 2-80 characters")
                check_text_hygiene(location, "aka", alias, report)
                normalized_alias = normalize_name(alias)
                if normalized_alias in seen_here:
                    report.error(f"{location}: duplicate alias '{alias}' within entry")
                    continue
                seen_here.add(normalized_alias)
                if isinstance(slug, str) and slug.strip():
                    alias_records.append((alias, slug, location, own_term_norm))
        elif "aka" in entry:
            report.error(f"{location}: 'aka' must be an array of strings")

        if "tags" in entry:
            tags = entry["tags"]
            if not isinstance(tags, list):
                report.error(f"{location}: 'tags' must be an array")
            else:
                if not 1 <= len(tags) <= 3:
                    report.error(f"{location}: 'tags' must contain 1-3 facets")
                seen_tags: set[str] = set()
                for tag in tags:
                    if not isinstance(tag, str) or not TAG_RE.fullmatch(tag):
                        report.error(
                            f"{location}: tag '{tag}' must be lowercase kebab-case"
                        )
                        continue
                    if tag in seen_tags:
                        report.error(f"{location}: duplicate tag '{tag}'")
                        continue
                    seen_tags.add(tag)
                    if tag not in allowed_tags:
                        report.error(
                            f"{location}: tag '{tag}' is not in the controlled vocabulary "
                            "(tags.json)"
                        )
                if seen_tags:
                    stats["tagged_entries"] += 1

        if "related" in entry:
            related = entry["related"]
            if not isinstance(related, list):
                report.error(f"{location}: 'related' must be an array")
            else:
                if not 2 <= len(related) <= 5:
                    report.error(f"{location}: 'related' must contain 2-5 slugs")
                seen_related: set[str] = set()
                valid_related: list[str] = []
                for target in related:
                    if not isinstance(target, str) or not SLUG_RE.fullmatch(target):
                        report.error(
                            f"{location}: related target '{target}' must be a kebab-case slug"
                        )
                        continue
                    if target in seen_related:
                        report.error(f"{location}: duplicate related target '{target}'")
                        continue
                    seen_related.add(target)
                    if isinstance(slug, str) and target == slug:
                        report.error(f"{location}: an entry cannot relate to itself")
                        continue
                    valid_related.append(target)
                if isinstance(slug, str) and slug.strip():
                    related_records.append((location, slug, valid_related))
                    stats["related_links"] += len(valid_related)

        if "references" in entry:
            references = entry["references"]
            if not isinstance(references, list):
                report.error(f"{location}: 'references' must be an array")
            else:
                if not 1 <= len(references) <= 10:
                    report.error(f"{location}: 'references' must contain 1-10 items when present")
                for reference_index, reference in enumerate(references):
                    ref_location = f"{location} reference[{reference_index}]"
                    if not isinstance(reference, dict):
                        report.error(f"{ref_location}: must be an object")
                        continue
                    allowed = {"title", "url"}
                    missing_ref = {"title"} - reference.keys()
                    extra_ref = reference.keys() - allowed
                    if missing_ref:
                        report.error(f"{ref_location}: missing field(s): title")
                    if extra_ref:
                        report.error(
                            f"{ref_location}: unexpected field(s): "
                            + ", ".join(sorted(extra_ref))
                        )
                    title = reference.get("title")
                    if not is_text(title):
                        report.error(f"{ref_location}: 'title' must be a non-empty string")
                    elif has_newline(title) or not 2 <= len(title) <= 300:
                        report.error(
                            f"{ref_location}: 'title' must be a single line of 2-300 characters"
                        )
                    else:
                        check_text_hygiene(ref_location, "title", title, report)
                    if "url" in reference:
                        url = reference["url"]
                        if (
                            not isinstance(url, str)
                            or len(url) > 500
                            or not URL_RE.fullmatch(url)
                        ):
                            report.error(
                                f"{ref_location}: 'url' must be an http(s) URL of at most 500 characters"
                            )
                        else:
                            check_text_hygiene(ref_location, "url", url, report)

        if all(is_text(entry.get(field)) for field in BODY_FIELDS):
            prose_fields = list(BODY_FIELDS) + [
                field
                for field in OPTIONAL_STRING_FIELDS
                if is_text(entry.get(field))
            ]
            word_count = sum(len(str(entry[field]).split()) for field in prose_fields)
            if word_count < HARD_MIN_WORDS or word_count > HARD_MAX_WORDS:
                report.error(
                    f"{location}: body has {word_count} words; hard range is "
                    f"{HARD_MIN_WORDS}-{HARD_MAX_WORDS}"
                )
            elif not TARGET_MIN_WORDS <= word_count <= TARGET_MAX_WORDS:
                report.warn(
                    f"{location}: body has {word_count} words; target range is "
                    f"{TARGET_MIN_WORDS}-{TARGET_MAX_WORDS}"
                )

    aliases: dict[str, tuple[str, str]] = {}
    for alias, slug, location, own_term_norm in alias_records:
        normalized_alias = normalize_name(alias)
        if own_term_norm is not None and normalized_alias == own_term_norm:
            report.error(
                f"{location}: alias '{alias}' repeats the canonical term; remove it"
            )
            continue
        if normalized_alias in terms_norm and terms_norm[normalized_alias] != slug:
            report.error(
                f"{location}: alias '{alias}' collides with the canonical term "
                f"'{terms_norm[normalized_alias]}'"
            )
            continue
        if normalized_alias in aliases:
            other_alias, other_slug = aliases[normalized_alias]
            report.error(
                f"{location}: alias '{alias}' collides with '{other_alias}' for "
                f"'{other_slug}'"
            )
            continue
        aliases[normalized_alias] = (alias, slug)

    for location, slug, related in related_records:
        for target in related:
            if target not in seen_slugs:
                report.error(f"{location}: related target '{target}' does not exist")
            else:
                inbound[target] = inbound.get(target, 0) + 1

    for slug in sorted(seen_slugs):
        if inbound.get(slug, 0) == 0:
            report.warn(f"entry '{slug}': no other entry links to it (no inbound related links)")

    stats.update(
        {
            "slugs": seen_slugs,
            "used_categories": used_categories,
            "alias_count": len(aliases),
        }
    )
    return stats


def validate_lookups(
    lookups: Any, known_slugs: set[str], report: Report
) -> int:
    if not isinstance(lookups, list) or not lookups:
        report.error("lookups.json: must contain a non-empty JSON array")
        return 0

    expected = {"situation", "question", "start", "note"}
    seen_situations: set[str] = set()
    valid_maps = 0

    for index, item in enumerate(lookups):
        location = f"lookups[{index}]"
        if not isinstance(item, dict):
            report.error(f"{location}: must be an object")
            continue

        situation = item.get("situation")
        if is_text(situation):
            location = f"lookups[{index}] ({situation})"

        missing = sorted(expected - item.keys())
        extra = sorted(item.keys() - expected)
        if missing:
            report.error(f"{location}: missing field(s): {', '.join(missing)}")
        if extra:
            report.error(f"{location}: unexpected field(s): {', '.join(extra)}")

        for field in ("situation", "question", "note"):
            value = item.get(field)
            if not is_text(value):
                report.error(f"{location}: '{field}' must be a non-empty string")
            elif has_newline(value):
                report.error(f"{location}: '{field}' must be a single line")
            else:
                check_text_hygiene(location, field, value, report)

        if is_text(situation):
            normalized = normalize_name(situation)
            if normalized in seen_situations:
                report.error(f"{location}: duplicate situation")
            else:
                seen_situations.add(normalized)

        starts = item.get("start")
        if not isinstance(starts, list):
            report.error(f"{location}: 'start' must be an array of entry slugs")
        else:
            if not 1 <= len(starts) <= 5:
                report.error(f"{location}: 'start' must contain 1-5 entries")
            seen_starts: set[str] = set()
            for slug in starts:
                if not isinstance(slug, str) or not SLUG_RE.fullmatch(slug):
                    report.error(f"{location}: start target '{slug}' must be a kebab-case slug")
                    continue
                if slug in seen_starts:
                    report.error(f"{location}: duplicate start target '{slug}'")
                    continue
                seen_starts.add(slug)
                if slug not in known_slugs:
                    report.error(f"{location}: start target '{slug}' does not exist")

        valid_maps += 1

    return valid_maps


def validate_skill_file(report: Report) -> None:
    path = build.ROOT / "SKILL.md"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        report.error(f"SKILL.md: cannot read file: {exc}")
        return

    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        report.error("SKILL.md: missing YAML frontmatter delimited by --- lines")
        return
    frontmatter = match.group(1)
    name_match = re.search(r"(?m)^name:\s*(.+?)\s*$", frontmatter)
    if not name_match or name_match.group(1).strip() != "ui-design-dictionary":
        report.error("SKILL.md: frontmatter name must be ui-design-dictionary")
    description_match = re.search(r"(?m)^description:\s*\S.+$", frontmatter)
    if not description_match:
        report.error("SKILL.md: frontmatter must include a non-empty description")


def validate_playbook(report: Report) -> None:
    path = build.ROOT / "UNSLOP.md"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        report.error(f"UNSLOP.md: cannot read unslop playbook: {exc}")
        return
    if len(text.split()) < 300:
        report.error("UNSLOP.md: guide is unexpectedly short")
        return
    try:
        known = {entry["slug"] for entry in build.load_entries()}
    except (OSError, ValueError, TypeError, KeyError) as exc:
        report.error(f"UNSLOP.md: cannot load entries to check links: {exc}")
        return
    docs = {"LOOKUP.md", "INDEX.md", "ALIASES.md", "SKILL.md", "UNSLOP.md"}
    for token in sorted(set(re.findall(r"`([^`]+)`", text))):
        if token in docs:
            continue
        if token not in known:
            report.error(f"UNSLOP.md: backticked term '{token}' is not an entry slug")


def check_generated(report: Report) -> None:
    try:
        expected = build.generated_files()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        report.error(f"cannot render generated views: {exc}")
        return

    for relative, content in expected.items():
        path = build.ROOT / relative
        try:
            actual = path.read_text(encoding="utf-8")
        except FileNotFoundError:
            report.error(
                f"{relative}: generated file is missing; run: python tools/build.py"
            )
            continue
        except OSError as exc:
            report.error(f"{relative}: cannot read generated file: {exc}")
            continue
        if actual != content:
            report.error(
                f"{relative}: generated file is out of date; run: python tools/build.py"
            )

    for relative in build.unexpected_term_files(expected):
        report.error(
            f"{relative}: unexpected chapter in terms/; run: python tools/build.py "
            "to remove stale generated files"
        )


def main() -> int:
    report = Report()
    try:
        categories = build.load_categories()
        entries = build.load_entries()
        lookups = build.load_lookups()
        tags = build.load_json("tags.json")
    except (OSError, ValueError) as exc:
        print(f"FAILED: {exc}")
        return 1

    category_ids = validate_categories(categories, report)
    allowed_tags = validate_tags(tags, report)
    entry_stats = validate_entries(entries, category_ids, allowed_tags, report)
    lookup_count = validate_lookups(lookups, entry_stats["slugs"], report)
    validate_skill_file(report)
    validate_playbook(report)
    check_generated(report)

    print("UI Design Dictionary validation")
    print(
        f"  Categories: {len(category_ids)} planned; "
        f"{len(entry_stats['used_categories'])} currently used"
    )
    print(
        f"  Entries: {len(entry_stats['slugs'])}; aliases: {entry_stats['alias_count']}; "
        f"related links: {entry_stats['related_links']}"
    )
    print(f"  Lookup maps: {lookup_count}")

    for warning in report.warnings:
        print(f"warning: {warning}")
    for error in report.errors:
        print(f"error: {error}")

    if report.errors:
        print(
            f"FAILED: {len(report.errors)} error(s), "
            f"{len(report.warnings)} warning(s)."
        )
        return 1

    print(
        f"OK: content, lookups, and generated views are valid and in sync "
        f"({len(report.warnings)} warning(s))."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
