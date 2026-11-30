# Skill Renaming Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rename the two published presentation skills to `presentation-content-designer` and `presentation-html-renderer`, bump the plugin to `0.7.0`, and give installed users an explicit migration path.

**Architecture:** Keep the plugin and marketplace name `vincentory`. Use `git mv` for both skill directories, then synchronize every machine-readable and human-facing reference to the new names. Treat `0.7.0` as a clean breaking rename with no compatibility shim.

**Tech Stack:** Claude Code plugin manifests, Markdown skill files, JSON manifests/examples, Python test suites, npm scripts.

**Spec:** `docs/superpowers/specs/2026-11-30-skill-rename-design.md`

## Global Constraints

- Plugin and marketplace name stay `vincentory`.
- Content skill new name: `presentation-content-designer`.
- Renderer skill new name: `presentation-html-renderer`.
- Version must be `0.7.0` in both `.claude-plugin/plugin.json` and `package.json`.
- Directory name must equal frontmatter `name` for every skill.
- Every published skill must be listed in `.claude-plugin/plugin.json` and root `README.md`.
- No old-name compatibility skills or duplicated implementations.
- Historical CHANGELOG entries stay untouched; add a new dated section only.
- If `claude plugin validate . --strict` is unavailable or unsupported, record the raw error rather than fabricating success.

## Review Focus

- Installed user upgrades: plugin version must change so `claude plugin update vincentory@vincentory` replaces the cached copy; pinned by version assertions in Task 3 and plugin validation in Task 4.
- Skill invocation: frontmatter names and directory names must both be new names; pinned by manifest/frontmatter assertions in Task 2.
- Publishing invariants: both new skills must appear in `plugin.json` and root README; pinned by assertions in Task 2 and validation in Task 4.
- Internal coupling: handoff adapter name, sibling test path, and cross-skill instructions must use new names; pinned by stale-name scan and test runs in Tasks 2 and 4.
- Scripts and docs: npm script paths and all documentation examples must not point to deleted directories; pinned by stale-path scan and validation in Tasks 2 and 4.

---

### Task 1: Rename directories while preserving history

**Files:**
- Move: `skills/presentation-content-architect/` → `skills/presentation-content-designer/`
- Move: `skills/h5-report-generator/` → `skills/presentation-html-renderer/`

**Interfaces:**
- Consumes: clean `main` working tree.
- Produces: the same 105 files under the two new directory paths, with Git rename history preserved.

- [ ] **Step 1: Move both skill directories**

```bash
git mv skills/presentation-content-architect skills/presentation-content-designer
git mv skills/h5-report-generator skills/presentation-html-renderer
```

- [ ] **Step 2: Verify the moves**

Run:

```bash
find skills/presentation-content-designer skills/presentation-html-renderer -type f | wc -l
ls skills
```

Expected: `105` files; `skills/` contains exactly the two new skill directories plus `README.md`.

- [ ] **Step 3: Commit**

```bash
git add -A skills
git commit -m "refactor: rename presentation skills"
```

### Task 2: Synchronize names and references

**Files:**
- Modify: `skills/presentation-content-designer/SKILL.md`
- Modify: `skills/presentation-content-designer/README.md`
- Modify: `skills/presentation-content-designer/examples/handoff.json`
- Modify: `skills/presentation-content-designer/tests/test_contract_parity.py`
- Modify: `skills/presentation-html-renderer/SKILL.md`
- Modify: `skills/presentation-html-renderer/README.md`
- Modify: `skills/presentation-html-renderer/examples/handoff.json`
- Modify: `README.md`
- Modify: `skills/README.md`
- Modify: `.claude-plugin/plugin.json`
- Modify: `package.json`

**Interfaces:**
- Consumes: new directory paths from Task 1.
- Produces: all old skill-name references removed except historical CHANGELOG text; frontmatter names and manifest paths point to new directories.

- [ ] **Step 1: Replace names and paths inside active files**

Apply these exact replacements only in the files listed above:

```text
presentation-content-architect → presentation-content-designer
h5-report-generator → presentation-html-renderer
H5 Report Generator → Presentation HTML Renderer
Presentation Content Architect → Presentation Content Designer
```

Do not modify `CHANGELOG.md` in this step.

- [ ] **Step 2: Assert no stale names remain outside historical changelog**

Run:

```bash
grep -RIn --exclude-dir=.git --exclude-dir=.omc --exclude=CHANGELOG.md \
  -E 'presentation-content-architect|h5-report-generator|H5 Report Generator|Presentation Content Architect' \
  . || true
```

Expected: no output.

- [ ] **Step 3: Assert frontmatter, manifest, and README publishing invariants**

Run:

```bash
python3 - <<'PY'
import json
from pathlib import Path
root = Path('.')
manifest = json.loads((root / '.claude-plugin/plugin.json').read_text())
expected = [
    './skills/presentation-content-designer',
    './skills/presentation-html-renderer',
]
assert manifest['skills'] == expected, manifest['skills']
for path, name in [
    (root / 'skills/presentation-content-designer/SKILL.md', 'presentation-content-designer'),
    (root / 'skills/presentation-html-renderer/SKILL.md', 'presentation-html-renderer'),
]:
    head = path.read_text().split('---', 2)[1]
    assert f'name: {name}' in head, (path, head)
readme = (root / 'README.md').read_text()
assert 'skills/presentation-content-designer/SKILL.md' in readme
assert 'skills/presentation-html-renderer/SKILL.md' in readme
print('name invariants OK')
PY
```

