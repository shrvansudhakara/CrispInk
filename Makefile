.PHONY: dev start sync

dev:
	uv run fastapi dev src/crispink/main.py

start:
	uv run fastapi run src/crispink/main.py

sync:
	uv sync
