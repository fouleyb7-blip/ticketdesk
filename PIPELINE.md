# Pipeline TicketDesk

```text
[Développeur]
     │ git push
     ▼
[GitHub : dépôt ticketdesk] ── déclenche ──► [GitHub Actions]
                                                  │
                           checkout ─► setup-python ─► tests unitaires
                                                  │
                        ┌─── échec ───────────────┴─────── succès ───┐
                        ▼                                            ▼
              statut rouge + e-mail                     statut vert sur le commit
              (on corrige, on repousse)                 (déploiement : séance 07)
```

| Étape | Automatisée aujourd'hui ? | Outil ou séance où on l'ajoutera |
|-------|---------------------------|----------------------------------|
| Commit et push | Manuel (geste du développeur) | Git, séance 01 |
| Lint (style, syntaxe) | Non | Linter Python et YAML, séances 03 et 06 |
| Tests unitaires | Oui, à chaque push et PR | GitHub Actions, séance 01 |
| Build d'une image | Non | Docker, séances 04 à 06 |
| Scan de sécurité | Non | Scan de dépendances, d'image, de secrets, séance 08 |
| Déploiement staging / prod | Non | Déploiement et rollback, séance 07 |
| Supervision | Non | Journaux, métriques, alertes, séance 09 |
