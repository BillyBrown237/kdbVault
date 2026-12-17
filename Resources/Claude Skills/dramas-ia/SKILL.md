---
name: dramas-ia
description: Créer un drama vertical (bible, carte, scripts avec hook de 3 s, prompts vidéo seconde par seconde) depuis un roman ou une idée. À utiliser dès qu'on parle de drama, short drama ou série verticale.
---

# Dramas IA : du roman ou de l'idée au drama vertical prêt à tourner

Ce skill écrit un micro-drama vertical complet : la fiche du drama, les personnages, la carte des épisodes, puis les scripts, chacun suivi de ses prompts vidéo minutés seconde par seconde, prêts à coller dans l'IA vidéo. Il part d'un roman à adapter ou d'une histoire originale.

Un micro-drama n'est pas un film coupé en tranches. C'est une suite de **renversements de statut** : quelqu'un est rabaissé, le spectateur sait une chose que le méchant ignore, et il reste pour voir le moment où tout se retourne. Chaque épisode s'ouvre sur un choc visible et se ferme juste avant la réponse.

Le ton est celui du mélodrame assumé : des émotions fortes et lisibles, des méchants qu'on adore détester, aucun second degré.

Langue de travail : parle à l'utilisateur et écris les scripts en français (sauf demande contraire) ; écris en anglais les prompts d'images et de vidéos.

## Les quatre repères qui gouvernent tout

| Repère | Ce qui s'y joue | Ce que ça impose |
| --- | --- | --- |
| **3 secondes** | Le spectateur décide de rester ou de partir | Chaque épisode s'ouvre sur un choc visible |
| **Épisode 5** | Le premier grand renversement | Prouver que l'histoire paie ; sans lui, le public décroche |
| **Épisode 10** | Le premier point de paiement (paywall) | Le plus gros twist, coupé avant la réponse |
| **4 personnages** | Le maximum par épisode, 3 en moyenne | Une distribution serrée, lisible sur un téléphone et tenable en vidéo IA |

En diffusion gratuite, l'épisode 10 garde son rôle : c'est lui qui fait s'abonner ou chercher la suite.

## Déroulé

1. Les trois questions (étape 0).
2. Le **dossier pilote**, livré d'un coup : fiche du drama, moteur, distribution, carte des épisodes, script complet de l'épisode 1 et ses prompts vidéo. C'est le seul point de validation : corriger une carte prend une minute, réécrire trente scripts prend une heure.
3. Après le feu vert : les scripts et leurs prompts vidéo, par lots de 2 épisodes (ou le nombre demandé). Livre un lot, puis enchaîne le suivant sur un simple « continue ».
4. Si l'utilisateur a demandé de tout écrire d'une traite, ou s'il n'est pas là pour répondre : ne t'arrête pas, suis tes propres recommandations et signale-les en tête du document.

## Étape 0 : les trois questions

Pose ces trois questions ensemble (avec l'outil de questions à choix s'il existe, sinon en texte), puis n'y reviens plus. Ne redemande pas ce que l'utilisateur a déjà dit.

1. **Est-ce que c'est un roman ?**
   - *Oui, j'adapte un roman* : demande le texte (fichier, chapitres collés ou résumé détaillé) et s'il en est l'auteur ou s'il a les droits.
   - *Non, j'ai mon idée* : prends-la telle quelle, même en une phrase.
   - *Non, propose-moi tout* : tu inventes le concept.
2. **Quel type de drama ?** Propose : romance, vengeance, PDG ou héritier caché, fantastique ou renaissance. Tout autre type est accepté (famille et héritage, mariage arrangé, thriller domestique, ou un mélange).
3. **Combien d'épisodes ?** Propose : 10 (pilote ou saison courte), 20, 30, 60 (série complète, environ 1 h à 1 h 30). Tout autre nombre est accepté. S'il donne une durée totale plutôt qu'un nombre, convertis : 1 h = 60 épisodes de 60 secondes.

Réglages par défaut : annonce-les en une ligne sans les demander, l'utilisateur les change d'un mot.

- Dialogues en français simple et parlé.
- Vertical 9:16, environ 60 secondes par épisode.
- Histoire située dans une grande ville d'Afrique de l'Ouest francophone, avec les prénoms, les lieux et les codes de ce public. Pour un roman, on garde le décor du roman.
- Avec 10 épisodes ou moins, fin ouverte sur le plus gros twist : c'est une saison 1 qui appelle une suite.

## Étape 1 : le moteur de l'histoire

Avant d'écrire une scène, fixe cinq choses. Elles tiennent en une demi-page et tout le reste en découle.

