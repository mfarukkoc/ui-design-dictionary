# UI Design Dictionary

A decision-oriented UI/UX reference and agent skill for designing and reviewing user-facing web and mobile apps. Instead of stopping at definitions, each entry explains when a pattern fits, how it works, its trade-offs, a concrete example, common misconceptions, and related alternatives.

**Current corpus:** 164 entries across 18 categories, with 704 aliases, 816 related links, and 17 task/symptom lookup maps.

**Website:** [design.mfarukkoc.com](https://design.mfarukkoc.com/) — the illustrated companion to this repository, with an animated visual note for every entry, full-text search, categories, and reading paths.

## What's inside

| Category | Entries |
|---|---:|
| Unslop & Design Intent | 9 |
| Visual Foundations | 9 |
| Typography | 9 |
| Color & Contrast | 9 |
| Layout & Responsive Design | 9 |
| Interaction & Feedback | 9 |
| Forms & Input | 9 |
| Navigation & Information Architecture | 9 |
| Components & Patterns | 9 |
| Motion & Animation | 9 |
| Accessibility & Inclusive Design | 12 |
| Content & Microcopy | 8 |
| Data Display & Dashboards | 9 |
| Design Systems | 8 |
| User Research & Validation | 8 |
| UI Engineering & Performance | 8 |
| UX Flows & Product Experience | 10 |
| Web & Mobile App Platform | 11 |

Unslop guidance is a first-class part of the skill: [UNSLOP.md](UNSLOP.md) is a practical playbook for making interfaces feel specific and intentional rather than generic, template-like, or AI-slop. It covers diagnosis, point of view, optional signature elements, real content, visual systems, end-to-end UX flows, specific copy, motion, accessibility, critique, and a practical audit.

## Quick start

### 1. Clone the repository

```bash
git clone https://github.com/mfarukkoc/ui-design-dictionary.git
cd ui-design-dictionary
```

To update an existing clone later, run `git pull --ff-only` from the repository folder.

If you only plan to use the skill through an agent, you can skip this clone and use the agent-specific install command below instead.

### 2. Install for your agent

This repository follows the open Agent Skills `SKILL.md` layout. Keep the whole folder intact, with [SKILL.md](SKILL.md) at its root, and place it where your agent looks for skills. Each command below installs a copy into the agent's skill directory. The steps use Bash syntax; on Windows PowerShell, create parent folders with `New-Item -ItemType Directory -Force -Path <path>` and use paths such as `$HOME\.claude\skills\ui-design-dictionary`.

#### Claude Code

Claude Code reads personal skills from `~/.claude/skills/` and project skills from `.claude/skills/`.

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/mfarukkoc/ui-design-dictionary.git ~/.claude/skills/ui-design-dictionary
```

Start a new Claude Code session. Invoke the skill with `/ui-design-dictionary`, or ask a matching UI/UX question and let Claude load it automatically. For one project only, clone into that project's `.claude/skills/ui-design-dictionary` instead.

#### Codex

Codex reads personal skills from `~/.agents/skills/` and repository skills from `.agents/skills/`.

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/mfarukkoc/ui-design-dictionary.git ~/.agents/skills/ui-design-dictionary
```

In Codex CLI or the IDE extension, run `/skills` or type `$` to mention `ui-design-dictionary`. Codex can also choose it automatically when the task matches. Newer Codex CLI releases omit skill descriptions from the initial list by default, so an explicit mention is the most reliable trigger. For one project only, clone into `.agents/skills/ui-design-dictionary` at that project's repository root.

#### Gemini CLI

Install from GitHub with Gemini's skill manager:

```bash
gemini skills install https://github.com/mfarukkoc/ui-design-dictionary.git
```

Confirm the prompt, then run `gemini skills list` to verify. In a session, `/skills list` shows discovered skills and `/skills reload` refreshes them. Ask a matching UI/UX question and approve the activation prompt. To install manually instead, clone into `~/.gemini/skills/ui-design-dictionary` or the cross-tool `~/.agents/skills/ui-design-dictionary`. Add `--scope workspace` to the install command to restrict it to the current project.

#### Antigravity (Google)

Google's Gemini CLI documentation notes that unpaid and Google One users moved to Antigravity CLI in June 2026. Antigravity reads the same `SKILL.md` format. For personal use across the Antigravity App, CLI, and IDE extensions, install at `~/.gemini/config/skills/`; the cross-tool location `~/.agents/skills/` also works.

```bash
mkdir -p ~/.gemini/config/skills
git clone https://github.com/mfarukkoc/ui-design-dictionary.git ~/.gemini/config/skills/ui-design-dictionary
```

In the Antigravity App, invoke `/ui-design-dictionary` or let it activate automatically. In Antigravity CLI, use `/skills` to list skills, `/ui-design-dictionary` to invoke it, or `/skills reload` after adding it. Workspace skills live in `.agents/skills/` inside the project.

#### Other agents or chat apps

If your agent does not discover skill folders, add a pointer to its instruction file or paste it into the chat:

```text
For UI/UX design and review tasks, read <path-to-repo>/SKILL.md first. For unslop or generic-UI work, also read <path-to-repo>/UNSLOP.md.
```

Use `AGENTS.md` (Codex, Antigravity), `CLAUDE.md` (Claude Code), or `GEMINI.md` (Gemini CLI, Antigravity), or tell the chat to read the files from your local checkout.

You can also read the Markdown files directly in any editor or browser; no agent, network connection, or runtime is required for manual lookup.

Official references: [Claude Code skills](https://code.claude.com/docs/en/skills), [Codex skills](https://learn.chatgpt.com/docs/build-skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/), and [Antigravity skills](https://antigravity.google/docs/skills/).

## How to use it

### With an AI agent

Ask for the skill by name, or describe a task that matches its description. Example prompts:

```text
Use the ui-design-dictionary skill and UNSLOP.md to redesign this dashboard for a field-service app. Make it specific to the domain instead of generic SaaS, and keep WCAG AA and mobile constraints.
```

```text
Review this signup flow for UX flow gaps, form errors, missing states, accessibility, and mobile usability. Cite the relevant dictionary entries and explain the trade-offs.
```

```text
Our interface feels like generic AI slop. Use the ui-design-dictionary skill to diagnose the specific causes and propose a focused visual direction, with an optional signature element only if it earns its place.
```

You can provide screenshots, code, or copy alongside the request. The dictionary supplies design judgment and reference material, not live data or a substitute for testing with users.

### Browse the dictionary manually

Prefer browsing visually? The illustrated companion site at [design.mfarukkoc.com](https://design.mfarukkoc.com/) covers all 164 entries with an animated visual note for each, plus search, categories, related entries, the Unslop playbook, and 17 reading paths.

1. **Know the term?** Open [INDEX.md](INDEX.md), find the term by category, then read its section in the matching chapter under `terms/`.
2. **Know an acronym, alternate name, or close search term?** Search [ALIASES.md](ALIASES.md), then open the canonical entry it names.
3. **Know the problem rather than its name?** Start with [LOOKUP.md](LOOKUP.md) for a short reading order. It covers 17 situations, including "The UI feels generic or AI-generated", "Mapping a user flow before building screens", "Shipping a web app or mobile app", and "Localizing an interface for another language".
4. **Trying to make the UI less generic?** Start with [UNSLOP.md](UNSLOP.md), then follow its entry links and the matching route in [LOOKUP.md](LOOKUP.md).
5. **Need full-text detail?** Search the Markdown chapters under `terms/` for mechanisms, failure names, examples, or phrases from an entry's prose, then follow the `Related` links.

The canonical structured content lives in [entries.json](entries.json). The Markdown reading views are generated from it.

### Use it well

- Read **When to use it** and **Trade-offs and pitfalls** before applying an entry. UI guidance depends on audience, content, platform, brand, and context; treat entries as conditions and trade-offs, not laws.
- Treat accessibility as part of every UI decision—contrast, keyboard and focus behavior, touch targets, motion preferences, semantics, and content—not as a late checklist.
- For web and mobile products, account for platform conventions, browser history, safe areas, keyboards, permissions, performance, and network-loss behavior. Do not assume one platform's habits translate directly.
- Prefer specific content, hierarchy, and a coherent point of view over trend collection. Avoid both default template/AI-slop patterns and "unslop" that is merely quirky, noisy, or unreadable.
- Treat numbers in examples as illustrative unless the entry cites a standard or measurement. A missing term is a gap in this dictionary, not evidence that no suitable pattern exists.

## Repository layout

| Path | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Agent-facing entry point: when to use the skill, how to look up terms, and where to start for unslop work. |
| [UNSLOP.md](UNSLOP.md) | Hand-authored playbook for designing and auditing non-generic UIs. |
| [INDEX.md](INDEX.md) | Generated index of all terms grouped by category, with slugs and chapter pointers. |
| [ALIASES.md](ALIASES.md) | Generated map from acronyms, alternate names, and search terms to canonical entries. |
| [LOOKUP.md](LOOKUP.md) | Generated problem-first reading routes from [lookups.json](lookups.json). |
| `terms/` | 18 generated chapter files containing the full entry text, grouped by category. |
| [entries.json](entries.json) | Canonical source for all 164 entries. |
| [categories.json](categories.json) | The 18-category taxonomy and display order. |
| [tags.json](tags.json) | Controlled cross-cutting facets used by entry tags. |
| [lookups.json](lookups.json) | Curated task and symptom maps. |
| [tools/](tools/) | Optional maintainer tooling: [build.py](tools/build.py), [validate.py](tools/validate.py), [entry.schema.json](tools/entry.schema.json), and the [authoring contract](tools/README.md). Not needed for agent setup or lookup. |

## Maintenance (optional, for contributors)

Agent setup and normal lookup need no Python or runtime. The following tools are only for editing and maintaining the dictionary. They require **Python 3.10 or newer** and have **no third-party dependencies**.

From the repository root, check that generated views are current and validate the corpus:

```bash
python -B tools/build.py --check
python -B tools/validate.py
```

Both commands should exit with code `0`. `build.py --check` confirms the generated views are current; `validate.py` checks content, aliases, links, lookups, the skill frontmatter, the unslop guide, and generated-view parity. If `python` is not the Python 3 command on your system, use `python3` or `py -3`; the optional `-B` flag prevents Python from writing `__pycache__` files.

Generated files are [INDEX.md](INDEX.md), [ALIASES.md](ALIASES.md), [LOOKUP.md](LOOKUP.md), and `terms/*.md`. Do not edit them by hand; edit the source JSON files or [UNSLOP.md](UNSLOP.md) / [SKILL.md](SKILL.md), then rebuild.

To add or change a term:

1. Edit [entries.json](entries.json) (and [lookups.json](lookups.json) when the change opens a new problem-first route).
2. For unslop guidance changes, edit [UNSLOP.md](UNSLOP.md) directly. Dictionary references in it are written as backticked slugs, and validation checks that they exist.
3. Regenerate the Markdown views:

   ```bash
   python -B tools/build.py
   ```

4. Validate the corpus and confirm generated views are current:

   ```bash
   python -B tools/validate.py
   python -B tools/build.py --check
   ```

Keep generated-file updates in the same commit as the source change. See [tools/README.md](tools/README.md) for the full entry contract, field limits, tagging rules, related-link requirements, and validation checks.
