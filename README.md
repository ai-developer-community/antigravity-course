# Google Antigravity Course

Code, workflows, and configs from **The Complete Google Antigravity Course (FREE)**.

- Build real AI software and systems with coding agents: [aiengineer.co](https://aiengineer.co)
- Free AI developer community: [skool.com/ai-developer](https://www.skool.com/ai-developer)

## What is in this repo

- `workflows/build_loop.py` : Plan -> Implement -> 3-way parallel Flash review -> Fix loop (`/run-workflow`)
- `workflows/pr_audit.py` : Parallel per-file diff audit on Flash (`/run-workflow`)
- `configs/mcp_config.chrome.json` : Connect Antigravity to your live logged-in Chrome tabs via Chrome DevTools MCP (`--autoConnect`)
- `configs/skills.json` : Share skills from one central repo across all your projects without a mega multi-folder project
- `sdk/pr_auditor.py` : Minimal Antigravity Python SDK agent with Pydantic structured output and read-only tools

## Recommended first-day setup

1. **Account:** Google Workspace plans only include a small starter quota and cannot upgrade to Google AI Pro or Ultra. Use a personal `@gmail.com` account on paid Pro/Ultra (and turn off telemetry in `Settings -> Account`), Pay As You Go via GCP, or Gemini Enterprise.
2. **Permissions default:** Open `Settings` (`Cmd + ,`) -> `General -> Global Permissions -> Permission Preset` and set **`Auto`** as your default so you do not have to think about it again. Avoid `Turbo` (it disables the terminal sandbox and opens your full filesystem).
3. **Localhost browser testing:** Add `localhost` under `Settings -> Browser -> Browser Actuation Rules`.
4. **Migrate from Claude Code:** Run `/migrate-agent-settings` in chat. It wraps your MCPs, skills, commands, subagents, and `CLAUDE.md` into one reversible plugin without modifying `~/.claude/`.
5. **Phone access:** Enable `Settings -> Application -> Enable Remote Control`, then open `antigravity.google.com` on your phone and tap **Share -> Add to Home Screen**.

## macOS power-user hotkeys

Press `Option + Cmd + /` anytime to view or customize all shortcuts.

| Shortcut | Action |
|---|---|
| `Cmd + ,` | Open Settings |
| `Option + Cmd + /` | Open Keyboard Shortcuts |
| `Cmd + K` | Full-text search across past conversations |
| `Cmd + Shift + K` | Switch projects |
| `Cmd + P` / `Cmd + Shift + P` | Quick-open file / Command Palette |
| `Cmd + D` / `Cmd + Shift + D` | Split conversations Right / Down |
| `Cmd + Shift + M` | Maximize side panel (floating composer stays at bottom) |
| `Cmd + J` | Toggle integrated terminal |
| `Cmd + L` / `C` (with text selected) | Quote or Comment on diffs, web pages, and PDFs |
| `Cmd + E` (with terminal text selected) | Launch `/btw` side question from terminal output |
| `Ctrl + M` / `Option + M` | Voice dictation / mute mic in live Voice mode |

## Running the Dynamic Workflows

Dynamic Workflows run on Antigravity's bundled Python runtime and work on **all plans, including Free**.

```text
/run-workflow Run workflows/build_loop.py with task="Add input validation to the signup route"
/run-workflow Run workflows/pr_audit.py
```

## Connecting live Chrome (`--autoConnect`)

1. In Chrome (`v144+`), open `chrome://inspect/#remote-debugging` and check **Allow remote debugging for this browser instance**.
2. Merge `configs/mcp_config.chrome.json` into `~/.gemini/config/mcp_config.json`.
3. Restart the server in **Customizations -> Installed -> MCP Servers** and click **Allow** when Chrome prompts.

## Running the Python SDK example

The Python SDK uses `GEMINI_API_KEY`, Vertex AI (`vertex=True`), or a free local model (not your consumer Pro/Ultra subscription). For scripting on your Pro/Ultra plan, use `agy -p` or `/run-workflow`.

```bash
pip install google-antigravity pydantic
export GEMINI_API_KEY="your_api_key_here"
python sdk/pr_auditor.py
```
