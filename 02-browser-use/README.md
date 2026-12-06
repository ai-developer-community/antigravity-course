# 02: Browser Use (Built-In vs Live Chrome)

## What it is

Antigravity can drive a real browser visually and via the DOM in two ways: the built-in `/browser` side-panel browser, or your own live Chrome window connected over `chrome-devtools-mcp --autoConnect`.

## How is this different to APIs, Playwright scripts, and each other

- **Versus an official API:** Always use an API when one exists (for example, updating YouTube video descriptions via the YouTube Data API). Browser automation is for the last mile that has no API, or for testing live visual UIs.
- **Versus writing a Playwright script:** You do not write or maintain brittle CSS selectors. A dedicated Gemini Flash browser agent adapts to minor UI changes on the fly.
- **Built-in `/browser` vs Live Chrome MCP (App vs CLI):**
  - **Antigravity App personal accounts (`v2.30+`):** `/browser` (and plain-language browser prompts) drives Antigravity's built-in side-panel browser: zero setup, fastest, parallel tabs, persistent login profile, and inspects console errors and sanitized network logs. It cannot see your existing Chrome tabs or run Lighthouse/heap snapshots/`evaluate_script`. To use live Chrome here, add `mcp_config.chrome.json` and ask a Flash subagent **without** `/browser`.
  - **Antigravity CLI (`agy`) & App enterprise accounts:** `/browser` **automatically** launches Chrome DevTools MCP against local Chrome (`v144+`) once remote debugging is enabled — no manual `mcp_config.json` required.

## Clear use cases and examples

- **No-API admin tasks:** Posting and pinning CTA comments on YouTube videos (descriptions have an API; pinned comments do not).
- **Localhost UI verification:** Clicking through signup, checkout, or responsive layout checks on `localhost:3000` after edits (including console/network error checks right inside built-in `/browser`).
- **Live Chrome DevTools profiling:** Using existing logged-in Chrome tabs/cookies, Lighthouse LCP audits, heap snapshots, throttling, or `evaluate_script`.

## When to use vs when not to

- **Use Built-in `/browser` (App personal) when:** Testing `localhost`, checking visual flows and console/network errors, or running fast parallel web checks with zero setup.
- **Use Live Chrome MCP when:** You need existing Chrome cookies and extensions, Lighthouse audits, heap snapshots, throttling, or `evaluate_script` (automatic via `/browser` in CLI).
- **Do not use either when:** A REST/GraphQL API or CLI exists, or you only need to fetch static docs (`search_web` or `curl` is faster and cheaper).

## Wire live Chrome in App personal accounts (30 seconds)

1. Open `chrome://inspect/#remote-debugging` in Chrome (`v144+`) and check **Allow remote debugging for this browser instance**.
2. Merge [`mcp_config.chrome.json`](mcp_config.chrome.json) into `~/.gemini/config/mcp_config.json`.
3. Restart `chrome-devtools` in **Customizations -> Installed -> MCP Servers** and click **Allow** when Chrome prompts.

## Runnable demo prompts

**Built-in `/browser`** (sign into YouTube once inside Antigravity's built-in browser side panel first):

```text
/browser Open my YouTube channel videos page. For the 3 most recent videos, check if there is already a pinned comment. Skip any video that already has one. Otherwise, post this exact comment, pin it, and verify the Pinned badge before moving to the next video:

Build real AI software and systems with coding agents: https://aiengineer.co
```

**Live Chrome MCP** (skip `/browser` and delegate to a Flash subagent):

```text
Spawn a Flash subagent using the chrome-devtools MCP tools to open my YouTube Studio tab in Chrome, check the 3 most recent videos for a pinned comment, and pin the CTA comment on any video missing one.
```
