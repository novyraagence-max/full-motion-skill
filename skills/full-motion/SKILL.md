---
name: full-motion
description: Monte une prise face caméra en vidéo « full motion design » 16:9 façon Byron | AI Builder (fond quasi noir à halos verts, caméra fixe dans une carte arrondie à droite, à gauche des panneaux animés en verre sombre, titres en capitales qui s'écrivent mot par mot avec la voix, mot clé en vert, cartes Étape 01/02/03, compteurs, barre de lecture), avec le moteur de short-editing. À utiliser quand l'utilisateur dit « full motion », « full motion design », « monte comme Byron », « style Byron », ou envoie un rush (fichier ou lien Google Drive) en demandant ce montage. Une autre couleur ou un autre créateur : `/steal` d'abord, puis ce skill avec ce style.
argument-hint: "<rush ou lien Drive> [couleur] [brief]"
---

# Full Motion

Un rush face caméra entre, une vidéo 16:9 entièrement en motion design sort :
`video-agent/edits/short-<slug>-fm/output/short-<slug>-fm-light.mp4` (version légère pour téléphone) + la version complète + `.srt`.

Toute la partie gauche (fond, halos, titres, panneaux) est UN seul composant HTML piloté par `window.setT(t)`, capturé en clip et posé par-dessus le cadre. La caméra reste fixe dans une carte à droite. Ce procédé a été testé et validé le 15/12/2026 (`templates/` = le montage validé).

Parle en français, une ligne avant chaque étape longue. L'utilisateur est souvent sur téléphone : envoie le résultat avec SendUserFile, jamais un simple chemin.

Lis avant de commencer :
- `video-agent/styles/byron/STYLE.md` (le style mesuré ; s'il manque, les règles de la section « Le look » suffisent)
- `templates/stage-byron.html` (le composant validé : à copier et adapter, c'est la barre de qualité)
- `templates/spec-wide-card.js` (le spec validé)

## 0. Préparer (1 fois par session, quelques secondes si déjà fait)

```bash
S=~/.claude/skills/short-editing/engine
python3 -I ~/.claude/skills/full-motion/scripts/patch-engine.py
node $S/setup.mjs --check || node $S/setup.mjs
```

- Si setup échoue sur le modèle whisper (`fetch failed`, `ENOTFOUND ...hf.co`) : Node ne passe pas par le proxy. Télécharger avec curl puis relancer setup :
  `mkdir -p ~/.cache/whisper-cpp && curl -fsSL -o ~/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3-turbo-q5_0.bin`
- Le style `byron` doit exister dans `video-agent/styles/byron/`. Sinon, écris `style.json` avec : paper `#0A0F0C`, ink `#F2F5F3`, accent `#55E07D`, font Inter, `paper.bg: 'flat'`, grain 0, `zoom.drift: 0`, `grade: true`, `pace.speed: 1.1`, `mix: {music: -32, sfx: -30, duck: .6}`.

## 1. Le rush

- Fichier joint : `/root/.claude/uploads/...`. Limite de l'appli : 30 Mo. Au-delà, lien Google Drive.
- Lien Drive (hôtes `drive.google.com` + `drive.usercontent.google.com` autorisés) :
  `curl -sSL -o video-agent/takes/<slug>.mov "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"` puis `file` pour vérifier que c'est une vidéo et pas une page HTML (fichier non partagé = demander « Tous les utilisateurs disposant du lien »).
- YouTube ne se télécharge pas depuis ce conteneur (flux googlevideo bloqués) : demander le fichier.
- `ffprobe` : pas d'audio = stop.

## 2. Projet, mots, prepare

```bash
P=video-agent/edits/short-<slug>-fm
node $S/short.mjs init $P --source video-agent/takes/<rush> --style byron
node $S/short.mjs words $P fr
cp ~/.claude/skills/full-motion/templates/spec-wide-card.js $P/source/spec.js   # puis adapter (étape 3)
node $S/short.mjs prepare $P
```

Lis `$P/files/words.md` : colonne `short` = les temps du composant, colonne `src` = les temps du spec. Corrige les mots mal entendus avec `captions.replace` et dans les textes du composant ; si un mot reste douteux, dis-le à l'utilisateur.

## 3. Le composant (le cœur du skill)

Copie `templates/stage-byron.html` vers `$P/source/stage.html` et réécris ses beats pour CE rush. Tous les temps du composant sont en temps SHORT (colonne `short`).

Règles du composant :
- 1300×1080, opaque, fond `#0A0F0C`, 2 halos verts flous (`#135D28`, `#0F4A20`, blur 90 px) qui dérivent lentement, et le dégradé de 260 px vers `#0A0F0C` sur le bord droit (sinon les halos s'arrêtent net contre la carte caméra).
- Tout est fonction de `t` dans `window.setT(t)` : aucune animation CSS, aucun timer.
- Entrée de chaque élément : fondu + flou 12 px → 0 + montée 14 px, 0,38 s, courbe quart-out (`vis()` du modèle). Sortie : 0,26 s. Jamais de rebond, jamais de coupe sèche entre panneaux.
- Titre en haut à gauche (x 72, y 64, Inter 700 34 px, capitales) : il reprend les mots dits, chaque mot apparaît sur le mot prononcé, 1 mot clé en vert par segment.
- Un panneau change toutes les 2 à 4 s, chacun sur le mot qu'il illustre. Choisir selon ce qui est dit :
  - un chiffre ou un objectif : carte en verre avec compteurs qui défilent (lisible dès l'image 0 si c'est l'accroche), badge vert sur le mot clé ;
  - une phrase forte : grand texte blanc centré (88 à 104 px), dernier mot vert avec un point ;
  - « regarde jusqu'à la fin », une durée : barre de lecture qui se remplit ;
  - un choix, un sujet : liste de lignes en verre, la bonne s'allume en vert avec ✓ ;
  - des étapes, une liste d'actions, un appel à l'action : carte « ÉTAPE » 01/02/03 (numéro vert 120 px, titre 66 px, sous-titre qui s'écrit, 3 tirets de progression dessous, quart de cercle vert plein en bas à gauche) ;
  - un prompt, un outil : fenêtre de navigateur sombre avec une barre de saisie qui se tape ;
  - le mot final : énorme (170 px), point vert.
- Jamais deux grands textes centrés de suite : alterner texte, carte, liste, barre.
- Chiffres inventés : les présenter comme un objectif ou un exemple (mot « OBJECTIF »), jamais comme un vrai résultat.
- Pas d'emoji, pas de tiret cadratin, pas de faux logo (un outil nommé = son vrai logo si on peut le télécharger, sinon son nom en texte).

Capture et vérification :

```bash
node $S/short.mjs capture $P source/stage.html --dur <durée short + 0.1> --size 1300x1080 --out assets/stage.mp4 --at <un temps par beat>
```

Lis `$P/stills/stage-sheet.jpg` : chaque beat agit, rien n'est coupé, le titre ne chevauche pas un panneau, l'accroche est lisible à 0,2 s. Corrige et recapture tant que ce n'est pas propre.

## 4. Le spec

Partir de `templates/spec-wide-card.js`. Points fixes :
- `format: 'wide'`
- `layout: { card: { x: 1350, y: 70, w: 520, h: 940, r: 28, zoom: 1.0, bias: .3 } }` (rush vertical ; un rush 16:9 : régler `cam.crop` sur un recadrage portrait autour du visage)
- `media: { stage: { src: 'assets/stage.mp4', width: 1300 } }`
- une seule scène : `{ type: 'overlay', layer: 'over', media: 'stage', from: 0, to: <fin src>, rect: [0, 0, 1300, 1080] }`. Le `layer: 'stage'` est rogné au-dessus de la carte : inutilisable ici.
- `captions: { hide: [[0, 99]] }` : les titres du composant remplacent les sous-titres.
- `music: { bed: <calme : sonar, arpege, filature>, offset }` ; ne pas reprendre le lit du montage précédent.
- `sfx: { swish: 0, accents: 0, extra: [[src t, 'pop', -4], [src t, 'thud', -3]] }` : 2 ou 3 sons au total, sur les vrais moments forts. Jamais un clic par élément, jamais de whoosh ni de riser.
- `mix: { ceil: -2.2 }` (sinon le pic dépasse -1 dBTP).

Puis `prepare` et des images de contrôle : `node $S/short.mjs stills $P <un temps short par beat>`, lire `stills/contact.jpg` (peau naturelle, carte nette, rien de caché sous la carte).

## 5. Rendu

```bash
SHORT_LOOSE_SLICES=1 SHORT_DECODE_EVERY=1 node $S/short.mjs all $P
```

Sans `SHORT_LOOSE_SLICES=1`, le rendu 16:9 échoue sous Linux (« frame N has slices ... »). La ligne QC doit lire `h264 1920 1080`, environ -14 LUFS, true peak ≤ -1 dBTP.

## 6. Livrer

```bash
cd $P/output
ffmpeg -v error -y -i short-<slug>-fm.mp4 -c:v libx264 -crf 22 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart short-<slug>-fm-light.mp4
rm -f video.mp4
python3 -I ~/.claude/skills/full-motion/scripts/srt.py $P <durée short>
```

Envoie `short-<slug>-fm-light.mp4` avec SendUserFile (`display: render`). Puis en quelques lignes : la durée, chaque beat et le mot qui le déclenche, ce qui est inventé (chiffres d'exemple) ou douteux (mots mal entendus), et une proposition de changement. Rappelle que le conteneur est éphémère : garder la vidéo sur le téléphone.

## Variantes

- Autre couleur : changer `#55E07D` (accent), `#135D28` / `#0F4A20` (halos) dans le composant et l'accent du style.
- 9:16 : non testé. Si demandé, prévenir et partir de short-editing avec `layout.card` en bas.
