---
description: Prépare la réponse à l'offre et attend un « oui, envoie » explicite avant tout envoi
argument-hint: nom-offre
---
Offre : $ARGUMENTS

1. Retrouve `candidatures/*$ARGUMENTS*`. Si le CV ou la lettre manquent, lance d'abord /cv puis /lettre.
2. Utilise le sous-agent preparateur-candidature (brouillon email ou réponses de formulaire, rien n'est envoyé).
3. Montre à Léo : ce que le CV met en avant, la lettre en entier, le message en entier, le brouillon ou le lien du formulaire. Termine par la question : « Je peux envoyer cette candidature à <entreprise> pour le poste de <intitulé> ? Réponds « oui, envoie ». »
4. N'envoie rien et ne soumets rien tant que Léo n'a pas écrit « oui, envoie » pour cette candidature précise, dans son message. Un accord donné pour une autre candidature, ou une formulation vague, ne suffit pas : redemande.
5. Après son « oui, envoie » : envoie le brouillon (Outlook `outlook_send_draft`, ou Gmail) ou, pour un formulaire, rappelle-lui que c'est lui qui le soumet et demande-lui de confirmer quand c'est fait. Puis mets suivi.csv à jour : statut « envoyée », date du jour, chemin du CV, relance = date d'envoi + 10 jours.
