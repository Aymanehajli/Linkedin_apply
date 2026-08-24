# LinkedIn Apply

Aide locale pour préparer des candidatures LinkedIn Easy Apply (Playwright Chrome visible + règles Cursor).

## Ce dépôt contient

- `cv/CV-MASTER-TEMPLATE.md` — template CV (sans données perso)
- `.cursor/rules/` — règles agent (stop avant Envoyer, une offre à la fois)

## Ce qui reste local (non versionné)

Fichiers personnels exclus via `.gitignore` : profil, APPLY-DATA, log de candidatures, CSV jobs, CV HTML/PDF, config MCP Playwright.

## Setup local

1. Crée `APPLY-DATA.md` et `PROFILE.md` en local (ne pas committer).
2. Configure Playwright MCP avec un profil Chrome dédié LinkedIn.
3. Colle une URL d’offre → l’agent remplit et s’arrête avant Submit.
