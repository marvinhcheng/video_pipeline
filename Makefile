# All targets are offline and free. None needs credentials.
PY ?= python3
VENV ?= .venv
BIN := $(VENV)/bin

.PHONY: setup check test demo secrets clean

setup:            ## create venv, install dev deps, install git hooks
	$(PY) -m venv $(VENV)
	$(BIN)/pip install -q -e '.[dev]'
	$(BIN)/pre-commit install

check:            ## verify ffmpeg/ffprobe and fonts are usable
	$(BIN)/vidpipe check

test:             ## run the test suite (T01, T02 and unit tests)
	$(BIN)/pytest

demo:             ## validate the fixture, render it offline, print the summary
	$(BIN)/vidpipe validate examples/demo-001.json
	$(BIN)/vidpipe render examples/demo-001.json

secrets:          ## scan the whole repo for secrets
	$(BIN)/pre-commit run detect-secrets --all-files

clean:            ## delete generated runs (keeps source)
	rm -rf runs/
