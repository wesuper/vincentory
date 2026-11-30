# vincentory

A curated collection of reusable agent skills for engineering and productivity workflows.

`vincentory` is both a **Claude Code Plugin** and a **single-plugin Marketplace**. Install it to get disciplined, composable skills that help with day-to-day development work.

## Design principles

- **Small and focused**: each skill does one thing well.
- **Composable**: skills can be combined without hidden dependencies.
- **Maintainable**: one flat directory per skill, synchronized manifests, and explicit publishing rules.
- **Safe by default**: no destructive operations, no secret leakage, no guessing user intent.

## Installation

### From GitHub Marketplace

```text
/plugin marketplace add wesuper/vincentory
/plugin install vincentory@vincentory
```

> CLI equivalents (verify against your installed Claude Code version — command support may vary):
>
> ```bash
> claude plugin marketplace add wesuper/vincentory
> claude plugin install vincentory@vincentory
> ```

### Local installation for testing

```text
/plugin marketplace add .
/plugin install vincentory@vincentory
```

## Usage

Invoke a skill via the `/vincentory:` prefix:

```text
/vincentory:presentation-html-renderer
```

## Structure

Every skill lives directly under `skills/` as `skills/<skill-name>/SKILL.md` — the layout Claude Code auto-discovers, with no intermediate category level. Anything under `skills/` ships with the plugin, so work-in-progress skills belong outside this repository (or in a branch), not in an unpublished subdirectory.

## Published skills

- [presentation-content-designer](skills/presentation-content-designer/SKILL.md) — 当用户带着一句话、提纲、对话或材料需要做汇报、论证或逐页写稿时使用。通过渐进式提问、论点/证据台账和状态机，产出渲染器中立的 presentation.md、讲者备注、sources.md 与 handoff.json；不负责 HTML/CSS 排版。
- [presentation-html-renderer](skills/presentation-html-renderer/SKILL.md) — 企业级 HTML5 幻灯片演示系统生成器。当用户需要生成汇报材料、H5 演示文稿、网页版幻灯片，或明确要求"H5 格式"、"网页版 PPT"、"演讲者视图/备注"、"投屏演示"、"排练计时"时使用。结论先行信息架构（封面结论胶囊、目录每章结论+要点、页面结论条）、顶部进度条、ECharts/Mermaid 图表、PC 端投屏优化。演讲者视图含宫格选页、排练计时、演前检查、现场草稿、激光与圈选、双屏同步。内置四种主题：默认浅蓝 `light-gradient`，可选牛皮纸 `kraft-paper`、沙丘 `dune`、墨水经典 `ink-classic`；每个主题是独立皮肤文件，结构与皮肤分层。附结构校验器与主题对比度校验器。5-30 页幻灯片。

## Local development

### Link skills for global use

Symlink published skills into `~/.claude/skills/` so they are available outside this repository:

```bash
./scripts/link-skills.sh
```

### Edit skills directly

Skills live at `skills/<skill-name>/SKILL.md`. Edit the file, then re-run validation.

## Creating a new skill

Use the built-in `skill-creator` skill to scaffold and iterate on a new skill, then wire it into this repository:

1. Create `skills/<skill-name>/SKILL.md` with valid frontmatter (directory name must equal `name`).
2. Add the path to `.claude-plugin/plugin.json`'s `skills` array.
3. Add the skill to the published skills list above.
4. Run validation (see below).

## Plugin validation

```bash
claude plugin validate . --strict
# or
npm run validate

# 校验 skill 自身的模板与主题（不必生成一份 deck）
npm run validate:skill   # 结构契约 + 备注契约 + 四主题对比度
npm run test:skill       # 先按 assets/deck/ 重新生成单文件示例，再校验
```

If the `claude` command is unavailable or the subcommand is unsupported, record the error. Do not skip publishing invariants checks manually.

## Release and version updates

1. Update `version` in both `.claude-plugin/plugin.json` and `package.json`.
2. Add a dated section in `CHANGELOG.md`.
3. Tag the release in Git.

## Contributing

This is a personal repository. If you are reading this and want to contribute, open an issue to discuss before sending a PR.

All changes to published skills must preserve the [publishing invariants](CLAUDE.md#publishing-invariants) documented in `CLAUDE.md`.

## License

MIT — see [LICENSE](LICENSE).
