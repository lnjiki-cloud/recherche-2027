---
description: CV adapté à une offre retenue (.docx et .pdf), avec score ATS et mots clés manquants
argument-hint: nom-offre (slug ou fragment, par ex. bpce)
---
Offre : $ARGUMENTS

Retrouve le dossier `candidatures/*$ARGUMENTS*` (et le fichier d'offre correspondant). Si plusieurs correspondent, demande lequel. Utilise le sous-agent redacteur-cv.

Rends ensuite : les chemins de cv.docx et cv.pdf, une ligne sur ce que le CV met en avant, le score ATS estimé, les mots clés non couverts et ceux que Léo pourrait ajouter légitimement (sous forme de questions).
