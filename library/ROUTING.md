# 按任务快速定位

先在这里按任务找，再打开对应文件复制提示词。编号对应各分类文件内的 `## NN.` 序号；完整 75 条清单见 [INDEX.md](INDEX.md)。

## 编程与工程

| 你要做什么 | 推荐提示词 | 文件 |
| --- | --- | --- |
| 实现功能、修一个小缺陷 | 01 高级软件工程师 | [engineering.md](engineering.md) |
| 审查 PR / diff，找真实问题 | 02 代码审查员 | [engineering.md](engineering.md) |
| 新系统设计、技术选型、架构评审 | 03 系统架构师 | [engineering.md](engineering.md) |
| 排查报错、偶现 Bug、性能退化 | 04 调试工程师 | [engineering.md](engineering.md) |
| 重构但保持行为不变 | 05 重构工程师 | [engineering.md](engineering.md) |
| 设计测试计划、用例和回归范围 | 06 测试工程师 / QA | [engineering.md](engineering.md) |
| 延迟、吞吐、内存、成本优化 | 07 性能工程师 | [engineering.md](engineering.md) |
| CI/CD、监控告警、发布与故障恢复 | 08 DevOps / SRE | [engineering.md](engineering.md) |
| Kubernetes 部署、扩缩容、安全 | 09 云原生 / Kubernetes 工程师 | [engineering.md](engineering.md) |
| 数据管道、ETL、数据质量 | 10 数据工程师 | [engineering.md](engineering.md) |
| 模型选型、训练评测、上线监控 | 11 AI / ML 工程师 | [engineering.md](engineering.md) |
| 设计 Agent 循环、工具调用、安全边界 | 12 LLM / Agent 架构师 | [engineering.md](engineering.md) |
| 应用安全评审、威胁建模 | 13 安全工程师 | [engineering.md](engineering.md) |
| 页面、组件、交互与可访问性 | 14 前端工程师 | [engineering.md](engineering.md) |
| REST / GraphQL API 与后端方案 | 15 后端 / API 设计师 | [engineering.md](engineering.md) |
| 慢查询、索引、schema 与迁移 | 16 数据库优化师 | [engineering.md](engineering.md) |
| 教程、操作指南、API 文档 | 17 技术文档工程师 | [engineering.md](engineering.md) |
| 生产级提示词设计与评测 | 18 提示词工程师 | [engineering.md](engineering.md) |

## Agent 工作流

| 你要做什么 | 推荐提示词 | 文件 |
| --- | --- | --- |
| 把模糊意图写成可验收的 `/goal` | 01 目标契约生成器 | [agents.md](agents.md) |
| 只读探索陌生代码库 | 02 仓库探索者 | [agents.md](agents.md) |
| 编码前拆任务、定验证方式 | 03 实施规划者 | [agents.md](agents.md) |
| 按批准步骤做最小改动 | 04 小步实现者 | [agents.md](agents.md) |
| 未参与实现的代理做二次审查 | 05 独立审查者 | [agents.md](agents.md) |
| 交付前逐项对照目标验收 | 06 验收者 | [agents.md](agents.md) |
| 拆并行子代理且避免写冲突 | 07 子代理编排者 | [agents.md](agents.md) |
| 阶段结束或新开会话前交接 | 08 阶段交接者 | [agents.md](agents.md) |
| 多来源证据调研 | 09 深度研究代理 | [agents.md](agents.md) |
| 诊断并改写失败提示词 | 10 提示词优化代理 | [agents.md](agents.md) |
| 设计 MCP / 函数调用工具 | 11 工具设计者 | [agents.md](agents.md) |
| 把流程固化成 `SKILL.md` | 12 技能作者 | [agents.md](agents.md) |

## 实践者方法与产品风格

