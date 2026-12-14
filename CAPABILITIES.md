# Capabilities

Decisions behind this list are in `ADR.md`. Every settings file is listed in `CONFIGURATION.md`.

## Now

- **Notes cutover.** Applied on 2026-11-12. The Obsidian vault is the record. On 2026-11-13 properties were removed from 623 notes: topics are inline tags, and no tool writes a properties block.
- **Launcher.** `eww` prints the map of every `eww-<verb>` program it finds and runs them. Aliases are symlinks.
- **Private files from the vault.** `~/.config/eww/vault` lists one vault per line. The first is the primary and supplies private home files from `configs/stable/home/`, ahead of legacy `_meta/eww/home/` and repo defaults. Every listed vault can supply instruction additions from `configs/stable/instructions/`, with `_meta/eww/` as a fallback. Skill additions come from `configs/stable/skills/`, with `_meta/eww/skills/` as a fallback.
- **[exe.dev setup](EXE_DEV.md).** A Shelley prompt for full eww setup, Pi, and a persistent personal Rex server. Includes iPhone access over SSH. Not yet tested on a VM.
- **Shared settings.** In zsh, `repos` changes to `~/Developer` unless an alias already exists. zsh settings, the starship prompt, the nvim config, Ghostty settings, and a global git ignore file are in `home/`.
- **Skills.** Own skills live in `skills/`. Alloy is a manually invoked conversational skill for exploring research ideas through analogy. Field use is unverified. Third-party skills are pinned in `skills.lock`.
- **`eww install`.** Links `home/` files and programs, deploys own and pinned third-party skills to Claude and Pi, builds instructions from the base plus local suffix files, installs the leak-check hook where a denylist exists. Existing files are backed up, never deleted.
- **`eww update`, `eww doctor`, `setup.sh`.** `eww doctor` also reports when the published repo has newer commits. Nothing pulls on a schedule.
- **`eww h` (alias `eww w`).** Opens a herdr workspace for a repo, a vault project, or the vault: agent on the left, `eww context` on the right. Bare `eww h` opens the repo around the current folder, or shows a picker. `eww h stop` stops the herdr server.
- **`eww context`.** Lists what an agent session in a folder loads, with token estimates.
- **Leak-check commit hook.** gitleaks plus a private denylist. Fails closed.
- **Pi path guard.** `eww install` links a Pi extension that blocks writes to credential stores and known outbound network commands. `eww doctor` fails when Pi is installed without it.
- **Theme generator.** `make themes` writes every house-style export from `skills/house-style/tokens/tokens.json`: CSS, chart styles, Swift, Streamlit, Ghostty themes, the nvim color scheme, and the palette of the Hood plugin for Obsidian. `make test` fails when an export is out of date.
- **Hood plugin for Obsidian.** Kept in `obsidian/plugins/hood/`. `eww install` copies it into the vault on machines that name one. Hood settings offer theme-default, iA Writer blue, purple, and custom accents without changing the vault’s appearance settings.
- **Obsidian starting settings.** `make obsidian-snapshot` copies the vault's settings into `obsidian/defaults/`. `eww install` copies them, and the Atom theme, into a vault only where a file is missing.

Tested with `make test` (146 checks in a temporary home folder, with herdr replaced by a stand-in, plus the export check and 135 tests for the generator, the snapshot, `eww daily`, `eww define`, `eww course`, `eww chat`, and `eww weekly`), `make lint`, and a trial install into a temporary home using the real vault. Installed for real on one Mac on 2026-11-12; `eww doctor` passes there, and `eww h`, the numbered picker, and the map colors work in real use. Not yet tested: Ubuntu, `setup.sh` end to end, the `fzf` picker. `tests/hood-workspace.html` compares representative editor, tab, sidebar, and toolbar styles with and without Atom. Open it in Chromium with `?base=` pointing to Obsidian's bundled `app.css`. It also checks accent persistence with a stand-in for plugin storage. Live Obsidian, pop-out windows, and mobile rendering remain unverified.

## In flight

2. **Repo, setup script, launcher.** Built, published, and installed on two Macs. The old tool repos were archived locally on 2026-11-13, and the old tool was uninstalled. Remaining: the fresh VPS test.
3. **Design tokens.** The generator, the Ghostty themes, the Hood palette, and an nvim color scheme are done. Remaining: one day of real use.
4. **`eww daily`.** Built and tested, with a dry run on the real vault. It adds three passages from `collections/` to the day-note that Obsidian's Daily notes setting names, uses no LLM, and keeps no state outside the vault. The first real write was on 2026-11-13. It is run by hand, with no schedule, by choice. It reads only the folders named in the vault note `configs/stable/daily/folders.md`, or a default list when that note is missing (ADR 21). Remaining: one day of use.
5. **`eww define`.** Built and tested, with a dry run against the real agent. One headless call with no tools writes a definition note: a mechanism line, a plain definition, one Mermaid diagram, and two notes on practice. The reply is checked before it is written. `eww daily` may resurface these definitions. The first real note was written on 2026-11-13, and its diagram renders in Obsidian. Remaining: one day of use.
6. **`eww weekly`.** Built and tested, with a dry run on 11 live sources. The program fetches the sources listed in the vault note `configs/stable/weekly/sources.md`. Two headless calls with no tools: one picks up to five concepts and cites items by number, one explains each from the fetched articles (what it is, the problem it solves, why it is being discussed, its mechanism). The note goes to `inbox/`. The first real note was written on 2026-11-13. It is run by hand, with no schedule, by choice. Remaining: a day of use, and a second week to test what counts as new.
7. **Lab.** Moved out of eww on 2026-11-23 (ADR 23). It continues as a separate project. Nothing remains here.
8. **`eww course`.** Built and tested on 2026-11-16, with a dry run against the real agent (ADR 20). One headless call with no tools writes a lesson note to `collections/lesson/`: eight headed parts, one Mermaid diagram, and a question with its answer. It extends the definition note for the term when one exists. The reply is checked for shape, not for facts, and the note says no sources were checked. Remaining: the first real note, a check that it renders in Obsidian, and one day of use.
9. **`eww chat`.** Built and tested on 2026-11-16 (ADR 22). `eww chat TOPIC` starts an agent session on a note from `collections/lesson` or `collections/definition`, with a teaching instruction. Since 2026-11-23 the session has file tools, skills, and MCP servers, in manual permission mode with web fetch allowed and Bash and Workflow blocked (ADR 24). With no topic, or no match, it shows a picker of every topic. The list and one opening turn were checked against the real vault and agent. Remaining: a session that saves to the vault and calls an MCP server, the `fzf` picker in real use, and one day of use.

## Next

10. **Lab skill and `eww lab` command.** Dropped on 2026-11-23. See ADR 23.

## To verify before relying on it

- Obsidian Sync carries CSS snippets and plugin settings.
- Obsidian Sync can sign in on a pull-only machine without any other personal account.
- Where Pi reads instructions and skills.

## Done means

One day of real use with no interface change.
