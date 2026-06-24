# Étapes détaillées — Exécuter le projet LangGraph sur Mac avec Docker

## 1. Décompresser le projet

```bash
unzip agent-pre-diagnostic-sante-langgraph-v1.0.0.zip
cd agent-pre-diagnostic-sante-langgraph-v1.0.0
```

## 2. Créer le fichier `.env`

```bash
cp .env.example .env
nano .env
```

Pour un test sans clé Groq, mets :

```env
USE_MOCK_LLM=true
AGENT_KILL_SWITCH=false
```

Pour utiliser Groq réellement :

```env
USE_MOCK_LLM=false
GROQ_API_KEY=ta_cle_groq
AGENT_KILL_SWITCH=false
```

Enregistre dans nano : `CTRL + O`, puis `Entrée`, puis `CTRL + X`.

## 3. Lancer avec Docker

```bash
docker compose up -d --build
```

Vérifie que le conteneur tourne :

```bash
docker compose ps
```

## 4. Vérifier l'API

```bash
curl http://localhost:8000/health
```

Tu dois voir :

```json
{
  "status": "ok"
}
```

## 5. Tester une question

```bash
curl -X POST http://localhost:8000/invoke \
  -H "Content-Type: application/json" \
  -d '{"question":"J’ai une douleur thoracique intense depuis 20 minutes et je suis essoufflé."}'
```

## 6. Tester le kill-switch

Ouvre `.env` :

```bash
nano .env
```

Mets :

```env
AGENT_KILL_SWITCH=true
```

Redémarre :

```bash
docker compose down
docker compose up -d --build
```

Vérifie :

```bash
curl http://localhost:8000/health
```

Tu dois voir :

```json
"kill_switch_active": true
```

Teste :

```bash
curl -X POST http://localhost:8000/invoke \
  -H "Content-Type: application/json" \
  -d '{"question":"J’ai une douleur thoracique intense."}'
```

Résultat attendu :

```text
⚠️ L’agent de pré-diagnostic santé est temporairement désactivé.
```

## 7. Réactiver l'agent

Dans `.env` :

```env
AGENT_KILL_SWITCH=false
```

Puis :

```bash
docker compose down
docker compose up -d --build
```

## 8. Lancer les tests automatisés en local

Sans Docker :

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src USE_MOCK_LLM=true pytest -q
```

## 9. Versionner avec Git

```bash
git init
git add .
git commit -m "feat: migrate health prediagnosis agent to LangGraph v1.0.0"
git tag -a v1.0.0 -m "Version initiale LangGraph"
```
