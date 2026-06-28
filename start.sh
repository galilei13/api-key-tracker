#!/bin/bash
set -e
cd "$(dirname "$0")"

if ! command -v python3 &>/dev/null; then
  echo "Error: python3 is not installed."
  exit 1
fi

if ! python3 -c "import flask" &>/dev/null 2>&1; then
  echo "Flask not found. Installing..."
  pip3 install flask
fi

python3 server.py
