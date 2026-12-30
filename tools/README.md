# Authoring and maintenance

The skill has one structured source for content and generated Markdown reading views. No third-party packages are needed; use Python 3.10 or newer.

## Files

| File | Role |
|---|---|
| `entries.json` | Canonical entries. Add or edit terms here. |
| `categories.json` | The 18-category UI taxonomy and display order. |
| `tags.json` | Controlled cross-cutting facets allowed in an entry's `tags`. |
| `lookups.json` | Curated task and symptom maps used to generate `LOOKUP.md`. |
| `tools/entry.schema.json` | Editor-facing JSON Schema for one entry. `validate.py` is authoritative and also checks editorial rules. |
| `tools/build.py` | Generates `INDEX.md`, `ALIASES.md`, `LOOKUP.md`, and `terms/*.md`. |
| `tools/validate.py` | Checks content, aliases, links, lookups, the skill frontmatter, `UNSLOP.md` entry references, and generated-view parity. |

Generated files are `INDEX.md`, `ALIASES.md`, `LOOKUP.md`, and `terms/*.md`. Do not edit them by hand. `tools/build.py` also removes stale Markdown chapters from `terms/` when a category no longer has entries. `SKILL.md` and `UNSLOP.md` are hand-authored and are not generated.

## Change workflow

Run these commands from this skill's folder (or pass the full script path):

```text
python tools/build.py
python tools/validate.py
```

`python tools/build.py --check` checks whether the generated views are current without writing them. `validate.py` also fails when they are stale.

To add an entry:

1. Add one object to `entries.json`. Required fields are `slug`, `term`, `category`, `short`, `what`, `useWhen`, `how`, `tradeoffs`, `example`, `tags`, and `related`. Optional fields are `aka`, `misconception`, `whereYouMeetIt`, and `references`.
2. Use a stable kebab-case slug. Put alternative names, acronyms, and close search terms in `aka`; do not create a second entry for a synonym. Do not repeat the canonical term as an alias.
3. Give the entry exactly one primary `category` id from `categories.json` and one to three facets from `tags.json`.
4. Link two to five existing entry slugs in `related`. Add the linked entries first rather than leaving a dangling link. Related links describe alternatives, prerequisites, or ideas that change the trade-off.
5. Keep the one-sentence `short` definition self-contained, 12-32 words and 40-220 characters. Target 220-450 words for the body sections, with a hard allowed range of 180-600. Explain what it is, when it fits and does not fit, how it works, what it costs, and give a concrete scenario.
6. Cite standards or contested claims in `references` when a source matters. A reference may have a `title` and an optional `url`.
7. If the entry opens a new development question, add or update a map in `lookups.json`. Each map has `situation`, `question`, an ordered `start` list of one to five existing slugs, and a concise `note`.
8. Run `python tools/build.py`, then `python tools/validate.py`.

For changes to the anti-generic design guidance, edit `UNSLOP.md` directly. Keep it aligned with the entries, and write dictionary references as backticked slugs (for example `` `unslop-ui` ``); validation checks those references against the corpus. `LOOKUP.md` includes a starting route for "The UI feels generic or AI-generated".

## What validation catches

- Invalid JSON shapes, missing or unexpected fields, malformed slugs and references.
- Duplicate slugs, canonical terms, aliases, category labels, or lookup situations.
- Aliases that collide with another entry's canonical term or with a different alias.
- Unknown categories, unknown tags, duplicate tags, and duplicate related targets.
- Missing related entries or lookup targets, and self-links.
- Short summaries or body sections outside their length limits, and entries outside the target word count (reported as warnings).
- Entries with no inbound related links (reported as warnings).
- Missing or stale generated views, unexpected chapter files, and a malformed `SKILL.md` frontmatter.
- Missing or too-short `UNSLOP.md`, or a backticked entry slug in it that does not exist.
