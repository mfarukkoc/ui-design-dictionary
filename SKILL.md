---
name: ui-design-dictionary
description: Decision-oriented lookup for UI and UX design across web and mobile apps. Use when choosing typography, color, layout, components, motion, forms, navigation, accessibility, or research methods; when reviewing an interface; or when making a UI less generic, less template-like, or less AI-slop—see UNSLOP.md for the anti-generic design method.
---

# UI Design Dictionary

A local, tool-neutral reference for designing and reviewing user-facing interfaces and apps on the web and mobile. No network access is needed. This version covers **164 entries across 18 categories**, including Unslop & Design Intent, visual craft, interaction, forms, navigation, accessibility, content, data display, design systems, UX flows, platform UX, research, and UI engineering.

The illustrated companion website is at [design.mfarukkoc.com](https://design.mfarukkoc.com/); it covers the same entries with an animated visual note, search, and reading paths.

All paths below are relative to this skill's folder.

## Look up a term

1. Know the term or a few words? Search `INDEX.md`, which has one line per term grouped by category and a pointer to its chapter. Open `terms/<category>.md` and read the matching heading.
2. Know only an acronym, alternate name, or close search term? Search `ALIASES.md`, then open the canonical entry it names.
3. Know the interface problem rather than its name? Start with `LOOKUP.md` for a short reading order of relevant entries.
4. If the index and lookup miss, search the files under `terms/` for the phrase; then follow `Related` links to compare alternatives.

`entries.json` is the canonical structured content. `INDEX.md`, `ALIASES.md`, `LOOKUP.md`, and `terms/` are generated from the source files; do not edit them directly.

## Make an interface less generic (unslop)

When the request is to make a UI feel less generic, less "AI-generated", or more distinctive, **read `UNSLOP.md` first**, then follow its entry links and the matching routes in `LOOKUP.md`. It covers diagnosis, choosing a point of view, an optional signature element, real content, visual system choices, critique, and avoiding the opposite failure—novelty that hurts usability or accessibility.

## Use it well

- Read **When to use it** and **Trade-offs and pitfalls** before applying an entry. UI guidance depends on audience, content, platform, brand, and context; treat entries as conditions and trade-offs, not laws.
- Accessibility is part of every UI decision—not a late checklist. Check color contrast, keyboard and focus behavior, touch targets, motion preferences, semantics, and content when choosing a pattern.
- For web and mobile development, account for platform conventions, browser history, safe areas, keyboards, permissions, performance, and network-loss behavior. Do not assume one platform's habits translate directly.
- Prefer specific content, hierarchy, and a coherent point of view over trend collection. Avoid both default template/AI-slop patterns and "unslop" that is merely quirky, noisy, or unreadable.
- Use the dictionary as reference material alongside the actual product, users, code, and measurements—not as a substitute for them. A missing term is a gap in this dictionary, not evidence that no suitable pattern exists.
