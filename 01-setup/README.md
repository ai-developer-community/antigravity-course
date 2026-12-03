# 01: Setup, Permissions & Hotkeys

## First-day defaults (do these once)

1. **Install first:** Install **Antigravity App** (the desktop command center used throughout this course; Antigravity IDE is the standalone code editor) and install the `agy` CLI so you can import plugins and run headless commands:
   ```bash
   curl -fsSL https://antigravity.google/cli/install.sh | bash
   ```
2. **Account:** Paid Google Workspace accounts only get a small starter quota and cannot upgrade to Google AI Pro or Ultra. Use a personal `@gmail.com` on paid Pro/Ultra (and turn off telemetry in `Settings -> Account`), Pay As You Go via GCP, or Gemini Enterprise.
3. **Permissions default:** Open `Settings` (`Cmd + ,`) -> `General -> Global Permissions -> Permission Preset` and set **`Auto`** as your global default so you do not have to think about it again. Avoid `Turbo` (equivalent to Claude Code's `--dangerously-skip-permissions`: it turns off the terminal sandbox and opens your full filesystem).
4. **Localhost browser access:** Add `localhost` under `Settings -> Browser -> Browser Actuation Rules` so browser subagents can click and type on local dev servers without prompting per port.
5. **Migrate Claude Code in one prompt:** Run `/migrate-agent-settings` in chat (wraps MCPs, skills, commands, subagents, and global `CLAUDE.md` into one reversible plugin without editing `~/.claude/`). For `~/.claude/plugins/`, run `agy plugin import claude`. Note: Antigravity does not natively read repo-level `CLAUDE.md` (mirror or rename to `AGENTS.md`), and migrated MCP plugins with `${VAR}` placeholders start disabled until you fill them in.
6. **Phone access:** Toggle `Settings -> Application -> Enable Remote Control`, open `antigravity.google.com` on your phone, and tap **Share -> Add to Home Screen**.

## Top macOS hotkeys (`Option + Cmd + /` shows all)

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
| `Cmd + L` / `C` (with selection) | Quote or Comment on diffs, web pages, and PDFs |
| `Cmd + E` (terminal selection) | Launch `/btw` side question from terminal output |
| `Ctrl + M` / `Option + M` | Voice dictation / mute mic in live Voice mode |
