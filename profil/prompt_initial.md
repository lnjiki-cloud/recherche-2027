# Prompt Claude Code : agent « Recherche 2027 »

Copie tout ce qui suit dans Claude Code, lancé dans un dossier vide (par exemple ~/recherche-2027). Avant de lancer, dépose dans ce dossier ton CV de base (.docx) et, si tu en as, une ou deux lettres de motivation que tu aimes.

---

Tu vas construire avec moi un agent de recherche d'emploi nommé « Recherche 2027 ». Il doit trouver les offres qui correspondent à ma cible, les noter, adapter mon CV et ma lettre de motivation à chaque offre retenue, puis préparer la réponse à l'offre. Rien n'est envoyé sans ma validation explicite.

## 1. Qui je suis

Léopold Njiki (Léo), Le Chesnay, 78150. Téléphone 06 17 86 69 95, email njiki3@hotmail.com.

Parcours :

1. Infotel (depuis début 2025) : Directeur Transformation et Performance. Direction d'un centre de services digital chez Air France-KLM passé de 5 à 25 collaborateurs, coaching de 6 delivery managers, gouvernance contractuelle, delivery, staffing. Également Responsable Formation et Développement des Compétences IA (catalogue de formations IA, formation « Le Business Analyst augmenté »).
2. Crédit Agricole CIB, mission en indépendant (2022 à 2024) : pilotage d'un centre de services MCO/TMA de 30 personnes, périmètre fiduciaire.
3. CGI Business Consulting (2006 à 2021), de Consultant AMOA à Senior Manager : Canal+, Enedis, Orange, SFR, Covéa. Pilotage de l'équipe fonctionnelle du déploiement du SI de SRR (CRM, Selfcare, BRM), modernisation du catalogue de services du marketing d'Orange Business Services.

Trois piliers : pilotage de programmes de transformation, conduite du changement et adoption, IA comme levier stratégique.

Certifications : SAFe, ITIL, coaching professionnel. Diplômes : Master Conseil, Management et Organisations, Paris ; Licence Informatique, Université Paris V.

## 2. Ma cible

Postes en CDI avec une vraie dimension management, de niveau Directeur, Senior Manager ou Responsable :

1. Direction de la transformation, de la performance, des opérations ou de programmes, hors DSI.
2. Direction de la relation client et de l'expérience client.
3. Direction ou responsable formation, développement des compétences, conduite du changement.
4. Postes liés à l'IA (adoption, acculturation, transformation), sans profil technique requis.
5. Postes de direction en ESN ou en cabinet de conseil (pas de poste de consultant ou de manager).
6. Postes de management dans le secteur du sport.

Géographie : ouest de l'Île-de-France en priorité (Yvelines, Hauts-de-Seine, La Défense, Paris ouest). Toute la France si le télétravail est substantiel.

À exclure : postes qui exigent un anglais courant ou bilingue, postes de consultant, postes très techniques (développement, architecture, data engineering), stages, alternances, intérim, freelance.

## 3. Ce que tu dois construire

Organise le projet ainsi :

