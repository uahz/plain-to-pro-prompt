# plain-to-pro-prompt

English | [简体中文](README.md)

An open-source Skill that turns casual, vague requests into professional, executable prompts. It ships with **75 curated prompts** covering engineering roles, agent workflows, practitioner methods (Tibo / Philipp Schmid / Simon Willison), mainstream AI product styles (Cursor / ChatGPT / Claude / Grok), content creation, and image/video generation.

## What it does

- Turns a one-line request into a prompt that can be copied directly into an AI assistant, with clear goals, constraints, and acceptance criteria.
- Detects text, image, and video tasks and picks the matching prompt skeleton.
- Translates vague words such as “premium”, “simple”, or “viral” into observable requirements.
- Does not fabricate names, numbers, or links; unknown details stay as `{{placeholders}}`.
- Loads the built-in library on demand: engineering roles, agent workflows, practitioner methods, product styles, creator prompts, and visual prompts.

## Repository layout

```text
plain-to-pro-prompt/
├── SKILL.md                    # Main Skill: workflow, templates, self-check, output format
├── README.md / README.en.md
├── LICENSE
├── CONTRIBUTING.md / CODE_OF_CONDUCT.md / SECURITY.md
├── SOURCES.md                  # Sources, licenses, non-affiliation notice
├── CHANGELOG.md
├── references/
│   ├── prompt-patterns.md      # Templates, field order, vague-word translations
│   └── examples.md             # 5 before/after examples
├── library/
│   ├── README.md               # Library index, sources and licenses
│   ├── ROUTING.md              # Task → recommended prompt
│   ├── INDEX.md                # Generated index of all 75 prompts
│   ├── engineering.md          # 18 engineering roles
│   ├── agents.md               # 12 agent workflows
│   ├── practitioners.md        # Tibo, Philipp Schmid, Simon Willison, OpenAI Codex
│   ├── products.md             # Cursor, ChatGPT, Claude, Grok
│   ├── creators.md             # 15 creator and office prompts
│   └── image-video.md          # 11 image and video prompts
├── evals/                      # 15 evaluation cases and a 5-dimension rubric
├── scripts/                    # validate.py and build_index.py (stdlib only)
└── .github/                    # CI workflow and issue/PR templates
```

## Use as a Skill

Copy or clone the whole directory into your client's user Skill directory. For example:

```bash
git clone https://github.com/uahz/plain-to-pro-prompt.git \
  ~/.doubao/agent_mode/workspace/.user_skills/plain-to-pro-prompt
```

The exact directory differs by client; use the one your client actually reads.

Then ask:

> Turn this into a professional prompt: recommend beginner camping gear for a Xiaohongshu post, budget under 1000 RMB, not too salesy.

Or request a specific style:

> Use Tibo's Codex goal-contract style to turn my request into a `/goal`: add CSV export to the project.

> Generate a `.cursor/rules/api.mdc` using Cursor rule format.

> Turn “a coffee shop opening poster, premium, vertical” into an image prompt.

## Use the prompt library directly

No installation needed. Open [library/ROUTING.md](library/ROUTING.md) to pick by task, or [library/INDEX.md](library/INDEX.md) to browse all 75 prompts. Replace `{{variables}}` before use.

- [Engineering roles](library/engineering.md)
- [Agent workflows](library/agents.md)
- [Practitioner methods](library/practitioners.md)
- [AI product styles](library/products.md)
- [Content creation and office](library/creators.md)
- [Image and video](library/image-video.md)

## Where the prompts come from

Most prompts are original summaries and rewrites based on public, openly licensed projects and official documentation:

- [Awesome ChatGPT Prompts](https://github.com/f/awesome-chatgpt-prompts) (CC0-1.0)
- [Fabric](https://github.com/danielmiessler/Fabric) (MIT)
- [wshobson/agents](https://github.com/wshobson/agents) (MIT)
- [VoltAgent Awesome Claude Code Subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) (MIT)
- [GitHub Awesome Copilot](https://github.com/github/awesome-copilot) (MIT)
- [ChatGPT-Shortcut](https://github.com/rockbenben/ChatGPT-Shortcut) (MIT)
- Public talks/posts from Tibo (OpenAI Codex), Philipp Schmid (Google DeepMind), and Simon Willison
- Official documentation from Cursor, Anthropic Claude, OpenAI Codex, and xAI Grok

GPL/AGPL sources (such as ai-boost/awesome-prompts and xai-org/grok-prompts) are referenced for structure or methodology only; their text is not copied. See [SOURCES.md](SOURCES.md) and [library/README.md](library/README.md) for full attribution.

**Non-affiliation**: This is an independent project and is not affiliated with or endorsed by OpenAI, Google, Anthropic, Cursor, xAI, or any practitioner mentioned.

## Validate locally

```bash
python3 scripts/build_index.py --check
python3 scripts/validate.py
```

The scripts use only the Python standard library. GitHub Actions runs the same checks on every push and pull request.

## Contributing

Contributions are welcome. Please keep prompts focused, cite sources and licenses, never submit secrets or private data, and do not copy GPL/AGPL text. See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## License

Original content is licensed under the [MIT License](LICENSE). Third-party sources retain their own licenses; see [SOURCES.md](SOURCES.md).