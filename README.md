# Devstack

[![Devstack checks](https://github.com/UnityDev77/devstack/actions/workflows/checks.yml/badge.svg)](https://github.com/UnityDev77/devstack/actions/workflows/checks.yml) · [Downloads](https://github.com/UnityDev77/devstack/releases) · [Setup](START.md) · [342 workflows](GUIDE.md) · [MIT](LICENSE)

Give your coding assistant a repeatable way to investigate a bug, review a change or test a release. Each workflow starts with a concrete task and tells you what evidence to look for.

## Try one workflow

Open [Testing](GUIDE.md#testing) and find `/flake`. With Devstack enabled, try this prompt.

> Use Devstack /flake. My checkout test passes alone but fails after the discount test. Suggest the smallest experiment that separates leaked state from a timing problem. Tell me what to record.

A useful first experiment runs the tests in both orders with the same seed and a fresh fixture for each run. Record the order, seed and first failing assertion. If only one order fails, inspect what the first test leaves behind.

## Choose your setup

Get the **v1.5.1 multi-AI ZIP** from [Releases](https://github.com/UnityDev77/devstack/releases) and extract it once. Open the folder containing `START.md`.

| Where you work | First step |
|---|---|
| ChatGPT or Claude with skill uploads | Upload the matching inner ZIP intact. Enable Devstack and paste the prompt above. |
| Any chat that accepts text | Paste the relevant section of `chat/Testing.md` before the prompt. No installation required. |
| Claude Code, Cursor, Copilot, Gemini CLI, OpenCode or Codex | Choose one [project installer](START.md#coding-assistants). Preview the destination with `--preview`. |
| Terminal or individual Codex skills | Follow the source build below. |

The portable package provides **one entry with 342 shortcuts**. The source build also generates individual Codex skills such as `$devstack-debug`. Choose one setup per project to avoid duplicates.

## Build from source

From the repository root, use Python 3.10 or newer. On Windows substitute `py -3` for `python3` and enable UTF-8 mode if needed.

```sh
python3 build.py
python3 check.py
python3 devstack.py "tests fail randomly"
python3 devstack.py /flake
python3 scripts/run.py inspect python devstack.py
```

The search should suggest `/flake`. Inspection reports observations and the next check. Only inspect files you are authorized to read. Keep credentials and private material out of reports.

Run `python3 export.py` to generate `dist/devstack-1.5.1-multi-ai.zip`. Extract it before running the installer. The source checkout and the extracted package have different layouts.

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

Run `python3 verify.py` to rebuild twice, check routing and test the extracted ChatGPT bundle in a temporary directory. Run `python3 audit.py` for a separate retrieval report. Tests cover package integrity and selected behaviors. The 342 boundary checks are instructions, not 342 independently proven AI workflows. Private project files and test transcripts are not published. For v1.5.1, 36 distinct specialist-related project boundaries were exercised privately: 15 targeted observations and 21 partial or substituted checks. The remaining 306 have no behavioral test in this evaluation. None of this constitutes a full independent end-to-end AI efficacy evaluation.

Run `python3 test_exports.py` to check all six installer targets, repeat installs and the chat catalog offline.

[Contribute](CONTRIBUTING.md) · [Release notes](CHANGELOG.md)

## License

Released under the [MIT License](LICENSE).
