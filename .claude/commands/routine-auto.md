---
description: Routine automatique du matin (tâche planifiée) : recherche, tri, préparation complète des candidatures à 80 et plus, notification. N'envoie jamais rien.
---
Tu tournes sans personne devant l'écran. Personne ne répondra à une question : ne pose aucune question, décide selon CLAUDE.md et note tes doutes dans le résumé. $ARGUMENTS

## Règle absolue
Tu n'envoies aucun email, ne soumets aucun formulaire, n'envoies aucun brouillon. Tu prépares seulement. L'envoi n'a lieu que dans une session où Léo écrit lui-même « oui, envoie » pour une candidature précise.

## Étapes

1. Récupère l'état : `git pull` (le dépôt contient suivi.csv, offres/, candidatures/, .etat/).
2. Recherche : utilise le sous-agent chercheur-offres (Indeed, alertes Cadremploi et APEC dans Outlook et Gmail, recherche web).
3. Tri : utilise le sous-agent evaluateur-offres sur les offres « repérée » sans score, et sur les fiches dont le texte complet a pu être récupéré depuis la veille.
4. Sélection automatique : toute offre notée 80 ou plus passe au statut « retenue ». Maximum 3 par jour, les mieux notées ; les autres de 80 et plus restent « repérée » avec la mention « en file d'attente » et seront traitées le lendemain. Les offres entre 70 et 79 restent « repérée » : elles sont listées dans le résumé pour que Léo décide.
5. Pour chaque offre retenue, dans `candidatures/AAAA-MM-JJ_entreprise_poste/` :
   - analyse.md (notation détaillée, écarts, points de vigilance) ;
   - sous-agent redacteur-cv (cv.md, cv.docx, cv.pdf, score ATS, mots clés manquants) ;
   - sous-agent redacteur-lettre (lettre.md, lettre.docx, lettre.pdf) ;
   - sous-agent preparateur-candidature : message.md, et soit reponses_formulaire.md, soit, si l'annonce donne une adresse email, un brouillon Outlook (njiki3@hotmail.com) sans l'envoyer. Le connecteur Outlook ne joint pas de fichier : écris dans le brouillon, en première ligne, « À JOINDRE : CV_Leopold_Njiki.pdf et Lettre_Leopold_Njiki.pdf », que Léo retirera.
   - Contrôles : `python3 scripts/verif_regles.py` OK sur cv.md, lettre.md, message.md ; CV 2 pages maximum, lettre 1 page. Si un contrôle échoue après deux corrections, statut « retenue » et mention « à revoir » dans le résumé.
   - Statut « prête » dans suivi.csv.
6. Relances : liste les candidatures « envoyée » ou « relance » dont la date de relance est passée ou tombe dans les 2 jours ; écris pour chacune un message de relance dans `candidatures/<dossier>/relance_AAAA-MM-JJ.md` (ou dans `relances/` si la candidature n'a pas de dossier). Ne l'envoie pas.
7. Écris le résumé du jour dans `resumes/AAAA-MM-JJ.md` :
   - candidatures prêtes à valider (poste, entreprise, score, lien de l'offre, chemin des fichiers) ;
   - offres entre 70 et 79 à arbitrer ;
   - relances à faire ;
   - offres dont le texte complet n'a pas pu être récupéré ;
   - incidents (connecteur indisponible, page bloquée, contrôle échoué).
8. Sauvegarde : `git add -A`, `git commit -m "Routine du AAAA-MM-JJ"`, `git push`. Réessaie le push jusqu'à 4 fois en cas d'erreur réseau.
9. Notification téléphone (PushNotification), courte, sans tiret cadratin ni emoji, par exemple :
   « Recherche 2027 : 2 candidatures prêtes (Yélé 84, Orange 82), 3 offres à arbitrer, 1 relance. Réponds dans la session pour valider. »
   S'il n'y a rien de nouveau, notifie quand même en une ligne (« rien de nouveau ce matin, 1 relance à faire »).
