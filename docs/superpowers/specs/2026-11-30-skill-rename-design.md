# Skill 重命名设计

## 意图

插件与市场名 `vincentory` 保持不变，只重命名两个已发布 Skill，使名称反映真实的职责分工：内容设计与 HTML 渲染。原名称 `presentation-content-architect` 和 `h5-report-generator` 分别偏向角色和实现格式，不能清楚表达同一个演示工作流中的上下游关系。

## 目标

- 内容侧新名：`presentation-content-designer`。
- 渲染侧新名：`presentation-html-renderer`。
- 两个 Skill 目录、frontmatter `name`、标题、文档和所有内部引用同步。
- 版本升级到 `0.7.0`，在 CHANGELOG 中提供旧命令到新命令的迁移说明。
- 已安装用户通过插件更新获得新版本；更新后使用新命令调用。

## 非目标

- 不修改插件或市场名 `vincentory`。
- 不修改 Skill 的工作流、内容协议、脚本行为或产物格式。
- 不保留旧名兼容入口。旧命令在新版本发布后失效。
- 不重写历史 CHANGELOG。

## 约束

- 仓库规则要求 Skill 目录名与 frontmatter `name` 一致。
- 仓库规则要求每个已发布 Skill 同时出现在根 `README.md` 和 `.claude-plugin/plugin.json` 的 `skills` 数组中。
- 所有 `skills/` 下的内容都会随插件发布，不做嵌套或未发布目录。
- 插件版本必须真正改变；`claude plugin update` 对相同版本不会更新缓存。
- Claude Code 的 Skill 命令来自插件名与 Skill 名，没有官方 Skill 别名字段。

## 方案

采用干净切换，在 `0.7.0` 一次完成重命名：

1. 用 `git mv` 保留历史地重命名两个 Skill 目录。
2. 更新两个 `SKILL.md` 的 frontmatter `name` 和一级标题。
3. 更新仓库内全部旧名引用，包括 README、manifest、npm scripts、示例 handoff 和测试中的 sibling 路径。
4. 更新 `plugin.json`、`package.json` 到 `0.7.0`，新增 CHANGELOG 章节，列明 Breaking Changes、Migration 和 Validation。
5. 运行内容侧与 H5 侧测试、`npm run validate:skill`，并执行 `claude plugin validate . --strict`；若 CLI 不可用则记录原始错误。

## 迁移说明

已安装用户需要：

```bash
claude plugin update vincentory@vincentory
claude plugin marketplace update vincentory
/reload-plugins
```

随后将调用改为：

```text
/vincentory:presentation-content-designer
/vincentory:presentation-html-renderer
```

旧命令 `/vincentory:presentation-content-architect` 和 `/vincentory:h5-report-generator` 不再存在。如果本机使用本地市场安装，应先在 Claude Code 中更新本地市场目录。

## 未决事项

无。已确认新名称、迁移方式和版本号。
