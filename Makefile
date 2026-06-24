.PHONY: install test run api docker-up docker-down validate

install:
	python -m venv .venv
	. .venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt

test:
	PYTHONPATH=src USE_MOCK_LLM=true pytest -q

validate:
	PYTHONPATH=src python scripts/validate_project.py

run:
	PYTHONPATH=src python -m pre_diag_sante.app "J’ai une douleur thoracique intense et je suis essoufflé."

api:
	PYTHONPATH=src uvicorn pre_diag_sante.api:app --host 0.0.0.0 --port 8000 --reload

docker-up:
	docker compose up -d --build

docker-down:
	docker compose down
