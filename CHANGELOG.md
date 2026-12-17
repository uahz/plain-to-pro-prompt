# Changelog

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 的结构，版本号使用语义化版本。

## [Unreleased]

### Added

- `scripts/validate.py`：校验 SKILL.md frontmatter、75 条提示词计数、条目结构、Markdown 本地链接和常见密钥模式。
- `scripts/build_index.py` 与 `library/INDEX.md`：自动生成 75 条提示词索引，并支持 `--check` 检查索引是否过期。
- GitHub Actions 工作流 `.github/workflows/validate.yml`，在 push / PR 时运行索引检查与仓库校验。
- `evals/README.md` 与 `evals/cases.md`：15 条评测用例与 5 维评分标准。
- `library/ROUTING.md`：按任务快速定位推荐提示词。
- `README.en.md`：英文项目说明。
- `SOURCES.md`：来源、许可、访问日期与非官方声明。
- `CONTRIBUTING.md`、`CODE_OF_CONDUCT.md`、`SECURITY.md`、Issue 模板与 PR 模板。
- `.gitignore`。

### Changed

- `README.md`、`library/README.md`、`SKILL.md` 补充索引、快速定位与校验说明。
- 统一 `library/README.md` 的总数为 75 条。

## [1.0.0] - 2026-12-16

### Added

- 初始开源版本：`plain-to-pro-prompt` Skill 与 75 条提示词库。
- 6 个分类文件：18 条工程师角色、12 条 Agent 工作流、10 条实践者方法、9 条产品风格、15 条内容创作与办公、11 条图像与视频。
- MIT License、来源与许可索引。