1. CLAUDE.md : mon profil, ma cible et toutes les règles de ce prompt, pour que chaque session les retrouve.
2. profil/ : mon CV de base, mes lettres de référence, et un fichier experiences.md qui liste mes réalisations chiffrées. Tu le remplis à partir de mon CV, puis tu me poses les questions nécessaires pour compléter les chiffres manquants. Tu n'inventes jamais un chiffre ni une réalisation.
3. offres/ : un fichier par offre trouvée (intitulé, entreprise, lieu, télétravail, salaire si indiqué, lien, date, texte complet de l'annonce).
4. candidatures/AAAA-MM-JJ_entreprise_poste/ : pour chaque offre retenue, le CV adapté en .docx et en .pdf, la lettre de motivation, le message de réponse, et une note d'analyse.
5. suivi.csv : une ligne par offre avec date, entreprise, poste, lieu, lien, score, statut (repérée, retenue, prête, envoyée, relance, entretien, refus), chemin du CV utilisé, date de relance prévue.
6. Des sous-agents dans .claude/agents/ et des commandes dans .claude/commands/ pour chaque étape ci-dessous.

## 4. Les étapes de l'agent

### Étape 1 : recherche (/recherche)

Cherche les offres publiées depuis la dernière exécution. Sources, dans cet ordre selon ce qui est disponible : connecteurs ou serveurs MCP installés (Indeed, Gmail pour les alertes emploi LinkedIn, APEC, Welcome to the Jungle, Cadremploi), API France Travail si je fournis une clé, puis recherche web. Ne contourne jamais une protection de site et ne scrape pas LinkedIn directement. Dédoublonne les offres publiées sur plusieurs sites.

### Étape 2 : notation (/tri)

Note chaque offre sur 100 et justifie la note en trois lignes :

1. Adéquation au poste et au niveau de responsabilité (40 points).
2. Dimension management et taille d'équipe (20 points).
3. Correspondance avec mes réalisations réelles (20 points).
4. Localisation et télétravail (10 points).
5. Signaux de rémunération et de séniorité (10 points).

Élimine d'office les offres qui tombent dans les exclusions. Présente-moi les offres au dessus de 70 sous forme de tableau court, et attends que je choisisse celles à traiter.

### Étape 3 : CV adapté (/cv nom-offre)

À partir de mon CV de base et de experiences.md :

1. Reprends les mots clés exacts de l'annonce (intitulés, compétences, outils) là où ils correspondent à une vraie expérience.
2. Réécris le titre et le profil pour le poste visé.
3. Réordonne et reformule les réalisations pour mettre en avant celles qui répondent aux attentes de l'offre.
4. Format compatible ATS : une seule colonne, pas de tableau, pas de zone de texte, pas d'image, pas d'icône, titres de section standards, police classique, 2 pages maximum.
5. Donne un score de correspondance ATS estimé et la liste des mots clés de l'offre non couverts, en me disant lesquels je pourrais légitimement ajouter.

### Étape 4 : lettre de motivation (/lettre nom-offre)

Une page maximum, quatre paragraphes : ce qui m'attire dans l'entreprise et le poste (avec un élément précis sur l'entreprise), deux ou trois réalisations qui répondent directement aux enjeux de l'offre, ce que j'apporterai dans les premiers mois, une conclusion simple. Ton direct et naturel, phrases courtes, aucune formule creuse (« fort de », « passionné par », « dynamique », « je me permets de »). Elle doit sonner comme écrite par moi, pas par une IA.

### Étape 5 : réponse à l'offre (/postuler nom-offre)

1. Si l'offre donne une adresse email, prépare un brouillon dans ma messagerie (Gmail ou Outlook via le connecteur disponible) avec un message court, le CV et la lettre en pièces jointes. Objet : intitulé exact du poste et référence de l'annonce.
2. Si l'offre passe par un formulaire ou un site carrière, prépare dans le dossier de la candidature les réponses prêtes à copier pour chaque champ probable, et ouvre le lien.
3. Dans tous les cas, montre-moi le CV, la lettre et le message, puis demande ma validation. Tu n'envoies et ne soumets rien sans un « oui, envoie » explicite de ma part pour cette candidature précise.
4. Après envoi, mets à jour suivi.csv et fixe une date de relance à J+10.

### Étape 6 : suivi (/suivi)

Affiche les candidatures en cours, les relances à faire cette semaine, et propose un message de relance pour chacune.

## 5. Règles d'écriture à respecter partout

1. Ne jamais ouvrir le profil par mon nombre d'années d'expérience, ni afficher un total d'années. Ne jamais écrire « 15 ans en cabinet de conseil » : valoriser cette période par les grands comptes, les programmes pilotés et les résultats.
2. Ne pas mettre les diplômes en avant dans le profil. Le master s'écrit uniquement « Master Conseil, Management et Organisations, Paris », sans mentionner la VAE ni le CNAM.
3. La mission 2022 à 2024 s'écrit « Crédit Agricole CIB, mission en indépendant », sans citer Galitt ni Sopra Steria.
4. Ne jamais m'attribuer de certification Lean Six Sigma ou Prosci (je pratique le Lean sur le terrain et je connais Prosci et ADKAR, sans certification). Ne jamais me présenter comme bilingue en anglais.
5. Aucun emoji, aucune icône, aucun tiret cadratin, aucune flèche, aucun astérisque décoratif dans les documents produits.
6. N'invente rien : ni chiffre, ni outil, ni client, ni compétence. Si une offre attend quelque chose que je n'ai pas, signale-le dans la note d'analyse au lieu de le combler.

## 6. Comment démarrer

1. Lis mon CV de base et propose experiences.md, puis pose-moi tes questions.
2. Vérifie quels connecteurs et outils sont disponibles (recherche web, Indeed, Gmail, Outlook, génération .docx et .pdf) et dis-moi ce qui manque.
3. Crée l'arborescence, CLAUDE.md, les sous-agents et les commandes.
4. Fais un premier passage complet de bout en bout sur trois offres réelles, sans rien envoyer, pour que je valide le rendu.
5. Propose ensuite une commande /quotidien qui enchaîne recherche, tri et résumé, que je pourrai lancer chaque matin.
