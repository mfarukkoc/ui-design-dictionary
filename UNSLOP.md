# How to Design an Unslop UI

This is the working method behind the dictionary's **Unslop & Design Intent** category. Use it when an interface works functionally but feels interchangeable, template-generated, or like generic "AI slop".

## What unslop means

Unslop is not a visual style. It does not mean dark mode, brutalism, retro type, noisy gradients, huge headlines, or breaking the grid. Replacing one trend with a louder trend is still slop.

An unslop interface is **specific, intentional, coherent, and usable**:

- **Specific:** it could only belong to this product, audience, and job. The content, hierarchy, and details come from the real domain, not from a generic SaaS landing-page kit.
- **Intentional:** visual choices can be explained. Type, color, spacing, imagery, motion, and words follow from a point of view and constraints.
- **Coherent:** the same logic carries through every screen and state. Nothing looks pasted in from a different product.
- **Usable:** novelty never buys its way past clarity, accessibility, performance, or platform conventions.

If a change makes the screen more distinctive but harder to use, it is not unslop. It is just a different kind of noise.

## 1. Start from product truth, not from a look

Before touching type or color, write down:

- **Who uses this, and in what situation?** A warehouse manager on a rugged tablet at arm's length is a different problem from a designer browsing a portfolio at a desk.
- **What is the one job of this screen?** One primary outcome, a few supporting actions, everything else secondary.
- **What is the product's real advantage or character?** Speed, precision, calm, craft, abundance, trust, play, local knowledge. Pick the qualities the product actually has.
- **What content is non-negotiable?** Real labels, data, edge cases, legal text, names, prices, errors.
- **What constraints are real?** Brand rules, platform conventions, accessibility requirements, performance budget, existing design system, team size.

Generic UIs often begin with a layout and ask content to fit it. Unslop begins with the content and asks what structure it needs. Use `real-content-first`, `task-analysis`, and `user-flow` to replace "a hero section and three cards" with a page that serves the actual job.

## 2. Choose a point of view you can defend

A design point of view is a sentence or two about how this product should feel and why. "Modern and clean" is not a point of view; almost anything can be called modern and clean. Better examples:

- "An instrument panel for analysts: dense, quiet, scannable, with one obvious next action and no decoration that competes with the data."
- "A neighborhood bookstore's reading list: warm, editorial, type-led, with covers and staff notes treated as the main content."
- "A field-service app for gloved hands: very large targets, few words, high contrast outdoors, and offline recovery on every screen."

A point of view turns preferences into decisions: why this typeface, why this grid, why this density, why this color. Read `design-point-of-view` and `art-direction`. You do not need a moodboard with twenty references; you need a clear stance and two or three references you can explain. Use `reference-deconstruction` to extract principles instead of copying skins.

## 3. Replace placeholders with real material early

Most generic interfaces are designed around perfect demo content. Then real use breaks them: long names, no data, huge numbers, empty accounts, slow networks, multilingual labels, error messages, permissions.

Fill the layout with representative real content and extremes before choosing final visuals:

- longest and shortest labels;
- zero, one, many, and too many items;
- long numbers, currencies, dates, and names;
- empty, loading, partial, stale, offline, permission-denied, and error states;
- real actions and their consequences.

This is `real-content-first`, supported as applicable by `empty-states`, `loading-states`, `error-states`, `offline-first`, and `permission-prompts`. If the design only works with beautiful mock data, it is not finished.

## 4. Make a small visual system and commit to it

Unslop usually shows up as coherence, not as more elements. Define a small set of decisions and apply them consistently.

### Typography

- Choose typefaces for a reason: reading comfort, editorial character, data clarity, platform fit, or a match to the brand. Start with `typeface-classification` and `font-pairing`.
- Set a `type-scale` for clear `visual-hierarchy`, not a different size for every card.
- Tune `measure` and `line-height` for actual reading. Dense dashboards and long-form pages need different settings.
- Use one expressive display face or weight as a deliberate accent. Do not make every label bold, uppercase, tracked, and huge.

### Color

- Start from a `color-palette` with a purpose for every hue, then map roles with `semantic-color`: surface, background, border, text, accent, warning, danger, success.
- Use `accent-color` sparingly. If everything is a bright gradient, nothing is emphasized.
- Check `color-contrast` with real states, especially disabled, focus, placeholder, hover, and dark mode. Verify with users or standard tools; do not eyeball it.
- Build `dark-mode` as its own system with semantic tokens, not as an automatic inversion.
- Treat `gradient` as a material choice. A gradient needs a reason (depth, lighting, atmosphere, data encoding). Purple-to-blue decoration with no relationship to the product is the cliché because it could belong to anything.

### Layout and surface

- Use a `grid-system` or other composition logic to guide alignment, then compose with hierarchy and whitespace rather than filling every cell.
- Vary layout where content demands it: a dashboard, an article, a checkout, and a media library should not all become rows of equal rounded cards.
- Use `cards`, borders, shadows, and `elevation` only where grouping or layering needs them. A page is not automatically better because each paragraph is inside a floating card.
- Pick density (`info-density`) for the work. Not every screen should be airy, and not every screen should be compact.

### A signature element, if it earns its place

Consider one memorable move that fits the product's purpose: a distinctive data visualization, an unusual but readable grid, a type-led editorial moment, a tactile transition, a specific illustration language, or an annotation style. A signature element is optional—a speed-first utility, a simple single-purpose tool, or a sensitive workflow may be better with quiet convention and consistency. When you do use one, repeat it with restraint rather than letting five "signatures" compete.

