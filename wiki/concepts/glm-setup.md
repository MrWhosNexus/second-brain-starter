---
title: GLM Setup
tags: [glm, claude-code, setup, models]
sources:
  - https://docs.z.ai/devpack/tool/claude (accessed 2026-12-24)
  - https://docs.z.ai/devpack/overview (accessed 2026-12-24)
  - https://docs.z.ai/devpack/faq (accessed 2026-12-24)
  - https://docs.z.ai/devpack/usage-policy (accessed 2026-12-24)
  - https://docs.z.ai/guides/llm/glm-5.4 (accessed 2026-12-24)
  - https://docs.z.ai/devpack/mcp/vision-mcp-server (accessed 2026-12-24)
  - https://docs.z.ai/devpack/mcp/search-mcp-server (accessed 2026-12-24)
  - https://docs.z.ai/devpack/mcp/reader-mcp-server (accessed 2026-12-24)
related: [[glm-3d-workflow]]
last_updated: 2026-12-24
---

# GLM Setup

What GLM needs to work well in Claude Code. The facts come from Z.ai's pages. **We have not run this setup ourselves.** Model names and limits change, so check the pages when something does not match. How to work with GLM day to day is in `rules/glm.md`.

## 1. Settings

In `~/.claude/settings.json`. If the file has other settings, change only the `env` part.

```json
{
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "YOUR_ZAI_KEY",
    "ANTHROPIC_BASE_URL": "https://api.z.ai/api/anthropic",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "glm-5.3-flash[1m]",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "glm-5.4[1m]",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "glm-5.4[1m]",
    "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "1000000",
    "CLAUDE_CODE_MAX_CONTEXT_TOKENS": "1000000",
    "API_TIMEOUT_MS": "3000000"
  }
}
```

- The key belongs in this file only. Never in this wiki, a project, a prompt or a chat. On Linux and macOS: `chmod 600 ~/.claude/settings.json`.
- Z.ai's page contradicts itself: its text names GLM-5.3-Flash for all three slots, its settings block uses GLM-5.4 for the two bigger ones. The block above follows the settings block, so the stronger model does the hard work.
- Open a new terminal after a change, start `claude`, and check the model with `/status`.

## 2. Pictures

Z.ai's GLM-5.4 page lists image and video as input. Its pages do not say whether pictures reach the model **through Claude Code**. So test it, and install the picture tool as a second way. It needs Node.js 22 or newer:

```bash
claude mcp add -s user zai-mcp-server --env Z_AI_API_KEY=YOUR_ZAI_KEY Z_AI_MODE=ZAI -- npx -y "@z_ai/mcp-server"
```

Give it a file path, not a pasted picture. Useful tools: `image_analysis` (describe a picture), `ui_diff_check` (compare two), `diagnose_error_screenshot`, `video_analysis` (MP4, MOV, M4V up to 8 MB).

**The eye test.** Use a photo only you know:

> Look at /path/photo.jpg and tell me what stands on the left.

Then again: "Use image_analysis on /path/photo.jpg and tell me what stands on the left." Use whichever way was right. If both are wrong, do no visual work until one works.

## 3. Web search and reading

```bash
claude mcp add -s user -t http web-search-prime https://api.z.ai/api/mcp/web_search_prime/mcp --header "Authorization: Bearer YOUR_ZAI_KEY"
```

```bash
claude mcp add -s user -t http web-reader https://api.z.ai/api/mcp/web_reader/mcp --header "Authorization: Bearer YOUR_ZAI_KEY"
```

These commands keep the key in your terminal history. Clear it afterwards if others use the computer.

## 4. Limits

| Plan | Credits per 5 hours | Credits per week | Projects at once (Z.ai's advice) |
|---|---|---|---|
| Lite | 2,000 | 10,000 | 1 |
| Pro | 12,000 | 60,000 | 1 to 2 |
| Max | 28,000 | 140,000 | 2 or more |

Outside peak hours use costs half. Peak is Monday to Friday, 14:00 to 18:00 in UTC+8. Picture, search and reader tools draw on the same credits. When they run out, calls stop until the next 5-hour window. Z.ai gives no number for parallel helpers: start with one. Sharing an account is forbidden.

## 5. When it does not work

| What you see | What to do |
|---|---|
| Settings have no effect | Close every window, open a new terminal, start `claude` again. Check the JSON for missing commas |
| Error 1113, "Insufficient Balance" | The plan is not being used. Check the base URL, and that the model is one your plan covers |
| Picture tool: "connection closed" | Check `node -v`: it must be 22 or newer |
| Picture tool: invalid key | `Z_AI_MODE=ZAI` must match the site the key comes from |
| Calls stop completely | Credits are used up. Wait for the next window |

Z.ai also suggests deleting `settings.json` and starting over. That removes your hooks too: copy the file first and run `python3 install.py` again afterwards.

## Not known

Z.ai's pages do not mention skills, plugins or effort settings with GLM in Claude Code. That is why the rules here also work as plain files.
