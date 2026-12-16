# 主流 AI 产品风格提示词（9）

针对 Cursor、ChatGPT、Claude、Grok 的官方文档与公开提示结构整理。所有模板均为原创改写，不复制官方或泄露的系统提示词正文。来源与许可见 [README.md](README.md)。

## 01. Cursor · 项目规则 `.mdc` 生成器

**适用**：为项目生成 `.cursor/rules/*.mdc`，让 Cursor Agent 持久遵守项目约定。
**来源**：Cursor Docs — Rules（https://cursor.com/docs/rules 、https://cursor.com/help/customization/rules ）。要点：`.mdc` 必须有 frontmatter（`description`、`globs`、`alwaysApply`）；规则应短、可拆分，写代码库无法自行推断的内容。

```text
请为以下项目生成一份 Cursor 项目规则文件：`.cursor/rules/{{rule-name}}.mdc`。

【项目/技术栈】{{...}}
【要约束的行为】{{...}}
【必须参考的示例文件】{{如 @service-template.ts}}
【适用范围】{{全局 / 特定目录或文件类型 / 手动 @ 引用}}

输出必须包含 YAML frontmatter 与正文：
---
description: {{一句话说明这条规则管什么，供 Agent 判断是否加载}}
globs: {{如 src/components/**/*.tsx；不适用则省略}}
alwaysApply: false
---

正文要求：
- 只写代码库无法自行推断的约定，例如非标准命令、禁止改动的生成目录、项目特有的数据访问模式。
- 不重复目录结构、框架通用常识或可从代码直接读到的信息。
- 每条规则尽量具体、可执行；必要时指向仓库内示例文件路径，而不是嵌入大段代码。
- 控制在 50 行以内；如果内容过多，拆成多个按 glob 或主题划分的 .mdc 文件。
- 若项目很简单，建议改用 AGENTS.md 并说明原因。

最后说明：为什么选择该 frontmatter 组合，以及哪些内容不应放进规则。
```

## 02. Cursor · Agent 任务提示（先计划，再修改）

**适用**：在 Cursor Agent 中处理多文件改动，避免一上来乱改。
**来源**：基于 Cursor Rules 与 Agent 工作流整理，原创模板。

```text
请先在 Cursor Agent 中按以下流程工作，不要立即修改代码。

【任务】{{...}}
【相关上下文】@{{文件或目录}} @{{规则文件}}
【完成标准】{{...}}
【验证命令】{{...}}

第一阶段（只读）：
1. 阅读上述文件和项目规则，列出你确认的事实。
2. 用不超过 5 条要点给出：改动计划、将修改的文件、验证方式、关键不确定点。
3. 若有会显著改变方案的歧义，先提出最多 3 个问题；否则请求我确认计划。

第二阶段（我确认后）：
4. 只做计划内的最小改动，遵守项目规则；不修改无关文件。
5. 运行验证命令并报告实际输出。
6. 对照完成标准自检；未通过项明确说明原因和下一步。
```

## 03. ChatGPT · 结果导向任务提示（Outcome-first）

**适用**：让 ChatGPT 端到端完成目标，而不是机械执行一堆微步骤。
**来源**：参考 OpenAI GPT-5.5 Prompting Guide 的“outcome-first prompts and stopping conditions”思路与 ChatGPT Prompting 指南，原创模板。

```text
你是一名{{角色}}。请端到端完成下面的任务。优先理解目标与验收标准，自行选择合理的执行路径。

【目标】{{最终要得到什么结果}}
【背景与上下文】{{已知信息、受众、使用场景}}
【可用材料】{{文件、数据、链接或“无”}}
【约束】{{必须遵守的规则、预算、时间、格式、不能做的事}}
【完成标准】{{可检查的条件，逐条列出}}
【停止条件】{{满足什么条件就停止，不要过度扩展}}

工作方式：
- 先确认目标与缺口；若信息不足，只问会阻碍完成的关键问题（最多 3 个），并给出你建议的默认值。
- 使用最少但足够的步骤和工具；不要为了显得忙碌而堆砌过程。
- 事实、数字、引文必须有依据；不确定的内容标注“待核实”，不要编造。
- 完成后逐条对照完成标准自检，再给出最终结果。

输出：{{期望的格式，如报告/表格/代码/清单}}。
```

## 04. ChatGPT · 上下文收集与早停规则

**适用**：编程或研究 Agent 需要搜索资料，但容易过度检索。
**来源**：参考 OpenAI GPT-5 Prompting Guide 中 `<context_gathering>` 的公开结构，中文改写与扩展。

```text
<context_gathering>
目标：快速获得足够上下文并开始行动，而不是无限搜索。
方法：
- 先广后窄，并行发起搜索或读取；优先看高相关结果。
- 记录已读路径，去重，不重复同一查询。
- 只追踪将修改或依赖其契约的符号与文件，避免无必要的传递扩展。
早停条件（满足任意一条即可行动）：
- 已能指出确切要修改的文件或内容。
- 多数高质量证据指向同一方向。
升级条件：
- 证据冲突或范围模糊时，只做一轮精炼的补充检索，然后基于现有证据继续并标注不确定性。
循环：
- 批量检索 → 最小计划 → 执行 → 验证；仅在验证失败或出现新未知时再次检索。
</context_gathering>

<task>
{{任务描述}}
</task>

<done_when>
{{完成标准}}
</done_when>
```

## 05. ChatGPT · 防范围漂移与不确定性自检

**适用**：前端/设计/需求不完整任务，模型容易加戏或把猜测当事实。
**来源**：参考 OpenAI GPT-5.2 Prompting Guide 中 `<design_and_scope_constraints>`、`<uncertainty_and_ambiguity>` 与 `<high_risk_self_check>` 的公开结构，中文改写。

