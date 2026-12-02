# Agent Skills installation and platform compatibility

Snuhy Career Studio includes a full plugin archive and 150 individual Agent Skills. Choose the installation method supported by your host.

## Full plugin archive

Download [snuhy-career-studio-0.1.2.zip](https://github.com/Hassan4SEO/snuhy-career-studio/releases/download/v0.1.2/snuhy-career-studio-0.1.2.zip).

| Platform | Install |
|---|---|
| ChatGPT | **Plugins → Add → Upload plugin archive → Add plugin → Install plugin**. Tested on ChatGPT in Edge. [Screenshots](README.md#chatgpt) |
| Claude on the web | **Plugins → Add → Upload plugin**. In a new chat, select a skill from **+ → Plugins → Snuhy Career Studio**. Tested on Claude in Edge. [Screenshots](README.md#claude) |
| Claude Code | Extract the archive, open the extracted folder, and run `claude --plugin-dir .`. Try `/snuhy-career-studio:cv-review`. [Claude Code plugin docs](https://code.claude.com/docs/en/plugins/manifest-reference) |
| Codex | Use the plugin installation flow available in your Codex environment. The archive includes the Agent Plugins manifest. For individual skills, use the workspace path below. [OpenAI Agent Skills docs](https://learn.chatgpt.com/docs/build-skills) |

The Edge test covered plugin installation and a synthetic resume review and job-match exercise in ChatGPT and Claude. Upload availability may depend on your plan or workspace settings.

## Perplexity Computer

In **Computer → Skills**, select **Create skill → Upload a skill** and upload an individual `SKILL.md` file. Download one of these starter skills using GitHub’s **Raw** or download control, and use a fresh Computer task to try it:

- [cv-review](../../skills/cv-review/SKILL.md) for strengths, weaknesses, and top fixes.
- [cv-job-match](../../skills/cv-job-match/SKILL.md) for evidence against a specific job description.
- [cv-mock-interview](../../skills/cv-mock-interview/SKILL.md) for tailored questions or a scored mock interview.

Perplexity Computer imports one skill per upload. Its documented upload formats are `.md` or a ZIP with a root `SKILL.md`, so use the individual downloads above. [Perplexity Computer documentation](https://www.perplexity.ai/en-GB/hub/workshops/perplexity-computer-for-buyside-professionals)

## Workspace Agent Skills

Clone or download the repository, review the [skill catalog](../../SKILLS.md), and place the chosen skill directory in your agent's workspace skill path. For example, copy `skills/cv-review/` as `.agents/skills/cv-review/` on hosts that use the shared path. Restart or refresh the client if skill discovery requires it, then invoke the skill by name.

| Client | Documented workspace location |
|---|---|
| Codex | `.agents/skills/<name>/SKILL.md`. [OpenAI](https://learn.chatgpt.com/docs/build-skills) |
| GitHub Copilot, including agent mode in VS Code | `.github/skills/<name>/SKILL.md` or `.agents/skills/<name>/SKILL.md`. [GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) |
| Cursor / Grok Build Agents Window | `.cursor/skills/<name>/SKILL.md` or `.agents/skills/<name>/SKILL.md`. [Agent skills docs](https://docs.grok.com/build/agents-window/skills) |
| Gemini CLI | `.gemini/skills/<name>/SKILL.md` or `.agents/skills/<name>/SKILL.md`. [Gemini CLI](https://geminicli.com/docs/cli/skills/) |
| Google Antigravity | `.agents/skills/<name>/SKILL.md`. [Antigravity](https://antigravity.google/docs/skills/) |
| OpenCode | `.opencode/skills/<name>/SKILL.md` or `.agents/skills/<name>/SKILL.md`. [OpenCode](https://opencode.ai/docs/skills/) |
| OpenClaw | `skills/<name>/SKILL.md` or `.agents/skills/<name>/SKILL.md` under the agent's workspace. You can use the cloned project as that workspace if appropriate. [OpenClaw](https://docs.openclaw.ai/tools/skills) |
| Windsurf / Devin Local | `.agents/skills/<name>/SKILL.md`. Devin also reads `.devin/skills/<name>/SKILL.md` and the legacy `.windsurf/skills/<name>/SKILL.md`. [Devin Local](https://docs.devin.ai/desktop/devin-local/customizations) |
| Cline | `.cline/skills/<name>/SKILL.md`. [Cline](https://docs.cline.bot/customization/skills) |

The Perplexity and workspace routes above follow each host's documented Agent Skills format. End-to-end testing to date covered ChatGPT and Claude on the web. Keep the repository available when a skill references shared scripts, examples, or other skills. For actual PDF or Word extraction and export, use the [local CLI instructions](../../README.md#local-cli). Live job discovery requires web access in the host. Mock interviews and review of supplied material can use the content in the current conversation.
