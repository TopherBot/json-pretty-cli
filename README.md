# json-pretty-cli

A minimal Python CLI that:

1. **Validates** a JSON file (or stdin).
2. **Reports** syntax errors with precise line/column information.
3. **Pretty‑prints** the JSON to stdout when valid.

## Installation
```bash
pip install json-pretty-cli
```
Or, clone the repository and run the script directly:
```bash
git clone https://github.com/youruser/json-pretty-cli.git
cd json-pretty-cli
python3 -m pip install -r requirements.txt  # (no external deps needed)
```

## Usage
```bash
# Pretty‑print a file
python3 json_pretty.py data.json

# Use as a filter (read from stdin, write to stdout)
cat data.json | python3 json_pretty.py
```

The tool exits with status **0** on success and **1** on failure.

## Why?
- **Idempotent**: Running the command multiple times on a valid file yields the same formatted output.
- **Clear naming**: `json_pretty.py` directly describes its purpose.
- **Proactive error detection**: Syntax errors are caught early and reported with line/column numbers.

## License
MIT – see the LICENSE file in the repository.