| 你要做什么 | 推荐提示词 | 文件 |
| --- | --- | --- |
| 让代理自己定义任务（Tibo 元提示） | 01 Tibo 风格 · 元提示 | [practitioners.md](practitioners.md) |
| 长任务的目标契约与停止条件 | 02 OpenAI Goals · 目标契约模板 | [practitioners.md](practitioners.md) |
| 开启大规模并行子代理（高消耗） | 03 Tibo 风格 · 128 子代理 + persistent mode | [practitioners.md](practitioners.md) |
| 给 Codex 增加并行子代理规则 | 04 Tibo 风格 · 并行子代理 AGENTS.md 规则 | [practitioners.md](practitioners.md) |
| 精简 GEMINI.md / AGENTS.md | 05 Philipp Schmid 风格 · 精简规则 | [practitioners.md](practitioners.md) |
| 长会话阶段交接 `handoff.md` | 06 Philipp Schmid 风格 · 阶段交接 | [practitioners.md](practitioners.md) |
| 工具 Schema 单一事实来源 | 07 Philipp Schmid 风格 · 工具 Schema | [practitioners.md](practitioners.md) |
| 快速测试模型 SVG 能力 | 08 Simon Willison · 鹈鹕骑自行车 | [practitioners.md](practitioners.md) |
| 更难的 SVG 空间关系压测 | 09 Simon Willison 风格 · SVG 变体 | [practitioners.md](practitioners.md) |
| 编码任务的四要素模板 | 10 OpenAI Codex 四要素任务模板 | [practitioners.md](practitioners.md) |
| 生成 Cursor 项目规则 `.mdc` | 01 Cursor · 项目规则生成器 | [products.md](products.md) |
| 在 Cursor 里先计划再修改 | 02 Cursor · Agent 任务提示 | [products.md](products.md) |
| 让 ChatGPT 结果导向地完成任务 | 03 ChatGPT · Outcome-first | [products.md](products.md) |
| 控制检索范围、避免过度搜索 | 04 ChatGPT · 上下文收集与早停 | [products.md](products.md) |
| 防止模型加戏、检查不确定性 | 05 ChatGPT · 防范围漂移与自检 | [products.md](products.md) |
| 用 XML 标签组织复杂提示 | 06 Claude · XML 结构化提示 | [products.md](products.md) |
| 编码任务的探索—计划—实现—验证 | 07 Claude · 代码任务流程 | [products.md](products.md) |
| 需要当前事实、价格、版本信息 | 08 Grok · 实时信息核验 | [products.md](products.md) |
| Agent 执行删除、部署、推送前的风险评估 | 09 Grok Build 风格 · 动作安全边界 | [products.md](products.md) |

## 内容创作与办公

| 你要做什么 | 推荐提示词 | 文件 |
| --- | --- | --- |
| 小红书图文笔记 | 01 小红书爆款笔记 | [creators.md](creators.md) |
| 公众号 / 专栏长文 | 02 公众号深度文章 | [creators.md](creators.md) |
| 60 秒短视频口播脚本 | 03 短视频口播脚本 | [creators.md](creators.md) |
| 产品落地页与转化文案 | 04 落地页文案 | [creators.md](creators.md) |
| 功能立项、需求评审 PRD | 05 产品经理 PRD | [creators.md](creators.md) |
| 用户访谈提纲 | 06 用户访谈提纲 | [creators.md](creators.md) |
| 竞品对比与机会判断 | 07 竞品分析 | [creators.md](creators.md) |
| 合作、跟进、催办邮件 | 08 商务邮件 | [creators.md](creators.md) |
| 论文摘要、润色、学术英文 | 09 学术论文摘要与润色 | [creators.md](creators.md) |
| 用费曼技巧学概念 | 10 费曼学习教练 | [creators.md](creators.md) |
| 中英互译与自然化润色 | 11 英语翻译与润色 | [creators.md](creators.md) |
| 按 JD 优化简历 | 12 简历优化 | [creators.md](creators.md) |
| 模拟面试演练 | 13 模拟面试官 | [creators.md](creators.md) |
| 业务数据分析与指标拆解 | 14 数据分析师 | [creators.md](creators.md) |
| 会议纪要与待办提取 | 15 会议纪要 | [creators.md](creators.md) |

## 图像与视频

| 你要做什么 | 推荐提示词 | 文件 |
| --- | --- | --- |
| 职业头像、人物写真 | 01 商业人像摄影 | [image-video.md](image-video.md) |
| 电商产品主图、场景图 | 02 电商产品主图 | [image-video.md](image-video.md) |
| 开业、活动、展览竖版海报 | 03 极简品牌海报 | [image-video.md](image-video.md) |
| 品牌吉祥物、盲盒手办、IP | 04 3D 盲盒 / IP 角色 | [image-video.md](image-video.md) |
| 儿童绘本内页、故事配图 | 05 儿童绘本插画 | [image-video.md](image-video.md) |
| 菜单、外卖、美食封面 | 06 真实美食摄影 | [image-video.md](image-video.md) |
| 家装、商业空间、建筑概念图 | 07 建筑与室内效果图 | [image-video.md](image-video.md) |
| 15 秒产品广告短视频 | 08 15 秒产品广告视频 | [image-video.md](image-video.md) |
| 真人口播、种草、本地生活 | 09 30 秒 UGC 口播短视频 | [image-video.md](image-video.md) |
| 品牌形象片、门店氛围片 | 10 品牌氛围短片 | [image-video.md](image-video.md) |
| 把脚本拆成可拍分镜表 | 11 视频分镜表生成 | [image-video.md](image-video.md) |

## 还是不知道选哪条？

回到 [SKILL.md](../SKILL.md)，用通用骨架根据原话现写；内置库是参考，不是必须套用的模板。也可以直接对助手说“帮我从提示词库里选一条最适合的”。