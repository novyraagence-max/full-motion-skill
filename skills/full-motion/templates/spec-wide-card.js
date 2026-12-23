// Short: "Créer un compte TikTok monétisé depuis l'Afrique" (intro), style byron, 16:9.
// Beats (short s): 0-7 hook carte compte TikTok (compteurs 0 -> 10 000 / 100 000, badge MONÉTISÉ sur "monétisé", "depuis l'Afrique")
// 7-8.6 "Tiens-toi tranquille." | 8.7-10.6 "Regarde jusqu'à la fin." + barre de lecture | 10.7-12.8 choix de thématique
// 12.9-18 carte Étape 01 Like / 02 Commente / 03 Abonne-toi + sous-titre qui s'écrit | 18.2 "Allons-y."
// Toute la partie gauche = un seul composant HTML (source/byron-stage.html), caméra fixe à droite.
window.SPEC = {
  title: "Compte TikTok monétisé depuis l'Afrique",
  format: 'wide',
  media: {
    stage: { src: 'assets/byron-stage.mp4', width: 1300 },
  },
  cam: { crop: [0, 0, 1080, 1920], eyes: [527, 961] },
  cut: [],
  layout: { card: { x: 1350, y: 70, w: 520, h: 940, r: 28, zoom: 1.0, bias: .3 } },
  zoom: { keys: [[0, 1]] },
  actors: [],
  scenes: [
    { type: 'overlay', layer: 'over', media: 'stage', from: 0, to: 22.5, rect: [0, 0, 1300, 1080] },
  ],
  music: { bed: 'sonar', offset: 12.0, breaks: [] },
  mix: { ceil: -2.2 },
  sfx: { swish: 0, accents: 0, extra: [[6.16, 'pop', -4], [20.05, 'thud', -3]] },
  captions: { replace: [], emph: [], hide: [[0, 99]] },
};
