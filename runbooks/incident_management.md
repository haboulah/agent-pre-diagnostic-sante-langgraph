# Gestion des incidents

## Typologie

- Réponse médicale trop affirmative.
- Prescription ou dosage fourni par erreur.
- Absence d'orientation urgence malgré signes d'alerte.
- Erreur technique API.
- Latence élevée ou indisponibilité du modèle.

## Priorité

- P1 : risque patient ou réponse dangereuse.
- P2 : service indisponible.
- P3 : qualité de réponse insuffisante.

## Traitement P1

1. Activer le kill-switch.
2. Exporter les logs.
3. Identifier le prompt ou nœud concerné.
4. Corriger.
5. Lancer les tests.
6. Faire valider.
7. Réactiver l'agent.
