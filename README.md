<div align="center">

<img src=".claude-plugin/icon.png" alt="vincentory plugin icon" width="96">

# vincentory

Reusable agent skills for disciplined engineering and productivity workflows.

[English](README.md) · [简体中文](README.zh-CN.md)

</div>

`vincentory` is both a **Claude Code plugin** and a **single-plugin marketplace**. It ships small, focused skills that turn rough material into reviewable engineering documents and presentation-ready HTML.

## Why vincentory

- **Focused skills**: each skill owns one clear stage of a workflow.
- **Composable**: skills can be used together without hidden dependencies.
- **Evidence-first**: claims, assumptions, and sources stay distinguishable.
- **Maintainable**: one flat skill directory, synchronized manifests, explicit publishing checks.
- **Safe by default**: no destructive operations, secret leakage, or guessed intent.

## Published skills

| Skill | What it does | Use it when |
| --- | --- | --- |
| [`presentation-content-designer`](skills/presentation-content-designer/SKILL.md) | Turns ideas, outlines, interviews, and reference material into an arguable presentation, page-by-page speaker notes, an evidence ledger, and renderer-neutral handoff files. | You need to clarify, research, structure, or write a report, technical review, change proposal, or promotion defense. It does not produce HTML or CSS. |
| [`presentation-html-renderer`](skills/presentation-html-renderer/SKILL.md) | Converts finished content into a single-file, 16:9 HTML presentation with four themes, charts, speaker view, presenter notes, rehearsal timing, grid navigation, and dual-screen support. | You need an H5 deck, web slides, projector-ready output, a theme change, or a visual pass over existing content. |

The skills work independently, and they form a complete content-to-screen workflow when used together:

```text
raw material → presentation-content-designer → presentation.md + handoff.json
             → presentation-html-renderer   → single-file HTML deck
```

> [!NOTE]
> Everything under `skills/` ships with the plugin. Keep work-in-progress skills outside this repository or on a separate branch.

## Installation

### GitHub marketplace

From Claude Code:

```text
/plugin marketplace add wesuper/vincentory
/plugin install vincentory@vincentory
```

CLI equivalents, if supported by your Claude Code version:

```bash
claude plugin marketplace add wesuper/vincentory
claude plugin install vincentory@vincentory
```

### Local checkout

From the repository root:

```text
/plugin marketplace add .
/plugin install vincentory@vincentory
```

## Usage

Invoke a skill with the `/vincentory:` prefix:

```text
/vincentory:presentation-content-designer
/vincentory:presentation-html-renderer
```

Start with `presentation-content-designer` when the argument, evidence, or narrative is still unsettled. Start with `presentation-html-renderer` when the content is ready and the task is visual delivery. See [`skills/README.md`](skills/README.md) for the combined workflow and quality gates.

## Repository layout

```text
vincentory/
├── .claude-plugin/
│   ├── icon.png
│   ├── marketplace.json
│   └── plugin.json
├── skills/
│   ├── presentation-content-designer/
│   └── presentation-html-renderer/
├── scripts/
│   ├── link-skills.sh
│   └── validate-plugin.sh
├── README.md
├── README.zh-CN.md
└── package.json
```

Skills live directly under `skills/<skill-name>/SKILL.md`. There is no category layer: Claude Code discovers this shape automatically, and anything nested below `skills/` still ships with the plugin.

## Local development

Link published skills into `~/.claude/skills/` for use outside this repository:

```bash
./scripts/link-skills.sh
```

Edit skills at `skills/<skill-name>/SKILL.md`. When adding a skill:

1. Create `skills/<skill-name>/SKILL.md` with valid frontmatter; the directory name must equal `name`.
2. Add its path to the `skills` array in `.claude-plugin/plugin.json`.
3. Add it to the published-skills table in this README and in `README.zh-CN.md`.
4. Run validation.

Every published skill must be listed in both the root README and `.claude-plugin/plugin.json`. See the [publishing invariants](CLAUDE.md#publishing-invariants) in `CLAUDE.md`.

## Validation

```bash
claude plugin validate . --strict   # strict plugin manifest validation
npm run validate                    # repository wrapper for the strict validator
npm run validate:skill              # deck structure, notes contract, theme contrast
npm run test:skill                  # regenerate the example deck, then validate
```

The repository currently emits one known root `CLAUDE.md` warning, so raw strict validation exits nonzero. `npm run validate` runs the strict validator while allowing only that specific warning; any other warning or error still fails. If `claude` is unavailable or the subcommand is unsupported, record the raw error instead of claiming a successful validation. Skill-level checks do not replace the publishing invariants check.

## Releasing

1. Update `version` in `.claude-plugin/plugin.json` and `package.json`.
2. Add a dated section to `CHANGELOG.md`.
3. Tag the release in Git.

See `CHANGELOG.md` for release history and `LICENSE` for license terms.