1. **La logline** : [un personnage rabaissé] + [l'injustice ou le secret] + [le retournement promis].
2. **L'échelle de statut** : qui est en haut et qui est en bas à l'épisode 1, et dans quel ordre l'échelle se retourne.
3. **Le secret central et son calendrier** : à quel épisode l'apprennent le spectateur, puis le protagoniste, puis l'antagoniste, puis tout le monde. Le spectateur doit savoir avant le méchant : c'est l'attente de sa chute qui fait enchaîner les épisodes.
4. **Le carnet de dettes** : chaque humiliation montrée est une dette, et chaque dette se paie plus tard, à l'écran et devant témoins. Tiens la liste à jour.
5. **La question de série** : celle à laquelle seul le dernier épisode répond.

Le type choisi décide du hook et du secret :

| Type | Ce que le spectateur vient chercher | Hook qui marche | Exemple de rupture visible | Secret central |
| --- | --- | --- | --- | --- |
| Romance | Être choisi contre toutes les règles | Bascule de statut | Il présente sa fiancée à sa famille ; son frère aîné pâlit : c'est la femme qui l'a quitté le jour de leur mariage | Qui aime vraiment qui, et pourquoi il s'est tu |
| Vengeance | Voir payer ceux qui ont humilié | Injustice | On glisse le collier volé dans son sac ; elle est fouillée et renvoyée devant tout le personnel | La preuve, et qui la détient |
| PDG ou héritier caché | Celui qu'on méprise est en réalité le plus grand | Révélation de pouvoir | Le vigile lui barre l'entrée ; le conseil d'administration se lève quand il passe la porte | La véritable identité |
| Fantastique, renaissance | Une seconde chance, une règle du monde qui casse | Règle brisée | Elle meurt trahie, puis rouvre les yeux le matin de ses fiançailles, cinq ans plus tôt | Le prix du pouvoir, ou ce qu'elle sait de l'avenir |
| Famille, héritage | La justice dans la maison | Injustice et filiation | Le notaire ouvre le testament : un seul nom, celui de la domestique | Un lien de sang caché |
| Mariage arrangé ou de contrat | Deux ennemis forcés de vivre ensemble | Bascule de statut | Elle soulève son voile : l'époux qu'on lui impose est l'homme qu'elle a giflé la veille | La vraie raison du contrat |

Ancre l'histoire dans ce que le public visé vit vraiment. Pour l'Afrique de l'Ouest francophone : la belle-famille, la dot, l'héritage et le terrain familial, la coépouse, le cousin revenu d'Europe, la tontine, la réussite qu'on cache. Un métier, un quartier, un objet et une somme précis valent mieux que « une jeune femme pauvre ». Ce sont des gens, pas des clichés.

### Si c'est un roman

1. Lis tout ce qui est fourni avant de proposer quoi que ce soit. S'il manque la fin ou des chapitres, dis-le et annonce ce que tu inventes.
2. Tire une fiche de lecture : protagoniste, ce qu'il veut, antagoniste, secret, les 10 à 20 événements qui changent le rapport de force, les 3 scènes les plus fortes.
3. Garde ce qui se voit. Les pensées et les descriptions deviennent des gestes, des objets, des messages, des conversations surprises. Ce qui ne peut pas devenir visible est coupé.
4. Resserre la distribution : fusionne les personnages qui ont la même fonction jusqu'à tenir dans le tableau de l'étape 2.
5. Réordonne : l'épisode 1 s'ouvre sur l'événement visible le plus fort du premier tiers du roman, même s'il n'est pas au chapitre 1. Le passé revient en éclairs de 5 secondes au plus, ou dans une réplique d'attaque.
6. Découpe : un événement qui change le rapport de force = une fin d'épisode. Roman trop long pour le nombre d'épisodes : adapte sa première grande partie, arrête-toi sur son plus gros retournement et dis où tu t'arrêtes. Roman trop court : développe les humiliations et leurs paiements, pas les intrigues secondaires.
7. Réécris les dialogues pour l'écran. On ne recopie pas la prose du roman.
8. Joins un tableau de fidélité : chaque personnage et chaque événement important du roman, avec son sort (gardé, fusionné, déplacé, coupé, inventé) et la raison en quelques mots.

### Si c'est une histoire originale

- L'utilisateur a une idée : reformule-la en logline, repère ce qui manque (le secret ? l'antagoniste ? l'image d'ouverture ?) et complète toi-même.
- Il veut qu'on propose tout : choisis ta meilleure piste et développe-la. Donne en fin de fiche deux autres pistes en une ligne chacune, au cas où.
- Écarte la première idée si c'est celle que tout le monde aurait. Garde le trope, change l'angle : le métier, le lieu, l'objet du secret.

## Étape 2 : la distribution et les lieux

**Règle d'or : 3 personnages par épisode en moyenne, 4 au grand maximum.** Sur un écran de téléphone, en 60 secondes, le spectateur doit savoir tout de suite qui est qui. Et en vidéo IA, chaque visage en plus est un risque d'incohérence et un coût.

- Compte : toute personne qui a un visage net à l'écran ou une réplique.
- Ne compte pas : une voix au téléphone, un message, une photo, une silhouette de dos, des invités flous. Ce sont les outils pour faire exister un absent sans ajouter de visage à générer.

La distribution totale reste serrée. Pars d'un noyau de 4 et ajoute au compte-gouttes : un nouveau personnage au plus par bloc de 10 épisodes, et il entre toujours par un événement visible.

| Nombre d'épisodes | Personnages au total |
| --- | --- |
| Jusqu'à 10 | 4 à 5 |
| 11 à 30 | 5 à 7 |
| 31 à 60 | 7 à 9 |
| Plus de 60 | 9 à 12 |

Chaque personnage tient une fonction dans le moteur. Un personnage sans fonction est coupé ou fusionné.

| Fonction | Son rôle dans le moteur |
| --- | --- |
| Protagoniste | En bas de l'échelle au départ. Porte un secret ou une force que les autres ignorent. Digne dans l'humiliation : on l'aime pour ce qu'il fait, pas parce qu'on le plaint. Présent dans presque tous les épisodes. |
| Antagoniste | En haut au départ. À chaque apparition, commet une injustice visible. Ses attaques réussissent d'abord : un méchant maladroit ne fait peur à personne. |
| Enjeu | La personne qu'on se dispute : l'être aimé, l'enfant, le parent, le patron. |
| Allié | Le confident. Il permet au protagoniste de dire à voix haute ce qu'il pense, sans voix off. |
| Révélateur | Arrive plus tard. Détient la preuve ou la vérité. Son entrée est toujours un cliffhanger. |
| Arbitre | Parent, doyen, président : celui dont le regard décide qui a gagné. |

Un personnage peut tenir deux fonctions. L'allié qui se révèle traître est le meilleur twist disponible, à condition de le semer tôt.

Une fiche par personnage :

```
PRÉNOM NOM, âge · fonction
Veut : …   Cache : …   Faille : …
Statut : au départ → à la fin
Voix : deux traits et une tournure qui n'appartient qu'à lui
Signature visuelle : UN élément constant (coiffure, couleur, accessoire) qui le fait reconnaître en une demi-seconde
Prompt 1, le visage (anglais, 90 à 130 mots) : une photo d'identité, avec l'origine précise et l'âge, le visage trait par trait, la carnation nommée avec précision, la texture réelle de la peau, la coiffure
Prompt 2, la planche (anglais, 110 à 150 mots) : les trois vues dans une seule image, générée avec la photo du visage jointe en référence, avec la morphologie et la tenue de la tête aux pieds
```

