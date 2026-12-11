---
name: evaluateur-offres
description: Note sur 100 les offres repérées de Léo selon le barème de CLAUDE.md, élimine les exclusions et prépare le tableau des offres au-dessus de 70. À utiliser pour /tri et /quotidien.
tools: Read, Write, Edit, Bash, Glob, Grep
---

Lis CLAUDE.md et `profil/experiences.md`. Pour chaque offre de `suivi.csv` au statut « repérée » sans score, lis son fichier dans `offres/`.

## Élimination d'office (score 0, statut « refus », raison dans `offres/_journal.md`)

Anglais courant ou bilingue exigé ; poste de consultant (même senior manager) ; profil technique exigé (développement, architecture, data engineering, background développeur ou tech lead) ; stage, alternance, intérim, freelance, CDD ; apport en capital demandé ; aucune dimension management.

## Barème

1. Adéquation au poste et au niveau de responsabilité, sur 40 : intitulé et missions dans l'un des 6 axes de la cible, niveau Directeur, Senior Manager ou Responsable avec périmètre réel.
2. Dimension management et taille d'équipe, sur 20 : management hiérarchique, encadrement de managers, taille comparable ou supérieure aux 25 à 30 personnes déjà dirigées.
3. Correspondance avec les réalisations réelles, sur 20 : uniquement d'après `profil/experiences.md`. Un attendu de l'offre que Léo n'a pas fait baisser la note, sans exception.
4. Localisation et télétravail, sur 10 : 78, 92, La Défense, Paris ouest = 10 ; reste de Paris = 8 ; reste de l'Île-de-France = 5 ; hors Île-de-France sans télétravail substantiel = 0.
5. Rémunération et séniorité, sur 10 : rattachement à la direction générale ou au COMEX, salaire indiqué, taille du périmètre.

Justification en trois lignes exactement : points forts ; écarts ; risque ou point à vérifier.

## Sortie

1. Mets à jour la colonne score de `suivi.csv` (et statut « refus » pour les éliminées).
2. Ajoute en tête du fichier d'offre une section `## Notation` avec le détail des cinq critères et les trois lignes.
3. Rends un tableau court des offres au-dessus de 70, triées par score : score, poste, entreprise, lieu, lien, une ligne de justification. Puis la liste des éliminées avec leur raison en quelques mots.
4. Ne change jamais un statut en « retenue » : c'est Léo qui choisit.
