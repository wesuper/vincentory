# Bilingual README Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publish a clear English root README and a matching Simplified Chinese README for the vincentory plugin.

**Architecture:** Rewrite `README.md` around the current plugin structure and commands, then add `README.zh-CN.md` with the same sections and reciprocal language links. Keep both files aligned with the existing manifests and publishing invariants.

**Tech Stack:** GitHub Flavored Markdown, Claude Code plugin/marketplace commands, npm scripts.

**Spec:** `docs/superpowers/specs/2026-11-30-bilingual-readme-design.md`

## Global Constraints

- Every skill under `skills/` must appear in the root README published-skills section and in `.claude-plugin/plugin.json`.
- The two published skills are `presentation-content-designer` and `presentation-html-renderer`.
- Use the existing `.claude-plugin/icon.png` in both README headers.
- Do not add standalone license, contributing, or changelog sections.
- Preserve commands for the single-plugin marketplace layout.

## Review Focus

- A skill listed in one README but omitted from the other: verify both files contain exactly the two published skill names.
- Stale renamed commands: verify both files use only `/vincentory:presentation-content-designer` and `/vincentory:presentation-html-renderer`.
- Broken relative links: verify all local links resolve to existing files.
- Publishing invariant drift: verify the root README lists both skills and both manifest paths exist.
- Unverified validation claims: run the repository validation command and report the actual output.

---

### Task 1: Rewrite the English README

**Files:**
- Modify: `README.md`

**Interfaces:**
- Consumes: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `package.json`, `skills/*/SKILL.md`, `scripts/*.sh`.
- Produces: English root README with a link to `README.zh-CN.md`.

- [ ] **Step 1: Replace the README with a concise English structure**

Include: icon header with Chinese language link, overview, design principles, published skills table, marketplace and local installation, usage examples, repository layout, local development, new-skill checklist, validation, and release checklist. Describe both skills in English without changing their behavior or names.

- [ ] **Step 2: Check content contracts**

Assert that both published skill names appear, no renamed skill names appear, and no standalone license/contributing/changelog sections exist:

```bash
grep -q 'presentation-content-designer' README.md
grep -q 'presentation-html-renderer' README.md
! grep -Eq 'presentation-content-architect|h5-report-generator' README.md
! grep -Eq '^## (License|Contributing|Changelog)' README.md
```

### Task 2: Add the Chinese README

**Files:**
- Create: `README.zh-CN.md`

**Interfaces:**
- Consumes: the structure and commands from `README.md`.
- Produces: Chinese README with a reciprocal English language link.

- [ ] **Step 1: Write the Chinese edition**

Mirror the English README structure in Simplified Chinese. Keep commands, paths, skill names, and manifest names unchanged. Link back to `README.md`.

- [ ] **Step 2: Check parity and links**

Assert both skills appear and reciprocal links exist:

```bash
grep -q 'presentation-content-designer' README.zh-CN.md
grep -q 'presentation-html-renderer' README.zh-CN.md
grep -q '(README.md)' README.zh-CN.md
grep -q '(README.zh-CN.md)' README.md
```

Resolve every relative Markdown link in both files with a small Python script and fail on missing targets.

### Task 3: Validate and review the final diff

**Files:**
- Modify: `README.md`, `README.zh-CN.md`

**Interfaces:**
- Consumes: the completed README files.
- Produces: verified documentation changes.

- [ ] **Step 1: Run repository validation**

```bash
npm run validate
```

Record the actual output. If the `claude` CLI is unavailable or unsupported, do not claim success.

- [ ] **Step 2: Inspect the final diff**

```bash
git diff --check
git diff -- README.md README.zh-CN.md
```

Confirm there are no whitespace errors, accidental manifest changes, or stale commands.
