#!/usr/bin/env bash

set -euo pipefail

sudo chown vscode:vscode .venv
uv sync
uv run prek install --prepare-hooks
