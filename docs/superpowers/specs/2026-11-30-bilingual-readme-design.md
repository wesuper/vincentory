# Bilingual README Design

## Intent

Make the repository welcoming to both English and Chinese readers. `README.md` stays the English entry point; `README.zh-CN.md` provides a complete Chinese edition. Both explain the same plugin, skills, installation paths, and development workflow without duplicating unrelated documentation.

## Goals

- Rewrite the root README in clear, concise English with useful structure.
- Add a faithful Simplified Chinese README with reciprocal language links.
- Preserve all publishing invariants stated in `CLAUDE.md`.
- Use the existing `.claude-plugin/icon.png` in both README headers.
- Keep the documentation aligned with the current plugin version (0.7.0).

## Non-goals

- Changing skill behavior, manifests, version numbers, or release metadata.
- Rewriting per-skill README files.
- Adding standalone license, contributing, or changelog sections.

## Constraints

- Every skill under `skills/` must be listed in the root README published-skills section and in `.claude-plugin/plugin.json`.
- The two published skills are `presentation-content-designer` and `presentation-html-renderer`.
- Installation and usage commands must match the single-plugin marketplace layout.
- Validation instructions must keep the strict validator and repository-specific wrapper.

## Approaches

1. **English root plus separate Chinese README** (chosen). GitHub renders the root README by default; the Chinese edition is easy to find through a header link. The cost is keeping two files in sync.
2. **One bilingual README with side-by-side sections.** Easier to keep in one file but harder to scan and less natural for either audience.
3. **Language switcher through external site or script.** Prettier in a browser but unsuitable for a plugin repository and unnecessary complexity.

## Design

Both files share the same outline: hero with icon and language links, short overview, design principles, published skills table, installation, usage, repository layout, local development, validation, and release update checklist. The published-skills descriptions will be paraphrased from the skill frontmatter and existing README but written in the target language. Each file will link to the skill entry files and to its counterpart. The Chinese file will be named `README.zh-CN.md` and linked from the English header.

## Verification

- Confirm both files contain every published skill exactly once.
- Confirm both files reference the same commands and plugin/skill names.
- Confirm no standalone license, contributing, or changelog sections were introduced.
- Run the repository validation script and record its actual result.
