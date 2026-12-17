# 提示词库（Prompt Library）

本目录收录 75 条可直接复制使用的中文提示词，覆盖工程师角色、Agent 工作流、一线实践者方法、主流 AI 产品风格、内容创作与图像/视频生成。每条都标明适用场景、变量占位符和来源/许可。

## 使用方式

1. 先按任务查 [ROUTING.md](ROUTING.md)，或浏览自动生成的 [INDEX.md](INDEX.md)；只加载最接近的 1–2 个文件，不要一次加载整库。
2. 复制提示词后，替换所有 `{{变量}}`，删除不适用的段落。
3. 若需要把一句大白话改成定制提示词，回到 [SKILL.md](../SKILL.md) 的工作流，用本库作为参考而不是硬套。
4. 引用或再分发第三方改写内容时，保留来源与许可说明；完整来源见 [SOURCES.md](../SOURCES.md)。

## 分类索引

| 文件 | 内容 | 条目数 |
| --- | --- | --- |
| [engineering.md](engineering.md) | 软件、架构、调试、测试、安全、数据、AI/ML、DevOps 等工程师角色 | 18 |
| [agents.md](agents.md) | 目标契约、仓库探索、规划、实现、审查、验收、交接、编排等 Agent 工作流 | 12 |
| [practitioners.md](practitioners.md) | Tibo、Philipp Schmid、Simon Willison 等公开方法与实践者风格 | 10 |
| [products.md](products.md) | Cursor、ChatGPT、Claude、Grok 等产品风格与官方最佳实践 | 9 |
| [creators.md](creators.md) | 小红书、公众号、短视频、产品、学术、学习、办公场景 | 15 |
| [image-video.md](image-video.md) | 人像、产品图、海报、插画、3D、视频广告与分镜 | 11 |

合计 75 条。完整清单见 [INDEX.md](INDEX.md)，按任务快速定位见 [ROUTING.md](ROUTING.md)。

## 来源与许可

本库以**原创整理与改写**为主。对开放许可来源，保留出处；对 GPL/AGPL 或未明确开放许可的来源，仅作索引、观点转述或方法参考，不复制正文。

| 来源 | 链接 | 许可 | 本库使用方式 |
| --- | --- | --- | --- |
| Awesome ChatGPT Prompts | https://github.com/f/awesome-chatgpt-prompts | CC0-1.0 | 角色提示词结构参考、少量意译与改写 |
| Fabric | https://github.com/danielmiessler/Fabric | MIT | 工程、分析、写作模式参考与改写 |
| wshobson/agents | https://github.com/wshobson/agents | MIT | 子代理与工程角色结构参考 |
| VoltAgent Awesome Claude Code Subagents | https://github.com/VoltAgent/awesome-claude-code-subagents | MIT | 工程师角色清单与工作流参考 |
| GitHub Awesome Copilot | https://github.com/github/awesome-copilot | MIT | 工程 instructions / agents 结构参考 |
| ChatGPT-Shortcut | https://github.com/rockbenben/ChatGPT-Shortcut | MIT | 中文场景提示词参考 |
| ai-boost/awesome-prompts | https://github.com/ai-boost/awesome-prompts | GPL-3.0 | 仅索引与方法论参考，未复制正文 |
| xai-org/grok-prompts | https://github.com/xai-org/grok-prompts | AGPL-3.0 | 仅转述公开系统提示的结构性思路，未复制正文 |
| Tibo（Thibault Sottiaux，OpenAI Codex） | https://36kr.com/p/3855172548138249 · https://www.neoteo.com/en/xqcs-codex-game-project-what-the-128-agent-setting-means | 公开帖文与报道 | 观点转述 + 原创提示词 |
| Philipp Schmid（Google DeepMind） | https://www.woshipm.com/ai/6502232.html · https://x.com/_philschmid/status/2125579472594223340 | 公开帖文与报道 | 观点转述 + 原创提示词 |
| Simon Willison | https://simonwillison.net/tags/pelican-riding-a-bicycle/ | 公开博客 | 短引用基准提示词 + 原创变体 |
| Cursor Docs | https://cursor.com/docs/rules · https://cursor.com/help/customization/rules | 官方文档 | 规则格式与最佳实践转述 + 原创模板 |
| Anthropic Claude Docs | https://docs.anthropic.com/zh-CN/docs/build-with-claude/prompt-engineering/be-clear-and-direct · https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | 官方文档 | 方法转述 + 原创模板 |
| OpenAI Codex / GPT-5 Prompting Guide | https://developers.openai.com/codex/ | 官方文档 | 方法转述 + 原创模板 |
| 量子位 / 人人都是产品经理、36氪、爱范儿等公开报道 | 见各文件来源标注 | 公开报道 | 事实线索与观点转述，不复制长段原文 |

## 收录标准

- **可执行**：有清楚的任务、约束和输出格式，不只是角色口号。
- **可验证**：尽量包含完成标准、检查方式或失败边界。
- **可归因**：记录来源与许可；无法确认许可的内容不直接复制。
- **不泄露**：不收录私人对话、未公开内部提示词、密钥、个人信息或绕过安全限制的内容。
- **可维护**：一条提示词只解决一类任务，变量用 `{{双花括号}}` 标注。

## 贡献新提示词

请使用以下结构追加到对应文件，并在文件末尾或条目中注明来源：

```markdown
## NN. 标题

**适用**：一句话说明任务与场景。
**来源**：原创 / 整理改写自《来源》（许可）。

```text
提示词正文，变量写成 {{变量}}。
```
```

提交前请确认：不包含密钥或隐私信息；引用第三方原文时许可允许；提示词单独复制后可以执行。