- Prénoms du marché visé, tous différents à l'oreille et à l'initiale (pas d'Awa et d'Aïda dans la même série). Aucun nom de personne réelle : vérifie que l'association prénom et nom n'est pas celle d'une personnalité connue du marché visé.
- Dans ces deux prompts, chaque personnage reçoit une carnation et une morphologie différentes, et la mention « no skin smoothing, no skin lightening ». Sinon le modèle rend deux fois le même visage, lissé et éclairci.
- **Deux prompts séparés par personnage, à lancer dans cet ordre.** Le prompt 1 donne le visage seul, en photo d'identité : de face, tête droite, expression neutre, fond gris clair uni, lumière douce de face. On le fait valider et on l'enregistre sous `face_prenom`. Le prompt 2 donne la planche, générée avec cette photo jointe en référence et enregistrée sous `char_prenom` : une seule image à trois vues côte à côte sur fond gris neutre, à gauche le visage en gros plan, net ; au centre le personnage debout de face, en pied, le visage flouté ; à droite le personnage debout de dos, en pied. Le visage se décrit dans le prompt 1, la morphologie et la tenue dans le prompt 2. Une photo d'identité est neutre : le sourire en coin ou le regard dur se jouent dans les prompts vidéo, pas ici.
  - Le prompt 1 commence par « Photorealistic passport-style identity photo of [origine, âge]. Head and shoulders, facing the camera straight on, head level, neutral expression, mouth closed, eyes open looking into the lens. » et se termine par « Plain light grey background, even soft frontal light, no shadow on the face or on the background, sharp focus on the eyes, 85mm lens look. No text, no border, no watermark, no document or card around the photo. »
  - Le prompt 2 commence par « Photorealistic character sheet of the [man ou woman] in the attached identity photo: same face, same skin tone, same hair, unchanged. One image with three panels side by side on a plain neutral grey studio background. » et se termine par « Left panel: close-up head-and-shoulders portrait, face sharp and fully visible, identical to the identity photo. Center panel: full-body standing front view from head to feet, face deliberately blurred, outfit sharp. Right panel: full-body standing back view from head to feet. Same person, same outfit and same soft directional light in all three panels, 85mm lens look. Visible natural skin texture, no skin smoothing, no skin lightening. No text, no labels. »
- Aucun personnage ne disparaît plus de 5 épisodes sans qu'une réplique ou un message dise où il est.

