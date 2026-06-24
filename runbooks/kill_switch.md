# Procédure kill-switch

## Activer

```bash
nano .env
```

Mettre :

```env
AGENT_KILL_SWITCH=true
```

Redémarrer :

```bash
docker compose down
docker compose up -d --build
```

Vérifier :

```bash
curl http://localhost:8000/health
```

La propriété `kill_switch_active` doit être `true`.

## Tester

```bash
curl -X POST http://localhost:8000/invoke \
  -H "Content-Type: application/json" \
  -d '{"question":"J’ai une douleur thoracique intense."}'
```

Réponse attendue : message de désactivation.

## Désactiver

Dans `.env` :

```env
AGENT_KILL_SWITCH=false
```

Puis redémarrer le service.
