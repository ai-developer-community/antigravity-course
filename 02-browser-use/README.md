# 02: Browser Use (Built-In vs Live Chrome)

- **Built-in `/browser` (fastest, zero setup):** Runs on a dedicated Gemini Flash subagent in Antigravity's lean side-panel browser, supports parallel tabs with zero focus theft, and keeps a persistent cookie profile (sign in once and it stays signed in).
- **Live Chrome (`mcp_config.chrome.json`):** Use when you want your existing logged-in Chrome tabs, extensions, Lighthouse audits, performance traces, or `evaluate_script`. Delegate live Chrome loops to a **Flash subagent** for speed.

## Wire live Chrome in 30 seconds

1. Open `chrome://inspect/#remote-debugging` in Chrome (`v144+`) and check **Allow remote debugging for this browser instance**.
2. Merge [`mcp_config.chrome.json`](mcp_config.chrome.json) into `~/.gemini/config/mcp_config.json`.
3. Restart `chrome-devtools` in **Customizations -> Installed -> MCP Servers** and click **Allow** when Chrome prompts.

## Real no-API demo prompt (YouTube pinned comments)

YouTube descriptions have an official API; **pinned comments do not**.

```text
/browser Open my YouTube channel videos page. For the 3 most recent videos, check if there is already a pinned comment. Skip any video that already has one. Otherwise, post this exact comment, pin it, and verify the Pinned badge before moving to the next video:

Build real AI software and systems with coding agents: https://aiengineer.co
```