Read `signature-element`, `visual-metaphor`, `visual-rhythm`, and `creative-constraints`. Constraints are useful when they follow from product truth, not from a fixed recipe. As an illustrative starting kit—not a rule—a small product might begin with two typefaces, a few neutral roles, one accent, one motion idea, and one layout motif, then adapt those choices to its content, brand, and accessibility needs. The point is coherence and fewer arbitrary decisions, not someone else's count.

## 5. Design the whole interaction, not just the hero state

Generic UIs often have one polished screen and no plan for how people get there, what happens next, or what happens when something fails.

For each flow, work through:

1. **Entry and orientation:** Where did the user come from? What is the title, navigation state, and first next action? See `navigation`, `information-architecture`, `wayfinding`, and `onboarding`.
2. **Decision and input:** Is the right control being used? Are labels visible, validation forgiving, and errors specific? See `form-layout`, `form-labels`, `input-validation`, and `error-messages`.
3. **Feedback:** What happens immediately after action? Use `interface-feedback`, `loading-states`, `microinteractions`, and `motion-continuity`.
4. **Branches:** Empty, no-results, partial, offline, permission, and error states. See `empty-states`, `error-states`, `offline-first`, and `permission-prompts`.
5. **Consequence:** Is the action reversible? Is destructive behavior confirmed or undoable? See `destructive-actions` and `toasts`.
6. **Return and recovery:** Back button, refresh, deep link, timeout, retry, session expiry. See `browser-history`, `deep-linking`, and the undo and confirmation guidance in the relevant entries.

An unslop product is not just distinctive on the landing page; its flows are thought through at the edges. Use `user-flow`, `user-journey-map`, `wireframe`, and `prototype` to map and test those paths before visual polish.

## 6. Edit the content like a designer

Words are part of the interface. Generic products say "Elevate your workflow", "Seamlessly integrate", "Unlock insights", "Submit", "Something went wrong", and "No data". These phrases are signals of slop because they could describe anything and tell the user nothing.

- Write **specific copy**: name the object, the action, and the outcome.
- Use **action labels** that match what happens: "Create invoice", "Send invite", "Delete 12 files".
- Make **error messages** say what happened, what it affects, and what to do next.
- Make **empty states** explain what goes here and how to start.
- Keep **tone of voice** consistent, but let urgency and error contexts change the register.
- Write **plain language**, then keep it scannable with headings and structure.

Read `specific-copy`, `microcopy`, `action-labels`, `error-messages`, `plain-language`, and `scannable-copy`.

## 7. Use motion and effects with a job

Motion should clarify causality, continuity, or status—not fill silence. Use `easing-curves`, `duration`, `choreography`, and `spring-physics` to tune feel, not as a checklist. A short ease-out on a button press or a shared-element transition can do more than a page of animated cards.

Respect `reduced-motion` and test `animation-performance`. Avoid infinite decorative loops that steal attention from the task.

## 8. Make it accessible and platform-right before calling it distinctive

Contrast, target size, focus order, keyboard access, semantics, captioning, and labels are not optional constraints after the "creative" work. They shape the design. Use `wcag`, `semantic-html`, `keyboard-accessibility`, `focus-management`, `screen-reader-accessibility`, and `aria`.

On phones, check `touch-targets`, `thumb-zone`, `safe-area`, `mobile-keyboard`, and `gesture-design`. On the web, check `browser-history`, `deep-linking`, and `progressive-web-app` behavior. Do not hide essential actions behind gestures that do not advertise themselves.

## 9. Critique against intent, not taste

Run a design critique with the brief on the table. A useful critique asks:

- Can I tell what this product is for and what to do first within a few seconds?
- What is the one thing I will remember? Is it meaningful or just decorative?
- Which elements are here because of a template, and which because the content needs them?
- If I remove half the decoration, does the interface get clearer or just plainer?
- What happens at 320 px, with 200 characters of text, no data, slow network, keyboard-only use, screen reader, and in another language?
- Does the interface look coherent across screens, or only in one screenshot?
- What would a real user in this domain recognize as true, useful, or respectful?

Read `design-critique`, `heuristic-evaluation`, `usability-testing`, and `visual-hierarchy`. Preference is valid feedback, but do not let it masquerade as a usability defect or vice versa.

## A practical slop audit

Use this as a starting list, not a score:

1. Replace every vague headline and button label with a specific one.
2. Delete decorative elements that do not aid hierarchy, comprehension, or identity.
3. Check that at least one choice could only belong to this product.
4. If a signature element genuinely belongs to the product, make it clear and keep the rest quieter; do not force one.
5. For screens that load, list, or update data, check the applicable empty, loading, partial, error, stale, and offline states; for interactive controls, check disabled and focus states; and check every screen at narrow widths.
6. Test one full flow with keyboard and a screen reader.
7. Open the page with slow loading and an unstable network.
8. Compare with one reference you can explain; remove anything copied without adaptation.
9. Ask someone unfamiliar with the project what it is for and what to do next.
10. Fix usability and accessibility problems before adding more personality.

## What not to do

- Do not "unslop" by piling on trends, textures, filters, animations, gradients, or giant type.
- Do not hide navigation, labels, or recovery actions behind cleverness.
- Do not sacrifice contrast, target size, performance, or platform conventions for a look.
- Do not assume AI-made work is always slop or human-made work is always intentional. Judge the output.
- Do not treat a brand palette as a design system. Identity needs hierarchy, composition, content, and interaction.

## Related entries

Start with `unslop-ui`, `ai-slop-aesthetic`, `design-point-of-view`, `art-direction`, `signature-element`, `visual-metaphor`, `creative-constraints`, `reference-deconstruction`, and `design-critique`. Then use `LOOKUP.md` to branch into visual foundations, typography, color, layout, interaction, content, accessibility, UX flows, platform UX, design systems, research, and UI engineering.
