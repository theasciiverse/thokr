# Changes from upstream

This is the Asciiverse packaging of [thokr](https://github.com/jrnxf/thokr)
by Colby Thomas (jrnxf) and contributors (MIT, `LICENSE.md`), a typing test
for the terminal in Rust and Ratatui. Upstream is the `upstream` remote;
this build is upstream's `main` at `62cdd03` (2026-11-02), whose code is
release 0.7.0 (the two commits after it touch only the README and
Dependabot). The `asciiverse` branch carries the changes below.

## Code

- **The results log in the state folder.** `log.csv` went to the config
  folder; it is a record of play, not a setting. It now goes to
  `$XDG_STATE_HOME/thokr`, else `~/.local/state/thokr` (Application
  Support/thokr on macOS, `%LOCALAPPDATA%\thokr` on Windows). A player whose
  log is already in the config folder keeps adding to it there
  (`src/history.rs`, README).
- **Session log.** `RUST_LOG=debug thokr 2>thokr.log` records every key as
  it arrives, a new or restarted test, the end of a test with its results,
  and the state about twice a second, through `log` and `env_logger`. Off
  unless `RUST_LOG` is set. The log's wake-ups never count as the timed
  test's ticks, so a timed test runs exactly as long with the log on
  (`src/main.rs`).

## Packaging

- `.github/workflows/asciiverse-release.yml`: av archives for Linux
  (static musl, x86-64 and ARM64), macOS (Intel and Apple silicon) and
  Windows (x86-64 and ARM64), plus SHA256SUMS.
- Upstream's workflows (`build.yml`, `release.yml`) and `dependabot.yml`
  are removed on this branch: the release job fires on any `v*` tag, ours
  included, and this repository only packages.
- `asciiverse/record-preview.sh` and `asciiverse/drive.py`: the catalog
  preview, two default tests typed by a script at a human pace, each with
  its results chart.
