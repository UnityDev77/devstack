# Devstack 1.5.1 • Choose your assistant

**Start in the folder containing `install.py`, `skill/` and `chat/`.** If you see `build.py` instead, you have the source. Run `python3 export.py` with Python 3.10+ and extract the multi-AI ZIP from `dist/`. On Windows use `py -3` in place of `python3`.

[Chat with a guide](#chat-assistants-with-file-support) · [Claude](#claude-chat) · [ChatGPT](#chatgpt) · [Coding assistants](#coding-assistants) · [All commands](GUIDE.md)

One entry named **devstack** routes 342 workflows. Use the normal chat box and name the workflow in your prompt. This package makes no network calls and contains no model or API key.

## Chat assistants with file support

Open **chat** and attach the Markdown file for your task. Try **Debugging.md** with this message.

> Use the attached Devstack guide. Apply /debug to this problem. Give two possible causes and one experiment that distinguishes them. My search shows results from the previous query when I type quickly.

Paste the error or a small, non-sensitive code sample too. For a mixed task attach more than one department. If attachments are unavailable, copy the relevant section from the file. This is context for that conversation. Loading a guide does not grant access to local files or permanent memory.

## Claude chat

If custom skills are enabled, upload **devstack-1.5.1-claude.zip** intact under Skills, enable Devstack and ask for a workflow. This ZIP includes a top-level skill folder. It is separate from the Claude Code plugin.

## ChatGPT

If your account supports skill uploads, select Add in Skills and upload the inner **devstack-1.5.1-chatgpt.zip** intact. Select Devstack and ask for a workflow. The outer multi-AI ZIP is for distribution only.

## Coding assistants

Extract this package and open Terminal in the extracted folder. Use Python 3.10+ and replace the quoted path with an existing project folder. Pick just one command for your assistant. Some tools discover multiple directories, so installing several in one project may cause duplicate entries.

| Assistant | Install in the chosen project | Destination |
|---|---|---|
| Claude Code | `python3 install.py claude "/path/to/project"` | `.claude/skills/devstack` |
| Cursor | `python3 install.py cursor "/path/to/project"` | `.cursor/skills/devstack` |
| GitHub Copilot | `python3 install.py copilot "/path/to/project"` | `.github/skills/devstack` |
| Gemini CLI | `python3 install.py gemini "/path/to/project"` | `.gemini/skills/devstack` |
| OpenCode | `python3 install.py opencode "/path/to/project"` | `.opencode/skills/devstack` |
| Codex | `python3 install.py codex "/path/to/project"` | `.agents/skills/devstack` |

Add `--preview` to check the destination first. Without Python, copy the supplied `skill/devstack` folder into the corresponding skills directory. Keep the scripts and references inside it. A different existing copy will not be overwritten. To uninstall, remove only the installed devstack folder after checking for your own edits.

Open a fresh project session. Ask “Use Devstack /review to check this change. Report issues only.” In Claude Code you can also use `/devstack` followed by your request. As an alternative to project installation, launch Claude Code from the target project with `claude --plugin-dir "/absolute/path/to/claude-plugin"`. The plugin form uses a namespaced skill.

## Smoke test

Run `python3 skill/devstack/scripts/run.py suggest tests fail randomly` from the extracted package. The leading suggestion should be flake. To check a live host, ask it to read the Devstack Testing reference and give the /flake acceptance check. It should mention reproducing the saved order and seed. A correct lookup alone does not demonstrate a completed debugging task.

## Troubleshooting

| Symptom | What to check |
|---|---|
| Missing skill folder | Extract the entire multi-AI ZIP. Keep `install.py` beside `skill/`. |
| Existing Devstack differs | Compare your installed folder with `skill/devstack`. Back up local edits before replacing anything. |
| No commands appear | Reopen the target project in a fresh session. Try “Use Devstack /debug” as ordinary text. If discovery fails, attach `chat/Debugging.md`. |
| Chat rejects the ZIP | Check the assistant name on the inner ZIP and whether your account allows skill uploads. You can always paste a guide section. |

## Boundaries

The Python runner inspects selected files and records progress. Use it from the installed skill folder. Use a separate writable --state path per task outside the skill folder. Always check the host's tool permissions. Do not paste credentials, send code to a provider without authorization, or mark an unrun check as passed.
