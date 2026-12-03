#!/bin/sh
set -eu

cd "$(dirname "$0")"

build_env=$(mktemp -d)
trap 'rm -rf -- "$build_env"' EXIT

python3 -m venv "$build_env"
"$build_env/bin/python" -m pip --disable-pip-version-check install --quiet build
"$build_env/bin/python" -m build --wheel --outdir dist
