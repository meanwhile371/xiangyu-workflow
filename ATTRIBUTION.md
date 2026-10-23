# 第三方内容与出处

本仓库的 `vendor/` 目录收录了第三方开源项目的原文，按原样保存，未作修改。

## ARIS — Auto-claude-code-research-in-sleep

| 项 | 内容 |
|---|---|
| 上游 | https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep |
| 提交 | `23745b69a14880b5716d1773e5d20f5f1e6ab1d6`（2026-10-22） |
| 许可 | MIT，© 2026 wanshuiyin，全文见 [`vendor/aris/LICENSE`](vendor/aris/LICENSE) |
| 收录内容 | `vendor/aris/skills/`（86 个技能）、`vendor/aris/templates/`（模板）、`vendor/aris/mcp-servers/`（审稿用 MCP 服务器） |

**改动情况：原样复制，未作修改。** 每个文件都与上述提交逐字节一致，可用 `cmp` 复核。

**收录范围**：排除了 `skills-codex`、`skills-codex-claude-review`、`skills-codex-gemini-review` 三个目录。它们是为另一套执行器准备的重复副本，与主技能集内容重叠，本机用不到。

### 上游自带的第三方声明

- `vendor/aris/skills/proof-orchestrator/NOTICE.md` — 说明该技能改编自 EtaSkill，由原作者作为版权持有人以 MIT 重新授权。
- `vendor/aris/skills/paper-poster-html/NOTICE.md` 与 `LICENSES/posterly-MIT.txt` — 说明该技能内嵌了 posterly（MIT，© 2026 Ruishuo Chen）的部分代码。

这两份声明随目录一并保留，请勿删除。

### 运行时依赖（需另行准备）

这些技能由上游设计为**Claude 执行、另一家族的模型审稿**。约 49 个技能调用名为 `codex` 的 MCP 服务器；另有技能依赖 `llm-chat`、`gemini-review`、`minimax-chat` 等服务器。这些服务器的源码在 `vendor/aris/mcp-servers/`，但**都需要本机未安装的外部组件或密钥**，未配置时相关技能在审稿环节会失败：

| 服务器 | 需要什么 |
|---|---|
| `codex`（codex-exec） | 安装 `codex` CLI 并完成 `codex login`（需 ChatGPT 订阅） |
| `llm-chat` | 任意 OpenAI 兼容 API 的密钥与地址 |
| `gemini-review` | Gemini 的密钥或 CLI |
| `minimax-chat` | MiniMax 的密钥 |
| `manual-review` | **不需要密钥**，在浏览器里手动把审稿提示词贴到另一家族模型 |

未完成上述配置时，其余步骤仍可运行。

## 本仓库自有内容

`workflows/`、`references/`、`SKILL.md`、`README.md` 为本仓库自行撰写的内容。其中部分方法参考了 ARIS，均用中文重新组织，未复制 ARIS 原文；ARIS 原文在 `vendor/aris/` 中单独保存。
