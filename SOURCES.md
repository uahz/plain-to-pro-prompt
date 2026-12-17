# 来源与许可（Sources）

本文件记录仓库内容的主要参考来源、许可和使用方式。整理日期：2026-12-17。链接和许可可能随上游变化，建议使用前自行复核。

> **非官方声明**：本项目是独立整理的开源项目，与 OpenAI、Google、Anthropic、Cursor、xAI 或任何被提及的实践者不存在隶属、合作或代言关系。提到 Tibo、Philipp Schmid、Simon Willison 等名字，仅用于说明公开方法来源；相关提示词为原创整理/改写，不代表本人原文或官方立场。

## 开放许可项目

| 来源 | 链接 | 许可 | 本仓库使用方式 |
| --- | --- | --- | --- |
| Awesome ChatGPT Prompts | <https://github.com/f/awesome-chatgpt-prompts> | CC0-1.0 | 角色提示词结构参考、少量意译与改写 |
| Fabric | <https://github.com/danielmiessler/Fabric> | MIT | 工程、分析、写作模式参考与改写 |
| wshobson/agents | <https://github.com/wshobson/agents> | MIT | 子代理与工程角色结构参考 |
| VoltAgent Awesome Claude Code Subagents | <https://github.com/VoltAgent/awesome-claude-code-subagents> | MIT | 工程师角色清单与工作流参考 |
| GitHub Awesome Copilot | <https://github.com/github/awesome-copilot> | MIT | 工程 instructions / agents 结构参考 |
| ChatGPT-Shortcut | <https://github.com/rockbenben/ChatGPT-Shortcut> | MIT | 中文场景提示词参考 |
| ai-boost/awesome-prompts | <https://github.com/ai-boost/awesome-prompts> | GPL-3.0 | **仅索引与方法论参考，未复制正文** |
| xai-org/grok-prompts | <https://github.com/xai-org/grok-prompts> | AGPL-3.0 | **仅转述公开系统提示的结构性思路，未复制正文** |

## 官方文档与公开仓库

| 来源 | 链接 | 本仓库使用方式 |
| --- | --- | --- |
| Cursor Rules 文档 | <https://cursor.com/docs/rules> · <https://cursor.com/help/customization/rules> | 规则格式与最佳实践转述 + 原创模板 |
| Anthropic Claude 提示词文档 | <https://docs.anthropic.com/zh-CN/docs/build-with-claude/prompt-engineering/be-clear-and-direct> · <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices> | 方法转述 + 原创模板 |
| OpenAI Codex 文档 | <https://developers.openai.com/codex/> | 目标、上下文、约束、完成标准等实践参考 + 原创模板 |
| xAI Grok 文档 / 公开提示仓库 | <https://docs.x.ai/> · <https://github.com/xai-org/grok-prompts> | 结构参考、方法转述 + 原创模板；未复制仓库正文 |

## 实践者与公开分享

| 来源 | 链接 | 说明 |
| --- | --- | --- |
| Tibo（Thibault Sottiaux，OpenAI Codex） | <https://36kr.com/p/3855172548138249> · <https://www.neoteo.com/en/xqcs-codex-game-project-what-the-128-agent-setting-means> | 公开帖文与媒体报道中的观点转述；128 子代理设置伴随显著额度消耗，非本人原文 |
| Philipp Schmid（Google DeepMind） | <https://www.woshipm.com/ai/6502232.html> · <https://x.com/_philschmid/status/2125579472594223340> | 公开分享“5 Habits I changed”等观点转述 + 原创提示词 |
| Simon Willison | <https://simonwillison.net/tags/pelican-riding-a-bicycle/> | 短引用公开基准短句 `Generate an SVG of a pelican riding a bicycle` + 原创变体 |
| OpenAI Codex 四要素实践 | <https://developers.openai.com/codex/> · <https://www.ifanr.com/1671899> | Goal / Context / Constraints / Done when 的公开摘要转述 + 原创模板 |
| Grok Build 动作安全原则 | <https://blog.visionik.com/how-grok-build-the-harness-works/> · <https://xiaohu.ai/en/article/grok-build-open-source/> | 公开报道中的风险控制原则转述，未复制系统提示正文 |

## 二手报道与说明

部分实践者观点的日期、背景来自中文媒体或科技媒体报道。仓库在 `library/practitioners.md` 和 `library/products.md` 中逐条标注了具体链接与报道日期；这些内容属于**线索与观点转述**，不替代一手原文。若引用到正式文章、研究或商业材料，请回到原始来源核对。

## 许可说明

- 本仓库的原创内容（包括原创提示词、模板、文档和脚本）采用 [MIT License](LICENSE)。
- 第三方内容不因收录到本仓库而改变其原有许可；`library/` 中的提示词以原创改写为主，引用原文时保留署名与许可说明。
- 对 GPL / AGPL 来源仅作索引、结构或观点参考，未复制正文；如果你认为某处归属或引用不当，请提出 Issue，我们会核实并修正。