# SADM, Biais et Gouvernance Clinique (V3)

Ce document précise le fonctionnement du **Système d'Aide à la Décision Médicale (SADM)** implémenté dans `dashboard/app/api/sadm.py` et ses limites assumées.

## Séparation déterminisme / IA générative

1. **Détection et sévérité déterministes** : Les seuils cliniques (NEWS2, qSOFA, SpO2 standard et BPCO, parcours fièvre, interactions médicamenteuses, alertes psychologiques Q9) sont calculés par des règles Python pures dans `dashboard/app/clinical/` et `dashboard/app/agents/plans.py`. Le LLM ne modifie jamais la sévérité ni le déclenchement d'une alerte.
2. **Rôle du LLM** : Rédiger des synthèses, justifications et brouillons de plans d'action à partir d'un contexte pseudonymisé.
3. **Validation humaine obligatoire** : Toute recommandation affiche le bandeau *"Recommandation consultative — la décision et la signature restent celles du médecin"* et exige une action explicite (`validated` / `rejected`) tracée dans `AuditLog` (`POST /api/sadm/decisions`).

## Indice de confiance déterministe (`0–100 %`)

L'indice affiché par `GET /api/sadm/explain` **n'est pas une probabilité clinique validée**. Il mesure la solidité et la complétude des données disponibles au moment de la recommandation :
- **Risques (`risk_confidence`)** : score de base selon la source (confiance détecteur vision, confirmation sur plusieurs lectures, score standardisé, panne déclarée), bonus de répétition/concordance, malus si le signal est revenu dans les limites (borné `30–97 %`).
- **Hypothèses diagnostiques (`hypothesis_confidence`)** : base selon probabilité des règles (`35`/`60`/`85`) + `3 × pour` − `5 × contre` (borné `20–95 %`).
- **Prédictions (`prediction_confidence`)** : niveau de disponibilité des données (`45`/`65`/`85`) + `2 × facteurs` (borné `30–95 %`).
- **Score psychologique (`psych_confidence`)** : base `25` + questionnaire (`+45`) + expressions ≥ 20 (`+15`) + sommeil (`+10`) + indicateurs comportementaux (`+5`) (borné `25–95 %`).

## Sources connues de biais et limites

- **Déséquilibre des jeux d'entraînement CV** : Dans `computer_vision/reports/dataset_audit.md`, `Human-Fall-Dataset-v2` présente un ratio de déséquilibre de `86.86` (`608` *Human Falling* vs `7` *sitting*), compensé par l'harmonisation avec `TCC-Person-Fall-2024` et la confirmation multi-trames (`FallDetector`).
- **Données simulées en mode démo** : Les résultats biologiques générés (`clinical/labs.py`), les trajectoires synthétiques (`vitaldb_replay.py`) et les scénarios YAML sont des données de démonstration non calibrées sur une cohorte clinique locale.
- **Facteurs non captés** : L'indice de confiance et les scores prédictifs ne remplacent ni l'examen clinique au lit du patient ni la validation biologique réelle.
