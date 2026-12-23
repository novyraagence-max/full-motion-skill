# full-motion-skill

Skill Claude Code qui monte une prise face caméra en vidéo « full motion design » 16:9 : fond quasi noir à halos verts, caméra fixe dans une carte arrondie à droite, panneaux animés en verre sombre à gauche, titres en capitales qui s'écrivent mot par mot avec la voix, cartes Étape 01/02/03, compteurs.

Il s'appuie sur le moteur de rendu de `short-editing`, du pack [video-agent-skills](https://github.com/Melvynx/video-agent-skills) (MIT), à installer d'abord.

## Contenu

- `skills/full-motion/` : le skill (`SKILL.md`), le composant HTML et le spec validés (`templates/`), le correctif du rendu 16:9 sous Linux et le générateur de `.srt` (`scripts/`).
- `styles/byron/` : le style mesuré (`style.json` pour le moteur, `STYLE.md` pour les règles).
- `install.sh` : copie le skill dans `~/.claude/skills/` et le style dans `<projet>/video-agent/styles/byron/`.

## Installer

```bash
git clone https://github.com/novyraagence-max/full-motion-skill
bash full-motion-skill/install.sh /home/user
```

Puis dans Claude Code : envoyer un rush en disant « full motion ».
