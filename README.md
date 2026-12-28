# carte-animaster-personnalisee

Cartes et illustrations Animaster de TristanDuc.

## Images

| Fichier | Contenu |
|---|---|
| `images/animaster-standard.png` | Carte, édition standard |
| `images/animaster-signee.png` | Carte, édition signée (signature d'exemple à remplacer) |
| `images/animaster-dos.png` | Dos de la carte |
| `images/tristanduc-patron.png` | Illustration « patron », première version |

## Sources

Tout se lance depuis `sources/`.

- **Cartes** : `npm install`, puis `node shot.js` génère les trois faces à partir de `card.html` (Playwright requis).
- **Détails de l'illustration patron** : `python3 fin.py` ajoute horloges, tableau, livres et plaque sur `asm.png`. `node ov.js` régénère les textes de `ov.html`.
- **Dessins** : `python gen.py jN.json` avec le modèle FLUX.2-klein-4B dans `k4/`. `pose.py` et `pose2.py` dessinent les croquis de pose.
- `asm.py` réassemble l'image à partir de dessins intermédiaires qui ne sont pas dans le dépôt ; son résultat est `asm.png`.

## En cours

Nouvelle version en style anime anguleux, coucher de soleil, façon Sanji : `j6.json`, à partir de la composition `comp.png`.
Prévu : plaque « TRISTAN DUC », barre CEO, livres personnalisés, tableau « Connaissez-vous Animaster ? » et canette RedBlue.

## Non inclus

Les photos et images de référence personnelles, les modèles et les paquets installés ne sont pas dans ce dépôt.
`gen.py`, `cut.py` et `up.py` en ont besoin : à placer dans `sources/` et `sources/refs/`.
