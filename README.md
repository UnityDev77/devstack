# Devstack

**342 developer workflows · 24 departments · Python 3.10+**

Find a workflow for a development task, inspect a file for relevant evidence, or keep a record of what passed and what still needs work. Devstack runs locally with the Python standard library. The same catalog builds a project-scoped Codex skill collection and one ChatGPT skill with 342 shortcuts.

[Browse all 342 commands](GUIDE.md) · [Contribute](CONTRIBUTING.md) · [Release notes](CHANGELOG.md)

## Other AI assistants

Run `python3 export.py` to build `dist/devstack-1.5.0-multi-ai.zip`. Extract it separately and open [START.md](START.md). It includes project installers for Claude Code, Cursor, GitHub Copilot, Gemini CLI, OpenCode and Codex, a local Claude plugin, a ChatGPT import ZIP and 24 standalone guides for assistants that accept Markdown. Use one installer per project.

Run `python3 test_exports.py` for file layout, command consistency, CLI and safe reinstall checks. The tests do not contact AI providers.

## Try it in a minute

From the repository root, use Python 3.10 or newer. On Windows substitute `py -3` for `python3` and enable UTF-8 mode if needed.

```sh
python3 build.py
python3 check.py
python3 devstack.py "tests fail randomly"
python3 devstack.py /flake
python3 scripts/run.py inspect python devstack.py
```

The search should suggest `/flake`. Inspection reports observations and the next check. Only inspect files you are authorized to read. Keep credentials and private material out of reports.

## Pick your environment

| Environment | Setup | First request |
|---|---|---|
| Codex | Run the build, then open this repository as the project. The generated skills live in `.agents/skills/`. | `$devstack-debug Find out why saving fails on the second attempt.` |
| ChatGPT with skill uploads | Build locally or use the ChatGPT ZIP from a release. In [Skills](https://chatgpt.com/skills), select Add and upload `dist/devstack-1.5.0-chatgpt.zip` intact. | Select Devstack and ask `/debug Find out why saving fails on the second attempt.` |
| Terminal | Build locally, then use the command finder or runner. | `python3 scripts/run.py show debug` |

The ChatGPT build exposes a single entry called **devstack**. Slash names are prompts interpreted by that entry. In text-only sessions, provide the relevant files or observations. Local Python execution and tool availability depend on the host.

## Track a repair

```sh
python3 devstack.py --chain "/debug then /fix then /verify-fix"
python3 scripts/run.py start debug fix verify-fix
python3 scripts/run.py blocked "Waiting for the failing sample"
python3 scripts/run.py status
```

After observing evidence, use `python3 scripts/run.py verified "your actual observation"` to advance one step. Progress is written to `devstack-progress.json`. Use a separate `--state` path for each project. The runner records your verdict. It does not run your application or automatically prove a fix.

## Explore by goal

| Goal | Suggested commands |
|---|---|
| Start a project | `/plan` → `/architect` → `/build` → `/test` |
| Improve a screen | `/visual-audit` → `/responsive` → `/accessibility` |
| Tune a game | `/game-feel` → `/playtest` → `/balance` |
| Evaluate an AI feature | `/model-selector` → `/ai-evaluation` → `/ai-debug` |
| Check a release | `/review` → `/smoke-test` → `/ship` |

## What the checks cover

Run `python3 verify.py` to rebuild twice, check routing and test the extracted ChatGPT bundle in a temporary directory. Run `python3 audit.py` for a separate retrieval report. Tests cover package integrity and selected behaviors. They do not establish expert performance on every project or confirm account-wide installation.

## License

Released under the [MIT License](LICENSE).
