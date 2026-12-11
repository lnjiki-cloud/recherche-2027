#!/usr/bin/env python3
"""Score ATS estimé : part des mots clés de l'offre présents dans le CV.
Usage : python3 scripts/score_ats.py cv.md "mot clé 1" "mot clé 2|variante" ...
Une variante séparée par | compte comme le même mot clé."""
import sys, unicodedata
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").replace("'", "'")
cv = norm(open(sys.argv[1], encoding="utf-8").read())
oui, non = [], []
for k in sys.argv[2:]:
    (oui if any(norm(v) in cv for v in k.split("|")) else non).append(k.split("|")[0])
print(f"Score ATS estimé : {round(100*len(oui)/len(oui+non))} % ({len(oui)}/{len(oui+non)})")
print("Couverts :", ", ".join(oui))
print("Non couverts :", ", ".join(non) or "aucun")
