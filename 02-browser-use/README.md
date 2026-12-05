# 02: Browser Use (Built-In vs Live Chrome)

## What it is

Antigravity can drive a real browser visually and via the DOM in two ways: the built-in `/browser` side-panel browser, or your own live Chrome window connected over `chrome-devtools-mcp --autoConnect`.

## How is this different to APIs, Playwright scripts, and each other

- **Versus an official API:** Always use an API when one exists (for example, updating YouTube video descriptions via the YouTube Data API). Browser automation is for the last mile that has no API, or for testing live visual UIs.
- **Versus writing a Playwright script:** You do not write or maintain brittle CSS selectors. A dedicated Gemini Flash browser agent adapts to minor UI changes on the fly.
- **Built-in `/browser` vs Live Chrome MCP:**
  - **Built-in `/browser`** is fastest and zero setup, runs parallel tabs without stealing window focus, and keeps a persistent login profile inside Antigravity. It cannot see your existing Chrome tabs or run Lighthouse and heap profiles.
  - **Live Chrome (`chrome-devtools` MCP)** attaches to your already logged-in Chrome tabs and unlocks Lighthouse, network traces, heap snapshots, and `evaluate_script`. It takes 30 seconds to wire up and must be invoked via a Flash subagent **without** `/browser`.

## Clear use cases and examples

- **No-API admin tasks:** Posting and pinning CTA comments on YouTube videos (descriptions have an API; pinned comments do not).
- **Localhost UI verification:** Clicking through signup, checkout, or responsive layout checks on `localhost:3000` after edits.
- **Live Chrome debugging:** Inspecting console errors, failed network requests, cookies, or Lighthouse LCP metrics on an already authenticated staging tab.

## When to use vs when not to

- **Use Built-in `/browser` when:** Testing `localhost`, checking visual flows, or running fast parallel web checks with zero setup.
- **Use Live Chrome MCP when:** You need existing Chrome cookies and extensions, or real Chrome DevTools profiling (Lighthouse, memory leaks, network inspection).
- **Do not use either when:** A REST/GraphQL API or CLI exists, or you only need to fetch static docs (`search_web` or `curl` is faster and cheaper).

## Wire live Chrome in 30 seconds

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