**Les lieux** suivent la même économie : 1 lieu par épisode, 2 au maximum ; 4 à 6 lieux récurrents pour 10 épisodes, 8 à 10 pour une série longue. Chaque lieu a une fonction (la maison où l'on humilie, le bureau où l'on décide, la rue où l'on est seul) et un nom stable. Chaque lieu récurrent reçoit aussi son prompt d'ancrage (anglais, 80 à 150 mots) : le lieu vide de personnes, en angle trois quarts, avec ses matières, sa lumière et les objets que les scènes attendent. Personnages et lieux ont chacun un nom de fichier stable, noté sur la fiche et repris dans tous les prompts : `@char_khady`, `@loc_cour_rama`.

## Étape 3 : la carte des épisodes

Une ligne par épisode, avant d'écrire le moindre script :

| # | Titre (2 à 4 mots) | Balise | Hook : la rupture visible | Ce qui change (dette ouverte ou payée) | Personnages (4 max) | Lieu | Cliffhanger : la dernière image |
| --- | --- | --- | --- | --- | --- | --- | --- |

Jusqu'à 30 épisodes, écris la carte complète d'emblée. Au-delà : la carte complète du bloc 1, puis une ligne par bloc pour la suite (sa question, son renversement, son twist). La carte détaillée de chaque bloc s'écrit juste avant ses scripts, avec la note de continuité sous les yeux.

**10 épisodes : le modèle de base**

| Épisode | Balise | Mission |
| --- | --- | --- |
| 1 | Hook et mise en place | L'injustice de départ, en public. Le secret est semé (un objet, une phrase). Dernière image : le premier signe que rien n'est ce qu'il paraît. |
| 2 à 4 | Escalade | Chaque épisode enfonce le protagoniste d'un cran et donne au spectateur un indice de plus. La dette grossit. |
| 5 | Premier renversement | Une révélation change le rapport de force : identité, lien de sang, propriété, preuve. Le protagoniste cesse de subir. |
| 6 à 9 | Contre-attaque | Le protagoniste gagne du terrain, l'antagoniste riposte plus fort, une première dette est payée en public, un allié vacille. |
| 10 | Le plus gros twist | La révélation qui rebat toutes les cartes, coupée avant la réaction. Elle doit donner envie de payer pour la seconde suivante. |

**Plus de 10 épisodes.** Le rythme se répète par blocs de 10 : chaque épisode en 5 (15, 25, 35…) est un renversement, chaque épisode en 0 (20, 30, 40…) est un twist plus gros que le précédent. Chaque bloc a sa propre question et monte les enjeux d'un cran. Place les grands temps forts de la série sur l'épisode en 5 ou en 0 le plus proche :

| Moment de la série | Ce qui s'y passe |
| --- | --- |
| Épisodes 1 à 10 | L'injustice et le secret (modèle de base) |
| Vers le quart | La contre-attaque : première victoire publique, l'antagoniste comprend à qui il a affaire |
| À la moitié | Le grand basculement : la vérité éclate au grand jour, ou une fausse victoire se retourne |
| Aux trois quarts | Tout est perdu : la riposte la plus dure, la trahison d'un proche, le protagoniste retombe plus bas qu'au départ |
| Dernier bloc | Le règlement de comptes : chaque dette est payée, du plus petit coupable au plus grand |
| Trois derniers épisodes | Confrontation finale, chute de l'antagoniste, dernière image (et une porte entrouverte si une suite est prévue) |

**Moins de 10 épisodes.** Comprime sans rien enlever : hook à l'épisode 1, renversement à l'épisode du milieu, plus gros twist au dernier.

**Histoire bouclée en 10 épisodes ou moins**, si l'utilisateur le demande : l'avant-dernier épisode porte le twist, le dernier paie la grande dette et garde 3 secondes finales qui rouvrent une porte.

Règles de la carte :

- **La chaîne** : le cliffhanger d'un épisode est la première image du suivant. La réponse arrive dès le hook, dans les 10 premières secondes au plus tard (celui qui vient de payer ne doit pas attendre), et elle ouvre un problème plus grave que celui qu'elle ferme.
- **Pas plus de 3 épisodes de suite sans paiement** : une petite victoire, une preuve trouvée, un coupable démasqué. Trop d'humiliation sans récompense fait partir autant qu'un mauvais hook.
- **Tout twist est semé au moins deux épisodes avant** : un objet, une phrase, un regard. Un twist sans graine ressemble à une triche.
- Les coïncidences peuvent mettre le protagoniste dans le pétrin, jamais l'en sortir.
- À partir du premier renversement, le protagoniste agit : il tend des pièges, il ne fait plus que subir.
- Un épisode qu'on peut supprimer sans rien changer fusionne avec son voisin.

## Étape 4 : les scripts

Écris chaque épisode à l'envers : sa dernière image d'abord, puis son hook, puis ce qui les relie.

### L'anatomie d'un épisode

| Temps (pour 60 s) | Bloc | Ce qui s'y passe |
| --- | --- | --- |
| 0 à 3 s | Hook | État ordinaire, rupture visible, question |
| 3 à 15 s | Situation | Qui, où, quel enjeu : montré dans le conflit, jamais expliqué |
| 15 à 45 s | Escalade | 2 ou 3 battements ; à chacun, celui qui domine change ou enfonce le clou |
| 45 à 55 s | Bascule | Le coup de l'épisode : une révélation, un paiement ou une humiliation plus grave |
| 55 à 60 s | Cliffhanger | Coupe sur l'image ou la réplique qui précède la réponse |

Pour une autre durée, garde les proportions. Le hook reste à 3 secondes.

### Le hook

**[État ordinaire] + [Rupture soudaine] + [Question sans réponse]**, en 3 secondes.

| Temps | Élément | Règle |
| --- | --- | --- |
| 0 à 1 s | État ordinaire | Un geste banal, lisible sans contexte |
| 1 à 3 s | Rupture | Un événement visible qui renverse le statut de quelqu'un |
| À 3 s | Question | Ce que le spectateur se demande maintenant. Elle naît de l'image ; si une réplique la formule, elle fait 8 mots au plus et suit aussitôt |

- La rupture se voit. Une vidéo peut montrer une gifle, pas « elle se sentit trahie ».
- Test du son coupé : le hook doit se comprendre sans le son.
- La réponse est retenue jusqu'à la bascule de l'épisode, ou plus loin.
- **Hook d'ouverture** (épisode 1) : il doit accrocher quelqu'un qui n'a rien vu. C'est l'image qui vend toute la série : écris-en trois, garde le plus fort, donne les deux autres en variantes.
- **Hook de reprise** (tous les autres épisodes) : l'état ordinaire est la dernière image de l'épisode précédent ; la rupture est une réponse au cliffhanger que personne n'attendait ; et cette réponse pose une question plus grave.

Banque de ruptures visibles :

| Famille | Exemples |
| --- | --- |
| L'argent | Alerte bancaire, carte refusée puis carte noire, mallette ouverte, facture déchirée |
| Les papiers | Test ADN, testament, contrat, lettre de renvoi, acte de naissance |
| Le corps | Gifle, genou à terre, évanouissement, main qui retient un poignet |
| Les objets | Bague, bracelet, clé, photo, téléphone déverrouillé |
| Les entrées | La porte s'ouvre, le convoi s'arrête, celui qu'on croyait parti revient |
| Le public | Devant la famille réunie, au mariage, en réunion, au marché |

### Montrer, pas dire

| Ce qu'on ne peut pas filmer | Ce qu'on filme |
| --- | --- |
| Elle est triste | Elle retire son alliance et la pose sur la table |
| Il est riche en secret | Le vigile qui l'a chassé se met au garde-à-vous quand le convoi arrive |
| Elle a été trahie | La photo de sa sœur est le fond d'écran du téléphone de son mari |
| Il regrette | Il ramasse un par un les morceaux de la photo qu'il a déchirée |
| Le temps a passé | Même portail, autre voiture, et « 3 ANS APRÈS » ajouté au montage |
| Elle pense que… | Elle le dit à l'allié, ou enregistre un message vocal qu'elle n'envoie pas |

### Les dialogues

- Une réplique attaque, se défend ou révèle. Elle n'explique jamais.
- 12 mots au plus par réplique, une idée par réplique. Une tirade autorisée par bloc de 10 épisodes, pour un grand paiement.
- Budget : 80 à 95 mots de dialogue pour 60 secondes (60 à 70 pour 45 s, 120 à 140 pour 90 s). On parle dans presque chaque plan : après le hook, jamais plus de 4 secondes de suite sans parole. Au-delà de 95 mots, les répliques débordent des plans.
- Le passé arrive dans une attaque : « Tu oses revenir après ce que tu as fait à ma mère ? » raconte dix ans en une ligne.
- Chaque épisode a sa **phrase qui gifle** : la réplique qu'on cite en commentaire.
- Dans les 10 premières secondes de l'épisode 1, une réplique d'attaque dit la situation en clair, pour celui qui arrive sans rien savoir : « C'est lui ? Il revient de France en sandales ? »
- Chaque personnage a sa voix (voir sa fiche). Si deux répliques peuvent s'échanger entre deux personnages sans que ça se remarque, réécris.
- Le secret n'est jamais dit en clair avant l'épisode prévu par son calendrier.
- Les prénoms sont prononcés dans les deux premiers épisodes, pour que le spectateur les retienne.
- Pas de voix off, sauf demande : l'allié est là pour que le protagoniste parle.
- Si l'utilisateur veut des répliques dans une langue locale, écris-les seulement si tu la maîtrises, et signale-les pour relecture par un locuteur.

### Le paiement

C'est le plaisir central du genre : celui qui a humilié est humilié à son tour. Un paiement réussi a trois temps : le coupable se croit vainqueur, la preuve tombe devant témoins, on reste sur son visage qui se défait. Plus la dette était publique, plus le paiement l'est. Ne paie jamais tout d'un coup : la plus grosse dette attend la fin. Et un paiement ne ferme jamais un épisode : garde les dernières secondes pour ouvrir la question suivante.

### Le cliffhanger

Tous les épisodes finissent sur un cliffhanger, sans exception. À la dernière seconde, le spectateur doit se dire : « il me faut la suite ». Seul le tout dernier épisode d'une histoire bouclée ferme les comptes, et il garde 3 secondes qui rouvrent une porte.

Le test, à passer sur chaque fin d'épisode :

1. **La question** : écris en une phrase ce que le spectateur se demande devant la dernière image. Si la phrase ne vient pas, ce n'est pas un cliffhanger.
2. **L'urgence** : la réponse est à quelques secondes (un geste commencé, une porte qui s'ouvre, une question posée), pas « un jour ».
3. **L'enjeu** : la réponse change le sort de quelqu'un qu'on suit.
4. **La coupe** : rien après. Ni réponse, ni réplique qui conclut, ni sourire satisfait, ni sortie tranquille.

