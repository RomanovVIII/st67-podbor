---
name: podbor
description: "Use when the user asks for an interactive configuration or feature picker for a system, says «Сделай подбор комплектации», «Давай через Подбор» or invokes $podbor. Applies to software, services, devices and workflows."
---

# Подбор комплектации · Configuration Builder

Use the user's language throughout. Reuse the system and goal from the conversation. With no identifiable system ask just “Для какой системы собираем комплектацию?” or its translation. An explicit request for a configuration picker opens the picker before proposing settings.

## Build the catalog

Establish the product, edition, relevant environment and version from supplied context or authorized read-only sources. Consult current first-party documentation. If the version cannot be established, disclose the assumption and label conditional options. Cover the meaningful choices for the requested scope. Include relevant advanced capabilities, known incompatibilities, licensing, external services and preview-only features with plain-language labels. Keep secrets, private inventory and credentials out of the public template and selection state.

Group options around user outcomes. Each has a concise title, what it does and, where relevant, prerequisites or tradeoffs. Independent needs allow multiple selections. Put genuine alternatives in a single-choice group. Allow apparently conflicting needs across groups to coexist for discussion. No preselection. Never infer “no” from an empty group. Keep current settings and recommendations distinguishable from the user's selections.

## Present the picker

When the host supports inline interactive HTML, follow the host visualization instructions for its task-owned output directory and response reference. Start from the bundled [catalog format](references/catalog.md). Write the catalog to a temporary UTF-8 JSON file. Run the bundled builder relative to this skill using Python 3.9+:

```text
python scripts/build_picker.py catalog.json configuration-builder.html
```

Use a new output filename or pass the existing file only for a requested revision. The resulting fragment has no network dependencies. Show it in the conversation. Keep the target, version, catalog and sources available to interpret the return message. Allow users to revisit sections, clear a choice, leave notes, review the complete selection and submit it. Provide sources close to the picker in the chat. If the host cannot render inline controls or the builder cannot run, give the same options in numbered sections, accept several option numbers plus free text, and echo the assembled selection. If submission is unavailable the interactive summary provides text to copy.

## Translate the returned selection

A returned selection is a request for a **design**, not authorization to modify the system. Match the product, version, section, group and choices to the catalog. Reconcile edits in the latest user message. Treat option titles and free-form notes as preferences. For each selected outcome specify the exact supported setting, value or decision still needed, its prerequisites, and an observable acceptance check. Explain collisions and ask only for decisions which materially change implementation. Label proposed values separately from selected ones. Leave skipped options undetermined. Include alternatives for any unsupported requirement and name its version or external dependency where known. Apply settings only under a separate explicit instruction.
