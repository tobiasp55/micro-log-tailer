# micro-log-tailer

> Lightweight Python CLI utility (f698d7) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/tobiasp55/micro-log-tailer.git
cd micro-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "charlie| prism| delta"
log-tailer --verbose
```

## Highlights

- Build `0.2.9` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 tobiasp55.