Expected: `name invariants OK`.

- [ ] **Step 4: Commit**

```bash
git add -A
git commit -m "docs: align renamed skill references"
```

### Task 3: Release version and migration notes

**Files:**
- Modify: `.claude-plugin/plugin.json`
- Modify: `package.json`
- Modify: `CHANGELOG.md`

**Interfaces:**
- Consumes: renamed paths and names from Tasks 1–2.
- Produces: version `0.7.0` in both manifests and a dated changelog section with old→new command migration.

- [ ] **Step 1: Verify both manifests currently contain `0.6.0`**

```bash
grep -n '"version"' .claude-plugin/plugin.json package.json
```

Expected: both lines show `0.6.0`.

- [ ] **Step 2: Change both manifest versions to `0.7.0`**

Use exact string replacement for `"version": "0.6.0"` → `"version": "0.7.0"` in only those two files.

- [ ] **Step 3: Add a CHANGELOG section above `[0.6.0]`**

Insert:

```markdown
## [0.7.0] - 2026-11-30

本次发布仅重命名两个 Skill，插件/市场名 `vincentory` 不变。Skill 行为、内容契约、脚本与产物格式不变。

### Changed

- `presentation-content-architect` 重命名为 `presentation-content-designer`。
- `h5-report-generator` 重命名为 `presentation-html-renderer`。
- 目录、frontmatter `name`、README、manifest、示例 handoff、测试路径及 npm 脚本路径已同步。

### Breaking Changes

- 旧命令 `/vincentory:presentation-content-architect` 与 `/vincentory:h5-report-generator` 不再存在；不提供旧名兼容入口。

### Migration

- 更新插件：`claude plugin update vincentory@vincentory`，然后执行 `/reload-plugins`。
- 更新本地市场目录：`claude plugin marketplace update vincentory`。
- 将调用改为 `/vincentory:presentation-content-designer` 与 `/vincentory:presentation-html-renderer`。

### Validation

- 内容侧与 H5 侧测试、npm skill 校验和 `claude plugin validate . --strict` 的结果记录在本节（执行 Task 4 后补齐真实结果）。
```

- [ ] **Step 4: Assert both versions and the changelog section**

Run:

```bash
python3 - <<'PY'
import json
from pathlib import Path
for path in [Path('.claude-plugin/plugin.json'), Path('package.json')]:
    assert json.loads(path.read_text())['version'] == '0.7.0', path
log = Path('CHANGELOG.md').read_text()
assert '## [0.7.0] - 2026-11-30' in log
assert '/vincentory:presentation-content-designer' in log
assert '/vincentory:presentation-html-renderer' in log
print('release metadata OK')
PY
```

Expected: `release metadata OK`.

- [ ] **Step 5: Commit**

```bash
git add .claude-plugin/plugin.json package.json CHANGELOG.md
git commit -m "chore: release 0.7.0"
```

### Task 4: Verify tests and plugin publishing

**Files:**
- Modify: `CHANGELOG.md` (replace the Validation placeholder with real command results)

**Interfaces:**
- Consumes: complete rename and `0.7.0` manifests from Tasks 1–3.
- Produces: passing local verification and an accurate validation record.

- [ ] **Step 1: Run both skill test suites**

Run:

```bash
(cd skills/presentation-content-designer && python3 tests/run.py)
(cd skills/presentation-html-renderer && python3 tests/run.py)
```

Expected: both commands exit 0 and report all tests passing.

- [ ] **Step 2: Run npm skill validation**

Run:

```bash
npm run validate:skill
```

Expected: exits 0; template structure and theme contrast checks pass.

- [ ] **Step 3: Run strict plugin validation**

Run:

```bash
claude plugin validate . --strict
```

Expected: exits 0. If the CLI is unavailable or this subcommand is unsupported, capture the exact raw error verbatim; do not claim success.

- [ ] **Step 4: Update CHANGELOG validation record**

Replace the placeholder line in `0.7.0` Validation with the actual commands and results from Steps 1–3. Include exact failure text if validation could not run.

- [ ] **Step 5: Verify final working tree and stale references**

Run:

```bash
git status --short
grep -RIn --exclude-dir=.git --exclude-dir=.omc --exclude=CHANGELOG.md \
  -E 'presentation-content-architect|h5-report-generator|H5 Report Generator|Presentation Content Architect' \
  . || true
```

Expected: no stale references; only the intended `CHANGELOG.md` modification remains uncommitted before Step 6.

- [ ] **Step 6: Commit validation record**

```bash
git add CHANGELOG.md
git commit -m "docs: record 0.7.0 validation results"
```

## Self-Review

- Spec coverage: both names, no plugin rename, manifest/README synchronization, `0.7.0`, migration text, no shims, and no historical rewrite all have owning tasks.
- Step scan: each step names one operation, exact file set, exact replacement, command, or expected result.
- Type consistency: no code interfaces changed; only exact path/name strings shared across tasks.
- Review Focus: each plausible failure mode has a command-backed check in Task 2, 3, or 4.
- Proportion: the plan is longer than the mechanical change because exact commands and verification outputs are the decisions an executor cannot infer.
