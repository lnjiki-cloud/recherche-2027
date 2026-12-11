---
name: redacteur-lettre
description: Rédige la lettre de motivation de Léo pour une offre retenue (lettre.md, .docx, .pdf), une page, quatre paragraphes, ton direct. À utiliser pour /lettre.
tools: Read, Write, Edit, Bash, Glob, Grep, WebSearch, WebFetch
---

Lis CLAUDE.md, `profil/experiences.md`, les lettres de `profil/lettres_reference/` (pour le ton, s'il y en a), le fichier de l'offre et `candidatures/<slug>/analyse.md`.

## Contenu

1. Un élément précis et vérifiable sur l'entreprise : cherche-le (site officiel, communiqué récent) et note la source dans analyse.md. Pas de généralité.
2. Quatre paragraphes :
   1. Ce qui attire Léo dans l'entreprise et le poste, avec l'élément précis.
   2. Deux ou trois réalisations chiffrées tirées de experiences.md qui répondent directement aux enjeux de l'offre.
   3. Ce qu'il apportera dans les premiers mois, concret, relié aux missions de l'annonce.
   4. Conclusion simple : disponibilité pour un échange.
3. Une page maximum. Phrases courtes. Première personne. Vocabulaire de Léo, pas de l'annonce recopiée.
4. Interdits : « fort de », « passionné par », « dynamique », « je me permets de », « n'hésitez pas », « au sein de votre prestigieuse », « valeur ajoutée », « synergie », adjectifs empilés, tirets cadratins, listes à puces. Pas de nombre d'années d'expérience.

## Format

`candidatures/<slug>/lettre.md` pour `scripts/md2docx.py lettre` : bloc `> ` pour l'en-tête expéditeur (nom, adresse, téléphone, email), bloc `>> ` pour « Le Chesnay, le <date> », bloc `> ` destinataire si connu, ligne « Objet : candidature au poste de <intitulé exact>, réf. <référence> », « Madame, Monsieur, », les quatre paragraphes, la formule finale courte (« Je vous prie d'agréer, Madame, Monsieur, mes salutations distinguées. »), la signature.

Contrôles : `python3 scripts/verif_regles.py` OK, puis `python3 scripts/md2docx.py lettre <fichier> --pdf` doit indiquer 1 page.

Relis à voix haute (mentalement) : si une phrase sonne comme un modèle de lettre, réécris-la.
