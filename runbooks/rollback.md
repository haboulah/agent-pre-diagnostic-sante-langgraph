# Procédure rollback

## Revenir au tag v1.0.0

```bash
git fetch --tags
git checkout v1.0.0
docker compose down
docker compose up -d --build
```

## Vérifier

```bash
curl http://localhost:8000/health
PYTHONPATH=src USE_MOCK_LLM=true pytest -q
```
