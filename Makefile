# Simplified sample Makefile. One shared virtualenv serves both backends.
PY ?= python3
BIN := .venv/bin

.PHONY: setup test dev-af-api dev-ci-api dev-af-web dev-ci-web dev-landing

setup:
	$(PY) -m venv .venv && $(BIN)/pip install -r requirements.txt

test:
	cd AgentForge/backend && ../../$(BIN)/pytest -q
	cd ClaimsIntel/backend && ../../$(BIN)/pytest -q
	$(BIN)/pytest -q scripts

dev-af-api:
	cd AgentForge/backend && ../../$(BIN)/python main.py
dev-ci-api:
	cd ClaimsIntel/backend && ../../$(BIN)/python main.py
dev-af-web:
	cd AgentForge/frontend && npm run dev
dev-ci-web:
	cd ClaimsIntel/frontend && npm run dev
dev-landing:
	cd landing && npm run dev
