# Style : byron

Copié de « Motion design IA : formation gratuite (Claude + HyperFrames) », Byron | AI Builder (youtu.be/_Tgvfd0fuP8), minute 1:00 à 2:00, mesuré le 15/12/2026. S'applique par-dessus le style.md de short-editing : ce qui n'est pas écrit ici reste comme là-bas.

## Format
- 16:9 (vidéo YouTube 640×360 analysée). Panneaux à gauche (~70 % de la largeur), caméra dans une carte arrondie fixe à droite (x 70 à 96 %, y 8 à 92 % du cadre). Pendant les cartes « Étape », la carte caméra rétrécit (x 79 à 96 %, y 33 à 75 %).

## Coupes
- 4 coupes franches seulement en 60 s (scdet seuil 8), 22 en 10 min. Le rythme ne vient pas des coupes : il vient des éléments qui entrent un par un.
- Chaque texte entre en fondu + flou et se construit mot par mot au rythme de la voix (« TU DEMANDES » → « TU DEMANDES UNE » → « TU DEMANDES UNE VIDÉO »).
- Une transition vers un écran logo (« BYRON / AI BUILDER ») à ~16 s, avec un balayage sonore.

## Cadrage
- Aucun zoom, aucun punch-in, aucune poussée lente : visage stable du début à la fin.
- Plein écran caméra (~10 s dans la minute) pour les phrases directes, avec un seul mot vert en capitales à gauche.

## Texte et sous-titres
- Police : sans-serif géométrique gras (proche Inter / SF Pro 700), serrée.
- Accent : vert #55E07D (mesuré), toujours sur 1 mot par phrase.
- Titre courant : petites capitales blanches en haut à gauche, mot clé en vert.
- Phrase forte : grand texte blanc centré, dernier mot vert + point.
- Libellés : mono espacé, minuscule, vert (« IMAGES PAR SECONDE », « ÉTAPE »).

## Panneaux
- Cartes « Étape 01/02/03 » : verre sombre, bord vert fin, reflet diagonal, numéro vert, titre + sous-titre qui s'écrivent, barre de progression en tirets sous la carte, quart de cercle vert plein en bas à gauche.
- Compteurs : 59 → 60, 110 → 900, gros chiffres blancs, ligne au-dessus « 15 SECONDES » (15 en vert).
- Fenêtres navigateur sombres (localhost:3000), barre de prompt qui se tape, grilles de vignettes, icône de fichier « video.mp4 ».

## Fond
- Quasi noir #0A0F0C avec halos verts flous (#135D28) qui dérivent. Le moteur n'a pas ce fond : composant HTML overlay.

## Son
- Nappe musicale calme et tonale (lignes horizontales régulières sur le spectrogramme pendant les 16 premières secondes), sans rythme marqué.
- Un balayage + impact sur la transition vers le logo (~16,5 s). Rien d'autre : pas de clic par élément.
- Niveau de la musique sous la voix : non mesuré (pas de clé ElevenLabs), jugé faible sur le spectrogramme → mix.music -32.

## Étalonnage
- La vidéo d'origine baigne dans une lumière verte (lampe verte dans la pièce). Non copié sur ta peau : étalonnage par défaut du moteur. Le vert vient du décor des panneaux.

## Laissé de côté
- Le balayage montant avant le logo (règle : jamais de riser, seulement l'impact).
- La lumière verte sur le visage.

## Comment short-editing l'applique
- `format: 'wide'` dans le spec, carte caméra fixe à droite.
- Fond à halos + cartes Étape + titres mot par mot : composants HTML (`overlay`), modèles dans `examples/`.
- Compteurs : item `counter`. Fenêtres : item `screen` ou `term`.

## Recette testée (15/12/2026, short-tiktok-afrique-byron)
- spec : `format: 'wide'`, `layout.card: {x: 1350, y: 70, w: 520, h: 940, r: 28, zoom: 1}`, sous-titres cachés (`captions.hide: [[0, 99]]`) : les titres mot par mot sont dans le composant.
- Toute la partie gauche = un seul composant HTML 1300×1080 opaque (fond + halos + panneaux), capturé en mp4 puis posé en `overlay` `layer: 'over'`, `rect: [0, 0, 1300, 1080]`. Le `layer: 'stage'` est rogné au-dessus de la carte, donc inutilisable ici.
- Fondu du fond vers #0A0F0C sur les 260 px de droite du composant, sinon les halos s'arrêtent net.
- Rendu sous Linux en 16:9 : lancer avec `SHORT_LOOSE_SLICES=1` (contrôle des slices assoupli dans engine-linux/short.mjs, original en short.mjs.orig).
- Son : `mix.ceil: -2.2` pour passer sous -1 dBTP.
