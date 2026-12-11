---
description: Note les offres repérées sur 100 et présente celles au-dessus de 70
---
Utilise le sous-agent evaluateur-offres sur toutes les offres au statut « repérée » sans score de `suivi.csv`. $ARGUMENTS

Présente le tableau court des offres au-dessus de 70 (score, poste, entreprise, lieu, lien cliquable, une ligne), puis les éliminées en une ligne chacune.

Puis arrête-toi et demande à Léo lesquelles traiter. Quand il répond, passe ces offres au statut « retenue » dans suivi.csv, crée `candidatures/AAAA-MM-JJ_entreprise_poste/` et une première `analyse.md` (score détaillé, adéquation, écarts, points de vigilance).