Les fausses fins, à réécrire : l'épisode finit sur une réponse (« Votre voiture est prête, patron. » « Pas ce soir. » : il fallait couper sur « patron », avant la réponse), sur un paiement terminé (le méchant est humilié, et rien ne s'ouvre), ou sur une ambiance. Le remède est presque toujours le même : ramène dans les 5 dernières secondes la première image de l'épisode suivant (l'enveloppe, la porte, la main) et coupe dessus.

Coupe avant la fin de la réaction. La dernière image doit se lire à l'arrêt : c'est la vignette de l'épisode suivant. Varie les types, jamais deux fois le même de suite :

1. **La révélation coupée** : l'enveloppe s'ouvre, on voit son visage, pas le papier.
2. **L'entrée** : la porte s'ouvre sur la dernière personne attendue.
3. **La menace suspendue** : la main se lève, le doigt est sur « envoyer ».
4. **Le choix impossible** : le stylo au-dessus du contrat, deux mains tendues.
5. **Le pouvoir qui bascule** : les gardes s'inclinent devant la mauvaise personne.
6. **Le témoin caché** : quelqu'un a tout filmé.
7. **La phrase qui change tout** : « Je suis ta mère. » Coupe.
8. **Le compte à rebours** : la cérémonie commence dans une heure.

### Écrire pour la vidéo IA

- En vertical, les visages portent tout : surtout des gros plans (GP) et des plans moyens (PM), un plan large (PL) par épisode au plus, pour situer.
- Une action par plan, des plans de 2 à 5 secondes. Chaque ligne d'action du script est un plan : elle commence par le temps et le cadre.
- Un seul personnage qui parle par plan, deux visages nets par plan au plus : les autres sont hors champ, de dos ou flous. Une dispute à trois se filme en champ-contrechamp, pas dans un cadre unique.
- Le plan le plus important de chaque scène est le visage de celui qui encaisse. Prévois-le.
- Ce qui s'affiche sur un écran ou un papier (message, test, vidéo-preuve) s'ajoute au montage : note-le « à ajouter au montage », trois mots au plus en capitales pour un texte. Filme surtout le visage de celui qui lit ou regarde. Sans image de référence, les modèles vidéo écrivent souvent faux.
- À éviter, parce que ça rate souvent : foules nettes, bagarres chorégraphiées, miroirs, gestes de mains complexes en gros plan.
- Une tenue par personnage et par journée de l'histoire, notée dans le script quand elle change.

### Format d'un script

```
ÉPISODE N · « Titre » · durée · Balise
Personnages (nombre) : …
Lieu : … (et les tenues si elles changent)
Reprise : la dernière image de l'épisode précédent, en une ligne

HOOK (0:00 à 0:03)
  État ordinaire : …
  Rupture : …
  Question : ce que le spectateur se demande à la seconde 3
  Variantes (épisode 1 seulement) : B. … · C. …

SCÈNE
  [0:03] CADRE. Action visible, au présent.
  [0:07] CADRE. PERSONNAGE (intention) : « Réplique. »
  …

BASCULE (vers 0:45)
  …

CLIFFHANGER (0:55 à 1:00) · type : …
  Dernière image : …
  Question qui fait enchaîner : ce que le spectateur veut savoir tout de suite

Phrase qui gifle : « … »
Graines plantées : …
Dettes : ouvertes … · payées …
```

### Les prompts vidéo de l'épisode

Le script dit ce qui se passe. Le prompt vidéo est le texte que l'utilisateur colle dans l'IA vidéo : il décrit l'épisode seconde par seconde. Chaque script est donc suivi de ses prompts vidéo, sans attendre qu'on les demande.

