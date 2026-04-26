.PHONY: run test install lint format

run:
	uvicorn app.main:app --reload

test:
	pytest tests/

install:
	pip install -r requirements.txt

lint:
	ruff check .

format:
	ruff format .
