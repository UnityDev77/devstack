# Maintaining Devstack

Use Python 3.10+ with UTF-8 enabled. Run commands from the repository root.

1. Edit the matching entries in `catalog/catalog` (intent and acceptance check), `catalog/specialists` (ordered procedure) and `examples.txt` (example request). Keep names and order aligned. Department guidance lives in `catalog/playbooks`.
2. Edit `signals.txt` for routing hints. Keep realistic test prompts separate from training examples. Document misses as well as successes.
3. Add a positive and a negative check. Run `python3 verify.py`, then review changes to `GUIDE.md`. A change in catalog size also requires updating the expected counts and benchmark assertions.
4. Include reproduction steps, expected behavior, actual evidence and limitations in your pull request. Use synthetic data and avoid machine-specific paths.

The build regenerates managed skill files, reference pages, the guide and runner data. Keep custom changes in the sources. The generated ChatGPT ZIP belongs in a release. Keep test reports, local state and secrets out of commits.

## Publishing releases

Set the GitHub release title to exactly `DEVSTACK` for every update. Keep the version in the Git tag and download filenames. Describe changes in the release notes. When using the GitHub CLI, pass `--title DEVSTACK`. Verify the published heading before announcing the release.