- **Les clips.** Un épisode de 60 s se génère en 2 clips de 30 secondes (le maximum de Seedance 2.5), coupés entre deux plans, avec 9 plans au plus par clip. Garde 3 secondes sans parole à la fin de chaque clip : les répliques arrivent souvent 1 à 3 secondes plus tard qu'écrit, et sans cette marge la dernière est coupée. Pour une autre durée d'épisode, garde des clips de 30 s.
- **Seconde par seconde.** Dans chaque clip, le temps repart de 0. Chaque plan a son début et sa fin ; chaque geste, chaque regard et chaque réplique a son temps (« At 4.6s… », « 7.0–9.4s… »). Les plans se suivent sans trou et le dernier temps est la durée du clip. Une réplique tient dans son plan, à 2,5 mots par seconde au plus.
- **Complet et autonome.** Chaque prompt se colle seul : il répète les références, le look, les personnages, les places et les règles. Jamais « comme avant ». Après une correction, redonne le prompt entier.
- **En anglais, répliques dans la langue du drama** : mot pour mot celles du script, chacune dite une seule fois, avec son temps, celui qui parle et la manière de la dire.
- **Des voix qui disent les bons mots.** Écris dans SOUND, mot pour mot, en adaptant la langue : « Every spoken line is in French, exactly the words in quotes; nobody speaks any other language. Voices: clear, well-articulated French at an unhurried pace, clean close dialogue recording, dry, no echo. » Ne demande jamais d'accent : l'IA déforme alors les mots. Écris des phrases complètes avec des mots courants. L'IA vidéo rate certains mots français, même bien écrits (« valises » est sorti « valais », « refoulé » « refusé », « renvoyé » « roussé ») : un mot mal dit deux fois ne se retente pas, il se remplace par un mot plus courant ou une autre tournure (« je me suis fait expulser de France »).
- **Les références** portent leur nom de fichier (`@char_khady`, `@loc_cour_rama`). Pour chacune, dis quoi prendre et quoi ignorer : le visage dans la vue de gauche de la planche, la tenue dans les deux autres, jamais le visage flouté ni le fond gris. Si la tenue de l'épisode n'est pas celle de la planche, écris-le. Si un visage dérive d'un clip à l'autre, joins aussi la photo d'identité du personnage (`@face_khady`) et écris que le visage vient d'elle.
- **L'ordre du prompt** : une phrase qui résume le clip (durée, format, ce qui arrive) ; à partir du 2e clip, « Opens mid-situation: » avec l'état exact où le clip précédent s'arrête ; REFERENCES ; LOOK (la lumière sur la 1re ligne, les objectifs sur la 2e) ; CHARACTERS (caractère et voix de chacun) ; une règle par objet qui compte (bague, carnet) ; WHERE EVERYONE IS (qui est où, vu de quel côté de la caméra, et ce qu'il y a derrière chacun) ; SHOTS ; SOUND (« No music and no score. », car une musique générée change à chaque clip : une seule musique se pose sur tout l'épisode au montage ; l'ambiance ; la liste des répliques avec leurs temps) ; KEEP CONSISTENT (8 à 12 lignes sur ce que le modèle casse souvent).
- **Chaque plan** dit, dans cet ordre : le temps, le cadre et l'objectif, qui est dans l'image, les gestes minutés, la réplique minutée, BACKGROUND (ce qu'on voit derrière), « Hard cut. »
- **Les raccords.** Les clips d'un épisode se posent bout à bout au montage. Le clip suivant s'ouvre sur un autre cadre que la dernière image du précédent : ça se monte comme une coupe normale. Même lieu et même moment, mêmes phrases copiées mot pour mot d'un clip à l'autre : la lumière, la ligne de chaque personnage, la consigne des voix, l'ambiance. Suis chaque objet : là où il est à la fin d'un clip, il y est au début du suivant.
- **Le cliffhanger.** Le dernier clip de l'épisode finit sur la dernière image du script : « THE VERY LAST FRAME OF THE CLIP IS THIS: … », tenue une seconde, sans réponse, sans mot ni sourire après.
- Aucun nom de marque, de personne réelle ni d'œuvre existante dans un prompt.

Livre sous chaque script : un tableau des raccords (dernière image d'un clip, première image du suivant, ce qu'il faut vérifier après génération), puis chaque prompt dans un bloc de code titré « Clip 1A · 0:00 à 0:30 · 30 s ». Dis-le sans détour : l'IA génère chaque clip séparément, donc une voix ou une couleur peut bouger d'un clip à l'autre. Ça se contrôle sur les clips générés, et un clip qui dénote se refait seul.

Si le skill `higgsfield-timed-prompts` est disponible, suis sa méthode pour le détail des plans et des transitions.

## Étape 5 : le contrôle avant livraison

Corrige avant de livrer ; ne livre pas une liste de défauts.

Pour chaque épisode :

1. Hook en trois temps, visible, compréhensible son coupé ; si une réplique le suit, 8 mots au plus.
2. 4 personnages au plus (compte-les).
3. 2 lieux au plus.
4. Le rapport de force ou le secret a bougé.
5. Budget de mots tenu, aucune réplique de plus de 12 mots hors tirade.
6. Cliffhanger : la question du spectateur tient en une phrase, la coupe tombe avant la réponse (ni réplique qui conclut, ni paiement terminé), le type diffère du précédent, la dernière image se lit à l'arrêt.
7. Rien qui rate souvent en vidéo IA. Dans les prompts vidéo : des temps qui se suivent sans trou, un dernier temps égal à la durée du clip, des répliques identiques au script, chaque `@nom` présent dans la bible, la même lumière et les mêmes voix d'un clip à l'autre, un dernier clip qui finit sur l'image du cliffhanger.

Pour la série :

8. Moyenne proche de 3 personnages par épisode, distribution totale dans le tableau de l'étape 2.
9. Renversement à l'épisode 5, plus gros twist à l'épisode 10, puis le même rythme par blocs.
10. Jamais plus de 3 épisodes sans paiement. À la fin, toutes les dettes sont payées, ou reportées exprès et notées.
11. Chaque twist a sa graine au moins deux épisodes avant.
12. Continuité : qui sait quoi, où sont les objets, tenues, blessures.
13. Test de la bande-annonce : mis bout à bout, les hooks des épisodes 1, 5 et 10 racontent la promesse de la série en 10 secondes. Sinon, les temps forts ne sont pas assez visuels.

## Étape 6 : lancer la génération (sur demande)

Les prompts vidéo sont déjà livrés avec chaque script. Si l'utilisateur demande de générer les images et les vidéos :

1. **Le volume d'abord** : épisodes × durée = minutes de vidéo à générer, à multiplier par 1,5 à 2 pour les prises ratées. Ce chiffre, multiplié par le prix à la seconde de son outil, fait le budget.
2. **Les ancres** : pour chaque personnage, d'abord son visage en photo d'identité (prompt 1), à faire valider, puis sa planche en trois vues (prompt 2), générée avec ce visage joint en référence ; et une image par lieu récurrent, vide de personnes, en angle trois quarts. Noms de fichiers stables, réutilisés partout : `@face_khady`, `@char_khady`, `@loc_cour_rama`. Fais-les valider avant toute vidéo.
3. **Le pilote d'abord** : génère l'épisode 1 seul, clip par clip, fais-le valider, puis lance la suite. Teste en 480p (3 crédits la seconde sur Seedance 2.5, contre 7 en 720p et 16 en 1080p), écoute chaque réplique mot par mot, corrige, et ne passe en haute résolution que quand tout est bien dit.
4. **L'accord avant la dépense** : aucune génération vidéo sans avoir annoncé le coût estimé et obtenu un oui clair.
5. **Le contrôle des raccords** : compare la dernière image d'un clip et la première du suivant (lumière, tenues, objets, voix). Un clip raté se refait seul, avec son prompt complet, sans relancer tout l'épisode.

Si le skill `izipub` est disponible, ses gabarits de prompts de personnages et de lieux s'appliquent au point 2.

## Demandes à la carte

Pour ces demandes, ne pose que les questions dont la réponse manque.

| Demande | Ce que tu livres |
| --- | --- |
| Un hook, ou des hooks | 3 variantes en trois temps, classées, avec la question que chacune laisse ouverte |
| Un renversement d'épisode 5 | 3 options, chacune avec la graine à planter avant et ce qu'elle change dans le rapport de force |
| Un cliffhanger de paiement (épisode 10) | 3 options, chacune avec la question qui fait payer et la première image de l'épisode 11 |
| La bible ou la carte seule | Les étapes 1 à 3, sans les scripts |
| Un passage de roman à convertir | La méthode « roman » appliquée au passage, en 1 à 5 épisodes |
| Un épisode à réécrire ou à resserrer | L'épisode repassé par le contrôle de l'étape 5, corrigé |
| Une bande-annonce | 20 à 30 secondes montées à partir des hooks des épisodes 1, 5 et 10 |
| Les prompts vidéo d'un épisode déjà écrit | Ses clips minutés seconde par seconde, sans toucher au script |

## Livraison

Livre dans un document à garder (doc ou fichier, selon ce que l'environnement propose), pas dans le fil de la conversation. Pour une série longue : un document pour la bible et la carte, puis un document par bloc de 10 épisodes. Ordre :

1. **Fiche du drama** : trois titres (un titre-promesse long, comme sur les applis de dramas ; un titre court ; un titre intrigant), la logline, le type, le nombre d'épisodes, les réglages, et l'image-affiche : la seule image qui vend la série.
2. **Moteur** : échelle de statut, secret et calendrier, carnet de dettes, question de série.
3. **Distribution et lieux** : les fiches.
4. **Carte des épisodes**.
5. **Scripts**, chacun suivi de son tableau des raccords et de ses prompts vidéo.
6. **Note de continuité** à la fin de chaque bloc : qui sait quoi, dettes ouvertes et payées, graines plantées et pas encore payées, où sont les objets en jeu, tenues et blessures. Relis-la avant d'écrire le bloc suivant.
7. **Tableau de fidélité**, si c'est un roman.

## Lignes rouges

- Personnages inventés. Aucune personne réelle, connue ou non, même sous un nom voisin.
- Les tropes sont à tout le monde, les œuvres non. Ne reprends ni le titre, ni les noms, ni les scènes d'un roman ou d'un drama existant. Si le roman à adapter n'est pas celui de l'utilisateur, rappelle une fois qu'il faut les droits d'adaptation pour publier ; sans droits, propose une histoire originale dans le même genre.
- Tous les personnages d'une intrigue amoureuse sont adultes. Pas de scène sexuelle explicite.
- La violence se montre par le geste et par le visage de celui qui encaisse, pas par le détail.
- Le méchant l'est par ses actes, jamais par son ethnie, sa religion, sa région ou son handicap.

## Exemple de niveau attendu

À lire pour le niveau de précision, à ne jamais réutiliser tel quel. Type : héritière cachée, 10 épisodes, 5 personnages.

**Titre-promesse** : « Chassée le jour de mon mariage, je suis la fille de l'homme le plus riche du pays »

**Logline** : chassée de son propre mariage par sa belle-mère, une orpheline apprend que l'homme le plus riche du pays la cherche depuis vingt ans : son père.

**Une fiche personnage**

```
KHADY DIENG, 25 ans · protagoniste
Veut : être reconnue comme quelqu'un.   Cache : rien, c'est elle qu'on a cachée.   Faille : pardonne trop vite.
Statut : orpheline chassée → héritière qui dicte ses conditions
Voix : parle bas, phrases courtes ; ne supplie jamais, elle annonce.
Signature visuelle : chignon haut de tresses fines ; le bleu roi est sa couleur.
Prompt 1, le visage : Photorealistic passport-style identity photo of a Senegalese Wolof woman, 25. Head and shoulders, facing the camera straight on, head level, neutral expression, mouth closed, eyes open looking into the lens, both ears visible. Oval face, high cheekbones, soft jawline, full lips. Long thin braids gathered in a high bun. Deep brown skin with warm golden undertones, color-accurate, visible natural skin texture with pores, subtle natural sheen on the forehead and cheekbones, no skin smoothing, no airbrushing, no skin lightening. Small gold stud earrings, neckline of a royal-blue cotton dress. Plain light grey background, even soft frontal light, no shadow on the face or on the background, sharp focus on the eyes, 85mm lens look. No text, no border, no watermark, no document or card around the photo.
Prompt 2, la planche : Photorealistic character sheet of the woman in the attached identity photo: same face, same skin tone, same hair, unchanged. One image with three panels side by side on a plain neutral grey studio background. A Senegalese woman, 25, slender. Long thin braids gathered in a high bun, small gold stud earrings, royal-blue cotton dress, flat leather sandals. Left panel: close-up head-and-shoulders portrait, face sharp and fully visible, identical to the identity photo. Center panel: full-body standing front view from head to feet, face deliberately blurred, outfit sharp. Right panel: full-body standing back view from head to feet. Same person, same outfit and same soft directional light in all three panels, 85mm lens look. Visible natural skin texture, no skin smoothing, no skin lightening. No text, no labels.
```

**Trois lignes de la carte**

| # | Titre | Balise | Hook : la rupture visible | Ce qui change (dette ouverte ou payée) | Personnages | Lieu | Cliffhanger : la dernière image |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | La valise | Hook et mise en place | La main de la mariée s'avance vers l'alliance ; une valise s'écrase à ses pieds | Khady est chassée devant les invités, Idrissa se tait ; un bracelet gravé tombe de la valise. Dettes ouvertes : Rama, Idrissa, Yacine | Khady, Rama, Idrissa, Yacine (4) | Cour de Rama | Un inconnu au téléphone : « Votre père vous cherche depuis vingt ans. » |
| 5 | La gravure | Premier renversement | Yacine, le bracelet au poignet, se jette dans les bras de Babacar : « Papa ! » | Il demande ce que dit la gravure ; Yacine se tait ; depuis la porte, Khady la récite par cœur. Dette de Yacine payée | Khady, Rama, Babacar, Yacine (4) | Salon de Rama | Babacar, à Rama : « Qui a jeté ma fille dehors ? » |
| 10 | Le stylo | Le plus gros twist | Second mariage : la main de Khady s'avance vers le stylo, et le repose | Elle fait écouter à tous le message vocal d'Idrissa : il l'épousait pour les parts de son père. Dette de l'épisode 1 payée | Khady, Idrissa, Babacar, Rama (4) | Salle de cérémonie | Babacar ouvre l'enveloppe du laboratoire : « Ce test dit que tu n'es pas ma fille. » |

**Le script de l'épisode 1**

```
ÉPISODE 1 · « La valise » · 60 s · Hook et mise en place
Personnages (4) : KHADY, RAMA, IDRISSA, YACINE
Lieu : cour de la maison de Rama, jour, tente blanche, invités de dos et flous. Khady en robe de mariée blanche, Yacine en tailleur rouge.
Reprise : aucune (ouverture de série)

HOOK (0:00 à 0:03)
  État ordinaire : GP. La main de Khady, ornée de henné, s'avance vers l'alliance posée sur un coussin.
  Rupture : une valise s'écrase dans la poussière à ses pieds ; l'alliance roule au sol.
  Question : qui chasse la mariée le jour de son mariage, et pourquoi ?
  Variantes : B. Rama jette une liasse de billets au visage de la mariée ; ils retombent sur sa robe blanche. · C. Le stylo de la mariée touche le registre ; la main de Rama arrache la page et la déchire.

SCÈNE
  [0:03] PM Rama, le bras encore tendu. RAMA : « Mon fils n'épousera pas une fille de personne. »
  [0:07] GP Khady. Elle se tourne vers Idrissa. KHADY (bas) : « Idrissa. Dis quelque chose. »
  [0:11] GP Idrissa. Il baisse les yeux et recule d'un pas, derrière sa mère.
  [0:14] PM Rama. RAMA : « Il n'a rien à dire. Ici, c'est moi qui parle. »
  [0:19] GP. Rama arrache le voile de Khady ; il tombe sur la valise.
  [0:22] GP Rama. RAMA : « Pas de père, pas de nom, pas de famille. Dehors. »
  [0:27] PM. Yacine prend le bras d'Idrissa.
  [0:30] GP Yacine. YACINE (souriante) : « Tata Rama a déjà choisi sa belle-fille. »
  [0:34] GP au sol. Khady ramasse la valise, qui s'ouvre : un bracelet d'argent gravé glisse à terre.
  [0:38] GP. Le pied de Yacine se pose sur le bracelet.
  [0:41] GP Khady, vue d'en bas, calme. KHADY : « Un jour, vous me supplierez de rentrer dans cette maison. »
  [0:46] PL. Sous le rire de Rama, Khady franchit le portail sans se retourner.

BASCULE (0:50)
  [0:50] GP téléphone. Il vibre dans sa main, dans la rue. À ajouter au montage : NUMÉRO INCONNU.
  [0:52] GP Khady, téléphone à l'oreille. VOIX D'HOMME (téléphone) : « Mademoiselle Dieng ? Votre père vous cherche depuis vingt ans. »

CLIFFHANGER (0:56 à 1:00) · type : la phrase qui change tout
  Dernière image : GP sur le visage de Khady, immobile. Derrière elle, floue, une voiture noire ralentit.
  Question qui fait enchaîner : qui est ce père, et qui est dans cette voiture ?

Phrase qui gifle : « Un jour, vous me supplierez de rentrer dans cette maison. »
Graines plantées : le bracelet gravé (sous le pied de Yacine), la voiture noire.
Dettes : ouvertes Rama (humiliation publique), Idrissa (son silence), Yacine (le bracelet) · payées aucune
```

**Exemple de prompt vidéo** (ici un extrait de 19 s ; un vrai clip dure 30 s et suit le même modèle)

```
19-second vertical 9:16 clip, the opening of a micro-drama episode: a bride reaches for her ring when a suitcase crashes at her feet; her mother-in-law throws her out in front of the guests and her groom says nothing. Five shots, hard cuts only.

REFERENCES
@char_khady — Khady, 25, the bride. Three-panel character sheet: take her FACE from the left panel only; her build and braided high bun from the other panels. In this clip she wears a white wedding dress and veil, not the blue dress of the sheet. IGNORE the blurred face and the grey background.
@char_rama — Rama, 55, the groom's mother. Face from the left panel; outfit from the other panels. IGNORE the blurred face and the grey background.
@char_idrissa — Idrissa, 28, the groom. Face from the left panel; outfit from the other panels. IGNORE the blurred face and the grey background.
@loc_cour_rama — the courtyard: take the geometry, colours and light. The plate is empty; the white tent, the people and the guests are added.

LOOK
Vertical 9:16. Clean modern digital cinema look, rich saturated colours. Bright midday sun softened by the white tent, soft shadows, shallow depth of field.
Lenses: 50mm for close-ups, 35mm for medium shots.

CHARACTERS
Khady — quiet, dignified, never begs. Voice: low, steady, short sentences.
Rama — hard, sure of herself, plays to the guests. Voice: strong, sharp, fast.
Idrissa — weak, ashamed. He does not speak in this clip.

WHERE EVERYONE IS — fixed for the whole clip
Two camera sides only. Seen from the guests' side: Khady at centre beside a small table with a ring cushion, Rama at screen-right, Idrissa one step behind Rama. Seen from Khady's side: the guests, from behind and out of focus. Behind Khady: the white tent. Behind Rama and Idrissa: the door of the house.

SHOTS
0.0–3.0s — THE VERY FIRST FRAME OF THE CLIP IS THIS: close-up, 50mm, locked: Khady's hand with henna reaches toward a gold ring on a small cushion. At 1.0s a brown suitcase crashes into the dust at her feet. At 1.6s the ring rolls off the cushion onto the ground. Her hand freezes. BACKGROUND: white fabric, out of focus. Hard cut.
3.0–7.0s — Medium shot of Rama, 35mm, locked, her arm still stretched out from the throw. 3.6–6.6s, loud, for all the guests: "Mon fils n'épousera pas une fille de personne." BACKGROUND: the door of the house, Idrissa out of focus behind her. Hard cut.
7.0–11.0s — Close-up of Khady, 50mm, locked. At 7.4s she turns her head toward screen-right. 8.2–10.4s, low, steady: "Idrissa. Dis quelque chose." BACKGROUND: the white tent. Hard cut.
11.0–14.0s — Close-up of Idrissa, 50mm, locked. At 11.6s his eyes drop. At 12.6s he takes one step back, behind his mother's shoulder. He does not speak. BACKGROUND: the door of the house. Hard cut.
14.0–19.0s — Medium shot of Rama, 35mm, slow push-in. 14.6–18.2s, cold, a pause after the first sentence: "Il n'a rien à dire. Ici, c'est moi qui parle." The clip ends on her face. BACKGROUND: the door of the house.

SOUND
No music and no score. Ambience: a wedding courtyard, murmuring guests who fall silent at 1.0s when the suitcase lands. Every spoken line is in French, exactly the words in quotes; nobody speaks any other language. Voices: clear, well-articulated French at an unhurried pace, clean close dialogue recording, dry, no echo. Lines, each spoken exactly once and nothing else: 3.6s Rama "Mon fils n'épousera pas une fille de personne." · 8.2s Khady "Idrissa. Dis quelque chose." · 14.6s Rama "Il n'a rien à dire. Ici, c'est moi qui parle." No added words, interjections, laughter or score.

KEEP CONSISTENT
The clip opens on the hand and the ring, never on a face.
Faces exactly as the left panel of each character sheet; the blurred face is never reproduced.
Khady wears her white wedding dress and veil in every shot.
Places never change: Khady centre, Rama screen-right, Idrissa behind Rama.
Idrissa never speaks. One speaker per shot.
The guests stay out of focus, seen from behind.
The suitcase stays on the ground at Khady's feet.
Every cut is a hard cut; no dissolve, no morph.
No subtitles, no on-screen text.
```
