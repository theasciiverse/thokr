# thokr (Asciiverse packaging)

Colby Thomas' (jrnxf) thokr (Rust, Ratatui, MIT), packaged for the
Asciiverse catalog (id `thokr`, kind `game`, genre `typing`). Not our code:
every change is listed in PATCHES.md.

- `upstream` is github.com/jrnxf/thokr (branch `main`); ours is branch
  `asciiverse`, `origin` github.com/theasciiverse/thokr.
- Release: tag `v<upstream version>-av.<n>` (first `v0.7.0-av.1`; add
  `+<upstream commit date>` when building code past a release) and push it
  by name; `.github/workflows/asciiverse-release.yml` builds Linux musl,
  macOS and Windows.
- Session log: `RUST_LOG=debug thokr 2>thokr.log`.
- Preview: `asciiverse/record-preview.sh target/release/thokr` (asciinema 3,
  tmux): drive.py reads the words off the screen and types them, two tests,
  about 37 s.