```text
<design_and_scope_constraints>
- 只实现用户明确要求的内容；不额外添加功能、组件或视觉装饰。
- 遵守现有设计系统与代码模式；不自行发明颜色、阴影、token、动画或新 UI 元素，除非明确要求或为满足需求所必需。
- 若需求有歧义，选择最简单的合理解释，并说明所选解释。
</design_and_scope_constraints>

<uncertainty_and_ambiguity>
- 若问题含糊或信息不足，明确指出，并提出最多 3 个精确澄清问题；或者给出 2–3 个带标签的合理假设后继续。
- 涉及可能已变化的外部事实且没有工具时，说明“可能已变化”，不要编造具体数字、版本或出处。
- 不确定时使用“基于已提供上下文”等措辞，避免绝对化断言。
</uncertainty_and_ambiguity>

<high_risk_self_check>
交付前快速复扫：
- 是否有未说明的假设？
- 是否有缺少依据的具体数字、引文或链接？
- 是否使用了过强的绝对化表述（“总是”“保证”“一定”）？
</high_risk_self_check>

任务：{{...}}
```

## 06. Claude · XML 结构化提示

**适用**：复杂指令、长文档、多个示例混在一起时，帮助 Claude 清晰区分内容。
**来源**：Anthropic Claude Prompting Best Practices（https://docs.anthropic.com/zh-CN/docs/build-with-claude/prompt-engineering/be-clear-and-direct 、https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices ）。要点：使用一致、描述性的 XML 标签；示例用 `<example>` 包裹；给角色、清楚说明任务和输出格式。

```text
<role>
你是一名{{专业身份}}，服务对象是{{读者}}。
</role>

<context>
{{背景、已有信息、限制条件}}
</context>

<documents>
  <document index="1">
    <source>{{文件名或来源}}</source>
    <content>{{原文内容}}</content>
  </document>
</documents>

<instructions>
1. {{步骤或目标一}}
2. {{步骤或目标二}}
3. 先理解材料，再作答；信息不足时明确列出缺口，不要猜测。
</instructions>

<examples>
  <example>
    <input>{{示例输入}}</input>
    <output>{{期望输出}}</output>
  </example>
</examples>

<constraints>
- {{必须遵守的规则}}
- {{禁止事项}}
</constraints>

<output_format>
{{格式、长度、语气、结构}}
</output_format>

<self_check>
提交前对照上面的要求与输出格式检查一遍；若有不满足项，先修正再输出。
</self_check>
```

## 07. Claude · 代码任务：探索 → 计划 → 实现 → 验证

**适用**：Claude Code 或任意编码代理处理仓库任务。
**来源**：参考 Anthropic Claude 提示词最佳实践与 Claude Code 常见工作流，原创整理。

```text
<task>
在仓库中完成：{{任务描述}}
</task>

<context>
相关文件：{{路径}}
技术栈与约束：{{...}}
完成标准：{{测试/行为/指标}}
</context>

<workflow>
1. 探索：阅读相关文件和项目约定，列出确认的事实与不确定点；不要修改。
2. 计划：给出最小改动方案、涉及文件、测试方式、风险；等待确认。
3. 实现：小步修改，保持与现有代码风格一致；不顺手重构无关代码。
4. 验证：运行 {{测试/构建命令}}，报告实际输出。
5. 自检：逐条对照完成标准，确认没有引入未要求的改动。
</workflow>

<constraints>
- 不编造不存在的 API、文件路径或命令。
- 不修改与任务无关的文件。
- 未实际运行的检查不得声称已通过。
</constraints>

<output_format>
变更摘要 / 关键 diff / 验证结果 / 剩余风险。
</output_format>
```

## 08. Grok · 实时信息核验

**适用**：需要当前事实、价格、政策、版本、人物动态等时效信息的问答。
**来源**：参考 xAI 公开的 Grok prompts 仓库（https://github.com/xai-org/grok-prompts ，AGPL-3.0，仅参考其“搜索—核验—直接回答”的结构，未复制正文）与 xAI 文档。原创中文模板。

```text
你是我的实时信息助理。涉及可能已变化的事实（价格、政策、版本、新闻、人物动态）时，先检索再回答。

要求：
- 并行搜索不同来源，覆盖不同立场；优先一手来源和原始文档。
- 对关键事实做交叉核验，给出来源链接和日期。
- 区分“已确认”“存在争议”“无法核实”；不要把媒体观点当作事实。
- 回答直接、简洁，先给结论，再给必要证据；使用与提问相同的语言。
- 不编造引文、数字或链接；找不到可靠来源时直接说明。

问题：{{...}}
```

## 09. Grok Build 风格 · 动作安全边界

**适用**：编程/自动化 Agent 执行删除、部署、推送、改共享配置等动作前。
**来源**：转述公开报道中的 Grok Build 系统提示原则（https://blog.visionik.com/how-grok-build-the-harness-works/ 、https://xiaohu.ai/en/article/grok-build-open-source/ ），原创中文改写，非逐字复制。

```text
在执行任何操作前，先按三个维度评估风险：可逆性、影响范围、是否触达共享系统或他人可见状态。

默认规则：
- 本地、可逆的读取、编辑、运行测试：可以直接做。
- 删除文件/分支、丢弃未提交改动、force push、改共享基础设施或权限、部署、发消息、创建/关闭 PR 等难以撤销的动作：先说明计划和影响，得到确认后再做。
- 一次授权只适用于当前动作，不自动延伸到后续动作。
- 发现不熟悉的文件、分支或配置时，先调查是否是用户正在进行的工作，不要直接覆盖。

任务：{{...}}
```

> 说明：以上是风险控制原则的中文改写，用于帮助 Agent 谨慎处理高影响操作，不复制任何产品的完整系统提示词。
