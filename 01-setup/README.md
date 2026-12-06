# 01: Setup, Permissions, Organization & Hotkeys

## First-day defaults (do these once)

1. **Install first:** Install **Antigravity App** (desktop command center) and the `agy` CLI so plugin import and headless commands work:
   ```bash
   curl -fsSL https://antigravity.google/cli/install.sh | bash
   ```
2. **Account:** Paid Google Workspace accounts only get a small starter quota and cannot upgrade to Google AI Pro or Ultra. Use a personal `@gmail.com` on paid Pro/Ultra (and turn off telemetry in `Settings -> Account`), Pay As You Go via GCP, or Gemini Enterprise.
3. **Pick your daily model:** Leave **Gemini 4 Neon** on `Medium` or `High` for 99% of daily work (do not leave thinking on `Extra` for routine edits). Use **Gemini 4 Hydrogen** (`flash`) on Free plans or for fast parallel workers.
4. **Organize threads with "Group by Status":** Click **View Options** in the left sidebar and switch from *Group by Project* to **Group by Status** so running, waiting-for-approval, and most active conversations stay pinned at the top instead of buried under project folders.
5. **Connect day-one Marketplace plugins:** Open **Customizations** and connect your daily stack right away: Google Workspace (Gmail, Calendar, Drive, Docs) plus Linear, Figma, or Cloudflare.
6. **Keep long runs alive:** Enable **Keep computer awake** and **Run in background** under `Settings -> App` so `/swarm`, `/goal`, and scheduled Automations do not stall when your Mac idles.
7. **Permissions default:** Open `Settings` (`Cmd + ,`) -> `General -> Global Permissions` (or `Permissions -> This Computer` when Remote Agents are enabled) -> `Permission Preset` and set **`Auto`** (personal accounts only; not available on enterprise or Remote Agents). Avoid `Turbo` (turns off the terminal sandbox and opens your full filesystem).
8. **Localhost browser access:** Add `localhost` under `Settings -> Browser -> Browser Actuation Rules` so browser subagents can click and type on local dev servers without prompting per port.
9. **Migrate Claude Code in one prompt:** Run `/migrate-agent-settings` in chat (wraps MCPs, skills, commands, subagents, and global `CLAUDE.md` into one reversible plugin without editing `~/.claude/`). For enabled user-scope `~/.claude/plugins/`, run `agy plugin import claude`. Note: Antigravity does not natively read repo-level `CLAUDE.md` (mirror or rename to `AGENTS.md`), and migrated MCP plugins with `${VAR}` placeholders start disabled until you fill them in.
10. **Phone access:** Toggle `Settings -> Application -> Enable Remote Control`, open `antigravity.google.com` on your phone, and tap **Share -> Add to Home Screen**.

## Daily power habits (App & CLI)

- **Native Git Worktrees:** Click **New Worktree** in the composer when starting a parallel task so Antigravity spins up an isolated branch checkout without colliding with your main working tree.
- **`@` Mentions & `+` Add Context:** Type `@` to fuzzy-attach files, folders, **past conversations**, terminal sessions, rules, artifacts, and MCP tools (in CLI, `@<subagent>` messages a running subagent directly).
- **Mid-run feedback (`Alt + M`):** Type follow-up steering while an agent is still working. Messages queue by default (`queuedMessages`); press `Alt + M` to toggle send-immediately per message.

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
| `Cmd + L` / `C` (with selection) | `Cmd + L` quotes selections (responses, files, diffs, web, PDFs); `C` comments in App web/PDFs and CLI `/diff` |
| `Cmd + E` (terminal selection) | Launch `/btw` side question from terminal output |
| `Ctrl + M` / `Option + M` | Voice dictation (`F5` / `/record` in CLI) / mute mic in live Voice mode (`F6` in CLI) |
| `Alt + M` | Toggle queue vs send-immediately on mid-run messages |
