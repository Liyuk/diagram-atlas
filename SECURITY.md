# Security Policy

## Privacy & Redaction Model

- **Zero External CDNs**: `docs/index.html` is fully self-contained and makes zero third-party network requests.
- **No Private Links**: Automated integrity tests forbid private Feishu document URLs in public repository files.
- **Built-in Pipeline Redaction**: `pipeline/run_pipeline.py` automatically redacts emails, phone numbers, AWS/Alibaba AK keys, `sk-` API keys, GitHub PATs (`ghp_`/`github_pat_`), Bearer tokens, private key headers, and `password=`/`secret=` fields before rendering `DiagramIR` and SVG outputs.
- **Safe Command Execution**: `--sink cmd` executes via `shlex.split` with `shell=False`.

## Reporting a Vulnerability

Please report security issues privately by opening a GitHub Security Advisory on this repository rather than filing a public issue with exploit details.
