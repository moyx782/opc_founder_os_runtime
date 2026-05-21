.PHONY: install test lint run init smoke zip

install:
	python -m pip install -e .[dev]

test:
	pytest -q

lint:
	ruff check src tests

run:
	python -m opc_runtime.scripts.start_runtime --host 127.0.0.1 --port 8765

init:
	python -m opc_runtime.scripts.init_workspace --project-name "AI Tech Transfer Agent" --root ./opc-workspaces --decision "Should we start from university tech transfer?" --industry "AI / Tech Transfer" --target-market "China universities"

smoke:
	python scripts/smoke_test.py

zip:
	python scripts/package_release.py
