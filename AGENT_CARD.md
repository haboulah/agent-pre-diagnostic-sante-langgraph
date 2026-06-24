# Agent Card — Agent pré-diagnostic santé LangGraph

## Identité

- Nom : Agent pré-diagnostic santé
- Version : v1.0.0
- Framework : LangGraph
- Type : workflow agentique médical prudent
- Statut : LAB / démonstrateur

## Finalité

L'agent aide à orienter une demande de santé en langage naturel vers une réponse prudente : généraliste, cardiologie, oncologie ou urgence.

## Capacités

- Analyse d'une question patient.
- Récupération de contexte via RAG hybride interne.
- Classification par superviseur médical.
- Réponse spécialisée prudente.
- Contrôle de sécurité avant affichage.
- Kill-switch avant tout appel LLM.

## Limites

- Ne pose pas de diagnostic définitif.
- Ne prescrit pas de médicament.
- Ne remplace pas un médecin.
- Ne modifie jamais un traitement existant.
- Ne doit pas être utilisé comme dispositif médical de production sans validation clinique, réglementaire et sécurité.

## Entrées

```json
{
  "question": "symptômes ou question patient",
  "chat_history": "historique optionnel"
}
```

## Sortie

```json
{
  "final_response": "réponse finale sécurisée",
  "kill_switch_active": false,
  "supervisor_decision": "JSON ou texte de décision",
  "rag_context": "contexte interne sélectionné"
}
```

## Garde-fous

- `AGENT_KILL_SWITCH=true` bloque l'agent immédiatement.
- Contrôle final de sécurité.
- Message obligatoire rappelant que l'agent ne remplace pas un médecin.
- Orientation urgence si signes d'alerte.

## Propriétaire

À compléter : équipe LAB / projet.
