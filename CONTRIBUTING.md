# Contributing

感谢愿意改进 `plain-to-pro-prompt`。欢迎提交新的提示词、模板、来源、评测用例和文档修订。

## 贡献前请确认

- 一条提示词只解决一类任务，有明确目标、约束、输出格式，最好有完成标准。
- 不提交密钥、访问令牌、个人隐私、未公开内部提示词，也不提交绕过安全限制或协助未授权访问的内容。
- 引用第三方原文前确认许可；无法确认许可时只转述观点并附来源链接，不复制正文。
- 引用 GPL / AGPL 项目的正文会造成许可兼容问题。请只做结构或方法论参考，不复制文本。
- 你提交的内容默认按本仓库的 MIT License 发布；第三方来源仍归原作者，并需保留署名。

## 新增一条提示词

1. 在 `library/` 下选择对应分类文件；没有合适的分类时先在 Issue 中讨论。
2. 按以下结构追加，序号顺延：

```markdown
## NN. 标题

**适用**：一句话说明任务与场景。
**来源**：原创 / 整理改写自《来源》（许可）。

```text
提示词正文，变量写成 {{变量}}。
```
```

3. 如果新增或删除了条目，请更新：
   - 对应库文件中的标题数量 `（N）`；
   - `library/INDEX.md`：运行 `python3 scripts/build_index.py`；
   - `library/ROUTING.md`：如果适合快速定位表；
   - `SKILL.md` 与 `library/README.md` 中的总数与分项数（如发生变化）。
4. 确保每条都有 `**适用**` 和 `**来源**`，且所有 `{{占位符}}` 成对出现。

## 新增来源

在 [SOURCES.md](SOURCES.md) 和 `library/README.md` 中补充：来源名称、原文链接、发布日期（如适用）、许可、本仓库如何使用（转述/改写/仅结构参考）。优先一手来源；引用二手报道时注明。

## 本地校验

在仓库根目录运行：

```bash
python3 scripts/build_index.py
python3 scripts/build_index.py --check
python3 scripts/validate.py
```

如果修改了 `SKILL.md`，并需验证 Agent Skill 规范，可另运行你的 Skill 校验器；本仓库不依赖第三方 Python 包。

## Pull Request 检查清单

- [ ] 已运行 `python3 scripts/build_index.py --check` 和 `python3 scripts/validate.py`
- [ ] 新提示词有适用场景、变量和来源/许可
- [ ] 没有复制 GPL / AGPL 正文
- [ ] 没有包含密钥、隐私或未公开系统提示词
- [ ] 已更新相关计数和索引
- [ ] 如改动行为或校验方式，已更新 `CHANGELOG.md`

## 提交信息

建议使用简短、明确的提交信息，例如：

- `Add prompt: 发票信息提取`
- `Fix broken link in library/README.md`
- `Update sources and access dates`

## 评审方式

维护者会优先检查：原意是否清楚、提示词是否可直接执行、来源与许可是否明确、是否引入安全或许可风险。内容可以简洁，不必追求篇幅。