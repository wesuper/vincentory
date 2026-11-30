<div align="center">

<img src=".claude-plugin/icon.png" alt="vincentory 插件图标" width="96">

# vincentory

面向工程与生产力工作流的可复用 Agent Skill，强调清晰、可核查的工作方式。

[English](README.md) · [简体中文](README.zh-CN.md)

</div>

`vincentory` 同时是一个 **Claude Code 插件**和一个**单插件 Marketplace**。它提供一组小而专注的技能，可以把原始材料整理成可评审的工程文档，或直接生成适合投屏的 HTML 演示。

## 为什么选择 vincentory

- **技能聚焦**：每个技能负责工作流中一个明确的阶段。
- **可组合**：技能之间无需隐藏依赖即可协同使用。
- **证据优先**：事实、推断、假设和来源保持可区分。
- **易于维护**：扁平的技能目录、同步的清单文件和明确的发布检查。
- **默认安全**：不执行破坏性操作，不泄漏密钥，不猜测用户意图。

## 已发布技能

| 技能 | 能力 | 适用场景 |
| --- | --- | --- |
| [`presentation-content-designer`](skills/presentation-content-designer/SKILL.md) | 把想法、提纲、访谈纪要和参考材料转化为可论证的演示内容、逐页讲稿、证据台账，以及渲染器中立的交接文件。 | 需要澄清、研究、组织论证或撰写汇报、技术评审、变更方案、晋升答辩时。它不负责生成 HTML 或 CSS。 |
| [`presentation-html-renderer`](skills/presentation-html-renderer/SKILL.md) | 把现成内容转换为 16:9 单文件 HTML 演示，支持四套主题、图表、演讲者视图、备注、排练计时、宫格导航和双屏演示。 | 需要 H5 演示、网页版幻灯片、投屏材料、更换主题，或对现有内容进行视觉呈现时。 |

两个技能可以独立使用，也可以组成完整的内容到屏幕工作流：

```text
原始材料 → presentation-content-designer → presentation.md + handoff.json
         → presentation-html-renderer   → 单文件 HTML 演示
```

> [!NOTE]
> `skills/` 目录下的所有内容都会随插件一起发布。未完成开发的技能请放在本仓库之外，或使用独立分支。

## 安装

### 从 GitHub Marketplace 安装

在 Claude Code 中执行：

```text
/plugin marketplace add wesuper/vincentory
/plugin install vincentory@vincentory
```

如果你的 Claude Code 版本支持 CLI，也可以使用：

```bash
claude plugin marketplace add wesuper/vincentory
claude plugin install vincentory@vincentory
```

### 从本地仓库安装

在仓库根目录执行：

```text
/plugin marketplace add .
/plugin install vincentory@vincentory
```

## 使用方式

使用 `/vincentory:` 前缀调用技能：

```text
/vincentory:presentation-content-designer
/vincentory:presentation-html-renderer
```

当论点、证据或叙事结构尚未确定时，从 `presentation-content-designer` 开始。当内容已经定稿、任务只剩视觉交付时，从 `presentation-html-renderer` 开始。完整工作流和质量门禁见 [`skills/README.md`](skills/README.md)。

## 仓库结构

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

技能直接位于 `skills/<skill-name>/SKILL.md`。这里没有分类目录层：Claude Code 会自动发现这种结构，而 `skills/` 下的任何内容都会随插件发布。

## 本地开发

把已发布技能链接到 `~/.claude/skills/`，以便在仓库之外使用：

```bash
./scripts/link-skills.sh
```

在 `skills/<skill-name>/SKILL.md` 编辑技能。新增技能时：

1. 创建 `skills/<skill-name>/SKILL.md`，填写合法的 frontmatter；目录名必须与 `name` 一致。
2. 将技能路径加入 `.claude-plugin/plugin.json` 的 `skills` 数组。
3. 同时更新本文件和 `README.md` 中的已发布技能表格。
4. 运行校验。

每个已发布技能都必须同时出现在根目录 README 和 `.claude-plugin/plugin.json` 中。发布约束见 `CLAUDE.md` 中的 [publishing invariants](CLAUDE.md#publishing-invariants)。

## 校验

```bash
claude plugin validate . --strict   # 严格校验插件清单
npm run validate                    # 严格校验器的仓库封装
npm run validate:skill              # 演示结构、备注契约、主题对比度
npm run test:skill                  # 重新生成示例演示后再校验
```

当前仓库会产生一条已知的根目录 `CLAUDE.md` 警告，因此直接运行严格校验会以非零状态退出。`npm run validate` 会执行严格校验器，但只允许这一条特定的根上下文警告；其他警告或错误仍会导致失败。如果 `claude` 命令不可用，或当前版本不支持该子命令，请记录原始错误，不要声称校验成功。技能级检查不能替代发布约束检查。

## 发布流程

1. 更新 `.claude-plugin/plugin.json` 和 `package.json` 中的 `version`。
2. 在 `CHANGELOG.md` 中添加带日期的发布说明。
3. 在 Git 中为该版本打标签。

发布历史见 `CHANGELOG.md`，许可证条款见 `LICENSE`。
