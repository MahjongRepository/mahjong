#!/usr/bin/env bash

set -euo pipefail

sudo chown vscode:vscode .venv
uv sync --group docs
uv run --no-sync prek install --prepare-hooks
