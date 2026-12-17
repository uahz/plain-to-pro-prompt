# plain-to-pro-prompt

简体中文 | [English](README.en.md)

把大白话变成专业提示词的开源 Skill。内置 **75 条精选提示词**，覆盖工程师角色、Agent 工作流、一线实践者方法（Tibo / Philipp Schmid / Simon Willison）、主流 AI 产品风格（Cursor / ChatGPT / Claude / Grok），以及内容创作与图像/视频生成。

## 它能做什么

- 输入一句口语化需求，输出可直接复制给 AI 的、目标明确且可验收的专业提示词。
- 自动判定文本 / 图像 / 视频场景，选择对应骨架。
- 把“高级感、简单点、有网感、专业”等模糊词转成具体约束。
- 不编造人名、数据、链接；未知项用 `{{占位符}}` 标出。
- 按需调用内置提示词库：工程师角色、Agent 工作流、实践者风格、产品风格、创作与视觉提示词。

## 目录结构

```text
plain-to-pro-prompt/
├── SKILL.md                    # Skill 主文件：工作流、模板、自检、输出格式
├── README.md / README.en.md    # 中文 / 英文说明
├── LICENSE
├── CONTRIBUTING.md / CODE_OF_CONDUCT.md / SECURITY.md
├── SOURCES.md                  # 来源、许可、非官方声明
├── CHANGELOG.md
├── references/
│   ├── prompt-patterns.md      # 分类型模板、字段顺序、模糊词转译表
│   └── examples.md             # 5 组大白话 → 提示词前后对照
├── library/
│   ├── README.md               # 提示词库索引、来源与许可
│   ├── ROUTING.md              # 按任务快速定位推荐提示词
│   ├── INDEX.md                # 自动生成的 75 条提示词索引
│   ├── engineering.md          # 18 类工程师角色
│   ├── agents.md               # 12 个 Agent 工作流
│   ├── practitioners.md        # Tibo、Philipp Schmid、Simon Willison 等
│   ├── products.md             # Cursor、ChatGPT、Claude、Grok
│   ├── creators.md             # 15 条内容创作与办公
│   └── image-video.md          # 11 条图像与视频
├── evals/                      # 15 条评测用例与 5 维评分标准
├── scripts/                    # 校验与索引生成脚本（仅用标准库）
└── .github/                    # CI 工作流、Issue / PR 模板
```

## 快速导航

- 不知道选哪条提示词：先看 [library/ROUTING.md](library/ROUTING.md)
- 浏览全部 75 条：看 [library/INDEX.md](library/INDEX.md)
- 质量评估：看 [evals/README.md](evals/README.md) 与 [evals/cases.md](evals/cases.md)
- 来源、许可与声明：看 [SOURCES.md](SOURCES.md)
- 参与贡献：看 [CONTRIBUTING.md](CONTRIBUTING.md)
- 变更记录：看 [CHANGELOG.md](CHANGELOG.md)

## 作为 Skill 使用

将整个目录放入支持 `SKILL.md` 的 Agent 用户技能目录，例如：

```bash
git clone https://github.com/uahz/plain-to-pro-prompt.git \
  ~/.doubao/agent_mode/workspace/.user_skills/plain-to-pro-prompt
```

（不同客户端的用户技能目录可能不同，以实际环境为准。）

然后直接说：

> 把这段话转成专业提示词：帮我写个新手露营装备推荐，发小红书，预算 1000 以内，别太像广告。

也可以指定素材：

> 用 Tibo 的 Codex 目标契约风格，把我的需求变成 `/goal`：给项目加一个导出 CSV 的功能。  
> 用 Cursor 规则格式，帮我生成一个 `.cursor/rules/api.mdc`。  
> 把“做个咖啡店开业海报，高级一点，竖版”变成图像提示词。

## 直接使用提示词库

无需安装，直接打开 [library/ROUTING.md](library/ROUTING.md) 按任务找，或打开 [library/INDEX.md](library/INDEX.md) 查看全部 75 条；替换 `{{变量}}` 后复制使用即可。分类文件：

- [工程师角色提示词](library/engineering.md)
- [Agent 工作流提示词](library/agents.md)
- [一线实践者方法](library/practitioners.md)
- [主流 AI 产品风格](library/products.md)
- [内容创作与办公](library/creators.md)
- [图像与视频](library/image-video.md)

## 提示词库从哪来

以原创整理和改写为主，参考了公开的开放许可项目与官方文档：

- [Awesome ChatGPT Prompts](https://github.com/f/awesome-chatgpt-prompts)（CC0-1.0）
- [Fabric](https://github.com/danielmiessler/Fabric)（MIT）
- [wshobson/agents](https://github.com/wshobson/agents)（MIT）
- [VoltAgent Awesome Claude Code Subagents](https://github.com/VoltAgent/awesome-claude-code-subagents)（MIT）
- [GitHub Awesome Copilot](https://github.com/github/awesome-copilot)（MIT）
- [ChatGPT-Shortcut](https://github.com/rockbenben/ChatGPT-Shortcut)（MIT）
- Tibo（OpenAI Codex）、Philipp Schmid（Google DeepMind）、Simon Willison 的公开分享
- Cursor、Anthropic Claude、OpenAI Codex、xAI Grok 的官方文档或公开提示仓库

对 GPL / AGPL 项目（如 ai-boost/awesome-prompts、xai-org/grok-prompts）仅作索引、结构或观点参考，不复制正文。完整来源、许可与使用方式见 [SOURCES.md](SOURCES.md) 和 [library/README.md](library/README.md)。

**非官方声明**：本项目为独立开源整理，与 OpenAI、Google、Anthropic、Cursor、xAI 或任何被提及的实践者无隶属、合作或代言关系；提及姓名仅用于说明公开方法来源。

## 校验与评测

在仓库根目录运行：

```bash
python3 scripts/build_index.py --check
python3 scripts/validate.py
```

- `scripts/validate.py` 检查 Skill frontmatter、75 条提示词计数与结构、Markdown 本地链接、常见密钥模式。
- `scripts/build_index.py` 根据六个分类文件生成 `library/INDEX.md`；修改提示词后运行 `python3 scripts/build_index.py` 更新。
- GitHub Actions 会在每次 push 和 PR 时运行以上检查。
- 质量评测标准与 15 条用例见 [evals/README.md](evals/README.md)。

## 参与贡献

欢迎补充新的提示词来源、评测用例或改进模板。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [SECURITY.md](SECURITY.md)，并保持：

1. 一条提示词只解决一类任务，包含适用场景、变量和来源/许可。
2. 不提交密钥、隐私信息、未公开内部提示词或绕过安全限制的内容。
3. 引用第三方原文前先确认许可；无法确认时只转述并附链接。

## License

本仓库原创内容采用 [MIT License](LICENSE)。第三方来源的归属与许可见 [SOURCES.md](SOURCES.md)。