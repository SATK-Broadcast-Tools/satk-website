## 1 Introduction

voyzSESSION PRO est un logiciel d'enregistrement et de mixage (DAW) pour les productions vocales : voix off et commentaire sur image, doublage, sujets radio, podcasts et livres audio.

Pour les productions sur image, vous chargez une vidéo, enregistrez le texte en synchronisation et exportez le mix final sous forme de fichier audio {{ou directement dans la vidéo ou dans le MXF.}{ou directement dans la vidéo.}} Les productions purement audio comme un podcast, un livre audio ou un sujet radio se passent de vidéo. Elles disposent de l'éditeur de script, de profils de loudness pour la radio, le podcast et le livre audio, ainsi que de formats d'export {{comme MP2, MP3, FLAC et Opus.}{comme WAV, AAC et FLAC. Si vous le souhaitez, vous transférez un projet commencé sur l'iPad vers voyzSESSION PRO sur le Mac ([section 15.9](#k15-9)).}}

### 1.1 Mode Assist et mode Manual

|                   | Mode Assist                                                                     | Mode Manual                                                |
|-------------------|---------------------------------------------------------------------------------|------------------------------------------------------------|
| Destiné à         | Comédiens voix off, journalistes et monteurs sans connaissances en technique du son | Ingénieurs du son et mixeurs                           |
| Qui mixe          | L'automatisme (AUTO MIX)                                                        | Vous-même, avec toutes les fonctions d'une DAW professionnelle                   |
| Usage typique     | Enregistrement et livraison rapide                                              | Montage et mixage fin                                      |
| Résultat          | Mix conforme à la norme de loudness choisie, d'un simple clic                   | Contrôle total des réglages, {{des plug-ins}{des modules de traitement}} et de l'automation |

Ce que l'AUTO MIX calcule en mode Assist, le mode Manual le reprend comme point de départ. Vous pouvez enregistrer dans les deux modes.

### 1.2 Configuration requise

{{|                        | Recommandé                                              | Minimum                                             |
|------------------------|---------------------------------------------------------|-----------------------------------------------------|
| Mac                    | Puce Apple (M1 ou plus récente)                         | Mac Intel avec AVX2 et FMA (fonctionne, déconseillé)            |
| Système d'exploitation | macOS 14 Sonoma ou ultérieur                            | macOS 14 Sonoma                                     |
| Mémoire vive           | 32 Go pour des projets de plus de 30 minutes avec vidéo 4K | 16 Go                                            |
| Stockage               | SSD                                                     | 5 Go libres, plus l'espace pour les fichiers du projet |
| Audio                  | Interface audio avec micro et casque                    | Micro intégré ou micro USB                          |

Sur les Mac Intel et avec moins de 16 Go de mémoire vive, l'app affiche une seule fois, au premier lancement, une remarque sur le matériel. Le pilote audio pour l'enregistrement à distance nécessite macOS 13, la caméra virtuelle macOS 12.3. Ces deux conditions sont remplies avec macOS 14. Sur les Mac Intel, l'app nécessite un processeur avec AVX2 et FMA. Tous les Mac Intel pour lesquels Apple propose macOS 14 en disposent ; sur les autres processeurs, l'app affiche un avertissement et ne démarre pas. La transcription dans l'éditeur de script prend nettement plus de temps sur les Mac Intel que sur les Mac dotés d'une puce Apple.

}{|                        | Recommandé                           | Minimum                                  |
|------------------------|--------------------------------------|------------------------------------------|
| iPad                   | iPad avec puce M                     | tout iPad compatible avec iPadOS 26      |
| Système d'exploitation | iPadOS 26 ou ultérieur               | iPadOS 26                                |
| Stockage               | 5 Go libres                          | L'espace pour les fichiers du projet, plus environ 720 Mo pour le modèle vocal |
| Audio                  | Interface audio avec micro et casque | Micro intégré ou micro USB               |

Le modèle vocal n'est nécessaire que pour la transcription ([section 5.2](#k5-2)). L'app fonctionne en plein écran et à l'horizontale. Si votre iPadOS autorise une fenêtre plus petite, toute l'interface est réduite avec elle.

}}{{### 1.3 Installation

1.  Téléchargez la version actuelle (`voyzsession-<version>.dmg`) sur pegelwerk.com.
2.  Ouvrez le DMG et faites glisser voyzSESSION PRO dans le dossier Applications. La caméra virtuelle ne fonctionne que si l'app s'y trouve.
3.  Lancez l'app. macOS demande l'accès au micro. Autorisez-le, sinon aucun enregistrement n'est possible.
4.  À la première ouverture du prompteur, macOS demande l'accès à la reconnaissance vocale. Autorisez-le aussi, pour que le texte puisse suivre votre voix.

L'app signale les nouvelles versions par le badge UPDATE dans la barre d'en-tête.

}{### 1.3 Installation

1.  Téléchargez voyzSESSION PRO dans l'App Store.
2.  Ouvrez l'app. iPadOS demande l'accès au micro. Autorisez-le, sinon aucun enregistrement n'est possible.
3.  À la première ouverture du prompteur, iPadOS demande l'accès à la reconnaissance vocale. Autorisez-le aussi, pour que le texte puisse suivre votre voix.

Les nouvelles versions arrivent par l'App Store.

}}{{### 1.4 Licence et période d'essai

Au premier lancement s'ouvre la fenêtre « voyzSESSION PRO - Licence ». Elle propose deux chemins côte à côte : à gauche **Essai gratuit de 7 jours**, à droite **Déjà une licence ?** pour la connexion. En dessous se trouve la case du contrat de licence. Vous la rouvrez à tout moment avec **Licence...** dans le menu de l'app ou avec le badge de licence de la barre d'en-tête.

Cochez d'abord **J'accepte le contrat de licence**. Sans cette case, ni l'essai ni la connexion ne démarrent ; l'app met alors en évidence la ligne de la case. **Lire le contrat de licence** affiche le contrat dans l'app ; vous le retrouvez ensuite sous **Contrat de licence...** dans le menu de l'app. Une fois l'accord donné, la case disparaît et la fenêtre indique la version acceptée du contrat.

**Essai :** **Démarrer l'essai** débloque toutes les fonctions pendant 7 jours, sans adresse e-mail et une fois par Mac. Une adresse pour les actualités est facultative et nécessite sa propre case. Un badge dans la barre d'en-tête indique les jours restants.

**Connexion** après l'achat, sans mot de passe :

1.  Saisissez l'adresse e-mail de votre achat et cliquez sur **Envoyer le code**.
2.  Saisissez le code à 6 chiffres reçu par e-mail et cliquez sur **Se connecter**. Vous pouvez aussi cliquer sur le lien de l'e-mail.

Si vous avez une clé de licence, au premier lancement cliquez sous **Déjà une licence ?** sur **Ou collez la clé de licence de l'e-mail d'achat...** (le lien de l'e-mail d'achat ouvre le champ de lui-même), collez-la sous **Clé de licence** ou faites glisser le fichier `license.lic` sur la fenêtre, puis cliquez sur **Activer**.

Le Mac vérifie la licence automatiquement en ligne et a besoin pour cela d'une connexion Internet au moins une fois tous les 90 jours. Avec un abonnement, il doit en outre être en ligne une fois après chaque renouvellement, donc environ une fois par mois pour l'abonnement mensuel ; sans connexion, l'app continue de fonctionner trois jours, ensuite seul l'export est bloqué. L'enregistrement, le montage et le mixage ne nécessitent pas d'Internet. **Vérifier en ligne** lance la vérification immédiatement. **Déconnecter ce Mac** libère la licence pour un autre Mac. Le Mac a besoin d'une connexion Internet pour cela ; si le serveur de licences est injoignable, la session reste ouverte sur ce Mac. **Acheter une licence** mène à la boutique ; pour un abonnement, le bouton s'appelle **Gérer l'abonnement**.

**Mac sans Internet :** avec une licence perpétuelle ou un abonnement annuel, vous pouvez activer un Mac qui n'est jamais connecté.

1.  Dans la fenêtre de licence, cliquez sur **Activer sans Internet...**, puis sur **Enregistrer la demande...**.
2.  Transférez le fichier sur un ordinateur connecté à Internet, ouvrez [pegelwerk.com/offline](https://pegelwerk.com/offline), choisissez le fichier et confirmez avec le code reçu par e-mail. Enregistrez ensuite le fichier de licence.
3.  Sur le Mac sans Internet, ouvrez le fichier de licence avec **Ouvrir la licence...** ou faites-le glisser sur la fenêtre de licence.

Avec une licence perpétuelle, le fichier de licence n'expire pas. Avec un abonnement annuel, il est valable jusqu'à la fin de la période payée ; après chaque renouvellement, procurez-vous-en un nouveau de la même façon, l'app vous le rappelle. **Libérer ce Mac...** libère la licence pour un autre Mac : sans Internet, l'app enregistre un fichier de libération que vous envoyez sur la même page web. L'abonnement mensuel et la période d'essai nécessitent Internet.

À la fin de la période d'essai, l'app continue d'ouvrir des projets, de lire et d'enregistrer ; la sauvegarde du projet et l'export sont bloqués jusqu'à ce que vous vous connectiez ou activiez une licence. Il en va de même lorsque le Mac n'a pas pu vérifier la licence en ligne à temps. Lorsqu'un abonnement a expiré, seul l'export est bloqué ; la sauvegarde du projet reste possible. La copie de récupération continue dans tous les cas, votre travail n'est pas perdu.

}{### 1.4 Abonnement et fonctions gratuites

Vous pouvez enregistrer et monter sans abonnement, sans limite de durée. Le mixage et son export nécessitent un abonnement.

| Sans abonnement | Avec abonnement |
|-----------------|-----------------|
| Enregistrement, aussi sur plusieurs pistes et avec une interface | **AUTO MIX** |
| Chargement d'une vidéo, prompteur | **MIXER** avec tous les modules de traitement, y compris la réduction de bruit |
| Lecture et écoute | Export du mix sous forme de fichier audio ou de vidéo |
| Toutes les fonctions de montage, y compris l'éditeur de script avec transcription | Export de stems et de pistes traitées |
| Pistes montées et régions isolées sous forme de fichiers, sans traitement du son | |
| Transfert du projet vers le Mac | |

Les touches **AUTO MIX**, **MIXER** et **EXPORT** sont toujours visibles. Sans abonnement, la page **Abonnement** s'ouvre ; l'action que vous avez demandée se poursuit ensuite. Vous y choisissez un abonnement annuel ou mensuel. Le paiement passe par votre compte Apple. Si l'App Store propose une période d'essai, elle est indiquée sur cette page.

- **Exporter sans abonnement :** touchez **EXPORT**, puis **Exporter les pistes montées sans traitement**. Vous obtenez pour chaque piste un fichier WAV avec vos coupes, vos fondus et votre correction de clip gain.
- **Gérer l'abonnement :** Réglages \> **Abonnement...** affiche l'état de votre abonnement et mène à sa gestion. **Restaurer les achats** récupère un abonnement existant sur un nouvel iPad.
- **Si l'abonnement prend fin,** tous vos projets sont conservés. Vous pouvez toujours les ouvrir, les lire et les monter, même ceux dont le mix est terminé.

}}## 2 L'interface

La fenêtre principale se compose de trois zones fixes : en haut la barre d'en-tête, au milieu la zone de travail et en bas la barre de transport avec les boutons de lecture et d'enregistrement. La zone de travail affiche toujours la timeline ; au-dessus, vous affichez la vidéo, le prompteur et l'éditeur de script selon vos besoins. Entre la zone de travail et la barre de transport, la barre de navigation peut être affichée.

{{}{### 2.9 Gestes tactiles

| Geste | Effet |
|-------|-------|
| Toucher | Sélectionner, actionner une touche, placer la tête de lecture |
| Appui long (environ une demi-seconde) | Ouvre le menu contextuel, par exemple sur les régions, les en-têtes de piste, les marqueurs, les modules de traitement et des touches comme **REC** et **PRE** |
| Double appui | Saisir ou réinitialiser une valeur, supprimer un marqueur |
| Glisser avec un doigt | Déplacer une région, tracer une plage, bouger un réglage |
| Glisser avec deux doigts | Faire défiler la timeline |
| Écarter ou rapprocher deux doigts | Zoomer : à l'horizontale sur le temps, à la verticale sur la hauteur des pistes |

Lorsque vous appuyez sur une touche verrouillée, elle en indique la raison.

**Régions dans la timeline :** faire glisser une région la déplace, où que vous la saisissiez. Touchez une région pour afficher ses poignées ([section 6.1](#k6-1)).

**Avec un clavier, une souris ou un trackpad :** si vous connectez un clavier, les raccourcis de ce manuel s'appliquent ([annexe A](#anhang-a)). Avec une souris ou un trackpad, le clic droit correspond à l'appui long.

}}### 2.1 Barre d'en-tête

Les éléments de gauche à droite :

| Élément                   | Fonction                                                                                                                               |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
{{| FICHIER                   | Nouveau projet, Ouvrir, Récents, Enregistrer, Enregistrer sous, Modèles ([chapitre 15](#k15))                                          |}{| Trois traits              | Menu principal avec Édition, Affichage, Réglages et les informations sur l'app ([section 2.5](#k2-5)) |
| FICHIER                   | Nouveau projet, Ouvrir, Récents, Enregistrer, Enregistrer sous, Modèles, transfert vers le Mac ([chapitre 15](#k15)) |}}
| PROJET...                 | Réglages du projet : fréquence d'échantillonnage, fréquence d'images, timecode de début, profil, style de mixage                      |
| {{Nom du projet avec flèche}{Symbole de liste avec flèche}} | Vos **sessions** : passer d'un projet à l'autre ([section 15.4](#k15-4)) |
| VIDÉO, PROMPTEUR, SCRIPT  | Afficher ou masquer la vidéo, le prompteur et l'éditeur de script au-dessus de la timeline ([section 2.2](#k2-2))                      |
| MIXER                     | Superposer la table de mixage à la fenêtre principale ([section 2.2](#k2-2))                                                       |
| MÉDIAS                   | Afficher ou masquer le chutier de médias                                                                                                  |
| OUVRIR VIDÉO              | Ouvrir une vidéo. Lorsqu'une vidéo est chargée, un x apparaît à côté pour la retirer. Le retrait peut être annulé.                    |
| NIVEAU                   | Contrôle de niveau du micro                                                                                                            |
| A/V...                    | Réglages audio et vidéo (interface, entrée et sortie)                                                                                  |

{{Vous ouvrez le manuel via le menu de l'app : voyzSESSION PRO \> Manuel (Cmd+Shift+/). Il est intégré à l'app et fonctionne sans connexion Internet.

Pendant la période d'essai, un badge portant la mention ESSAI indique les jours restants. Lorsqu'une nouvelle version existe, un badge UPDATE apparaît et mène à la page de téléchargement.

}{Vous ouvrez ce manuel dans le menu principal avec **Manuel**. Il est intégré à l'app et fonctionne sans connexion Internet.

}}### 2.2 Vidéo, prompteur et éditeur de script

Au-dessus de la timeline se trouvent jusqu'à trois zones. Vous affichez ou masquez chacune séparément : avec **VIDÉO**, **PROMPTEUR** et **SCRIPT** dans la barre d'en-tête ou dans le menu Affichage (Cmd+1, Cmd+2, Cmd+3). Un bouton bleu indique que la zone est affichée. La timeline reste toujours visible.

| Affiché                               | Disposition                                                             |
|---------------------------------------|-------------------------------------------------------------------------|
| Rien                                  | Uniquement la timeline, sur toute la hauteur                            |
| Une zone                              | Sur toute la largeur                                                    |
| Prompteur ou éditeur de script et vidéo | Texte à gauche, vidéo à droite                                          |
| Prompteur et éditeur de script         | L'un au-dessus de l'autre, le prompteur en haut. Avec la vidéo, tous deux à gauche |

- Faites glisser le séparateur au-dessus de la timeline vers le haut pour agrandir la timeline, vers le bas pour avoir plus de place au-dessus.
- Faites glisser le séparateur entre le texte et la vidéo vers la droite pour plus de texte, vers la gauche pour une vidéo plus grande. La vidéo ne devient jamais plus large que l'image à cette hauteur ; pour une image plus grande, donnez-lui plus de hauteur.
- Un double-clic sur un séparateur rétablit la répartition automatique.
- Le projet enregistre les zones affichées et la position des séparateurs. Un nouveau projet affiche la vidéo et le prompteur.

**MIXER** superpose la table de mixage à la fenêtre principale. Un nouveau clic sur **MIXER** ou un clic sur **VIDÉO**, **PROMPTEUR** ou **SCRIPT** la ferme.

### 2.3 Barre de transport

{{- **À gauche :** Annuler et Rétablir, un interrupteur à bascule pour le zoom de l'axe temporel et un autre pour la hauteur des pistes.
- **Au centre :** }{La barre de transport comporte deux rangées. Celle du haut sert à enregistrer et à lire, celle du bas à monter et à exporter.

- **En haut à gauche :** }}\|\<\< (au début), retour rapide, **PLAY/STOP**, **REC**, **LOOP**, avance rapide, \>\>\| (à la fin). Une brève pression sur une touche de défilement saute d'1 seconde, un appui maintenu fait défiler à vitesse croissante jusqu'à 32 fois la vitesse normale.
- {{**Compteur de position :**}{**En haut au centre, compteur de position :**}} affiche la position actuelle, en rouge pendant l'enregistrement, en vert pendant la lecture. Après un clic, vous pouvez saisir une position. Par clic droit, vous choisissez l'affichage en timecode, en minutes:secondes ou en samples.
- {{**Groupe d'enregistrement :**}{**En haut à droite, groupe d'enregistrement :**}} **V-PUNCH** (punch par reconnaissance vocale), **PRE** (pre-roll avant l'enregistrement, 0 à 10 secondes) et **POST** (post-roll après le punch-out).
{{- **À droite :** le sélecteur}{- **En bas à gauche :** Annuler et Rétablir, la grille ([section 6.5](#k6-5)), **SHUFFLE** ([section 6.3](#k6-3)) et la vitesse de lecture.
- **En bas à droite :** le sélecteur}} **ASSIST \| MANUAL**, la touche du style de mixage (elle affiche le style actif, par exemple **REPORTAGE** ou **TRAILER**, [section 7.1](#k7-1)), le bouton **AUTO MIX** (uniquement en mode Assist) et **EXPORT**.

{{Sous les boutons se trouve une ligne d'information}{Dans la rangée du bas, entre les touches, se trouve une ligne d'information}} dans laquelle l'app indique l'opération en cours, par exemple « Rendu du mix... ». Les messages de réussite s'affichent en vert. Si **AUTO MIX** s'allume en bleu, le mix enregistré ne correspond plus au projet et doit être recalculé.

**Vitesse de lecture :** le bouton à droite de **SHUFFLE** indique la vitesse de lecture, **1x** par défaut. Un clic ouvre les paliers de **0.5x** à **3x** ; les mêmes se trouvent sous Affichage \> **Vitesse de lecture**. La hauteur reste inchangée. Vous écoutez ainsi de longues interviews plus vite ou vérifiez un passage plus lentement. La vitesse ne concerne que la lecture : l'export, le bounce et l'enregistrement se font toujours à vitesse normale. Pendant un enregistrement, avec une piste armée, pendant l'écoute d'une entrée et {{quand l'ordinateur ne suit pas}{quand l'iPad ne suit pas}} (alors jusqu'à l'arrêt, avec un avis), la lecture se fait à 1x ; le bouton passe alors au gris. La réduction de bruit suit la vitesse choisie. Le compteur, la tête de lecture et l'image montrent l'endroit que vous entendez. La vitesse est enregistrée avec le projet.

### 2.4 Barre de navigation

Vous affichez et masquez la barre de navigation via Affichage \> Barre de navigation. Elle représente tout le projet par sa forme d'onde. Un clic saute à l'endroit choisi. Un cadre marque la partie visible de la timeline, que vous pouvez déplacer {{avec la souris}{avec le doigt}}.

À gauche, vous saisissez **START**, **FIN** et **DURÉE** de la plage. À droite se trouvent les boutons des marqueurs : **MK +** pose un marqueur, les boutons **MK** avec flèche sautent au marqueur précédent ou suivant, **MARKER** affiche tous les marqueurs et chapitres pour les atteindre et place un chapitre à la tête de lecture ([section 12.5](#k12-5)). Un projet peut contenir jusqu'à 999 marqueurs.

{{### 2.5 Barre des menus}{### 2.5 Menu principal et menu Fichier

Le menu principal (trois traits en haut à gauche) contient les menus Édition, Affichage et Réglages. Vous ouvrez le menu Fichier avec **FICHIER**. Les raccourcis s'appliquent lorsqu'un clavier est connecté.}}

| Menu            | Commande                                                                                     | Raccourci           |
|-----------------|----------------------------------------------------------------------------------------------|---------------------|
{{| voyzSESSION PRO | À propos de pegelWERK voyzSESSION PRO..., Stream Deck : installer le plug-in..., Stream Deck : charger une disposition | |
| voyzSESSION PRO | Manuel                                                                                       | Cmd+Shift+/         |
| voyzSESSION PRO | Afficher le journal dans le Finder                                                           |                     |
| voyzSESSION PRO | Quitter pegelWERK voyzSESSION PRO                                                            | Cmd+Q               |
}{| Menu principal  | Manuel                                                                                       | Cmd+Shift+/         |
| Menu principal  | À propos de pegelWERK voyzSESSION PRO...                                                     |                     |
}}| Fichier | Nouveau projet vide | Cmd+N |
| Fichier | Nouveau projet avec piste voix, Nouveau depuis un modèle ([chapitre 15](#k15)) |  |
| Fichier | Ouvrir un projet... | Cmd+O |
| Fichier | Récents |  |
| Fichier | Enregistrer | Cmd+S |
| Fichier | Enregistrer sous... | Cmd+Shift+S |
| Fichier | Revenir à la version enregistrée, Revenir à une sauvegarde ([chapitre 15](#k15)) |  |
| Fichier | Enregistrer l'actuel comme modèle... ([chapitre 15](#k15)) |  |
{{| Fichier         | Importer un AAF... ([section 3.5](#k3-5))                                                    |                     |
}{| Fichier | Transférer vers le Mac... ([section 15.9](#k15-9)) |  |
}}| Fichier | Importer un projet Hindenburg... ([section 3.5](#k3-5)) | |
| Fichier         | Reconformation... ([section 6.13](#k6-13))                                                        |                     |
| Fichier         | File d'export... ([section 12.9](#k12-9))                                                    |                     |
| Édition         | Annuler, Rétablir                                                                            | Cmd+Z, Cmd+Shift+Z  |
| Édition         | Historique des annulations                                                                   |                     |
| Édition         | Couper, Copier, Coller                                                                       | Cmd+X, Cmd+C, Cmd+V |
| Édition         | Supprimer                                                                                    | Suppr ou retour arrière |
| Édition         | Supprimer et décaler, Insérer du temps                                                       |                     |
| Édition         | Tout sélectionner                                                                            | Cmd+A               |
| Édition         | Positionner..., Verrouiller la position, Placer le point de synchro à la tête de lecture     |                     |
| Édition         | Aimanter à la grille (activé/désactivé)                                                      |                     |
| Édition         | Biper, Déguiser la voix, Biper des mots... ([section 6.14](#k6-14))                           |                     |
| Affichage       | Vidéo, Prompteur, Éditeur de script (activé/désactivé) ([section 2.2](#k2-2))                | Cmd+1, Cmd+2, Cmd+3 |
| Affichage       | Barre de navigation (activée/désactivée) ([section 2.4](#k2-4))                              |                     |
| Affichage       | Courbe de loudness (activée/désactivée) ([section 12.12](#k12-12))                           |                     |
{{}{| Affichage       | Chapitres ([section 12.5](#k12-5))                                                     | Cmd+Shift+K         |
}}| Affichage       | Zoom avant, Zoom arrière                                                               | Cmd+=, Cmd+Moins        |
| Affichage       | Zoom sur la sélection, Afficher tout le projet                                         | Z, 0                |
| Affichage | Vitesse de lecture : 0.5x à 3x ([section 2.3](#k2-3)) | |
| Réglages        | Général...                                                                                   | Cmd+,               |
| Réglages        | Audio/vidéo...                                                                               |                     |
| Réglages        | Raccourcis clavier... ([section 15.5](#k15-5))                                               | Alt+K               |
| Réglages        | Fondu enchaîné au chevauchement (activé/désactivé)                                           |                     |
{{| Fenêtre         | Fenêtre cabine                                                                               | Cmd+Shift+B         |
| Fenêtre         | Chapitres                                                                                    | Cmd+Shift+K         |
| Fenêtre         | Fenêtre vidéo                                                                                | Cmd+9               |
| Fenêtre         | Vidéo sur : Automatique, un écran externe, En fenêtre, Afficher le timecode ([section 13.4](#k13-4)), Matériel vidéo ([section 13.5](#k13-5)) |                     |
}{| Réglages        | Abonnement... ([section 1.4](#k1-4))                                                         |                     |
}}
Le menu Édition est décrit à la [section 6.4](#k6-4).

Nouveau projet, Ouvrir, Enregistrer, Revenir à la version enregistrée, les sauvegardes et les modèles se trouvent {{dans le bouton **FICHIER** de la barre d'en-tête et dans le menu Fichier.}{dans le menu **FICHIER** de la barre d'en-tête.}}

## 3 Premiers pas

Ce chapitre vous mène du projet vide au premier enregistrement.

### 3.1 Créer et enregistrer un projet

1.  Choisissez **FICHIER** \> **Nouveau projet vide** (Cmd+N). Pour un simple enregistrement de voix, il y a **Nouveau projet avec piste voix**, pour un podcast **Nouveau depuis un modèle** \> **Podcast (4 pistes, -16 LUFS)**. Cmd+O ouvre un projet existant.
2.  Enregistrez aussitôt le projet avec **FICHIER** \> **Enregistrer...** (Cmd+S){{, de préférence sur un SSD disposant d'assez d'espace.}{. Donnez-lui un nom. Sur l'iPad, les projets se trouvent toujours dans le dossier `Projects` de l'app ; dans l'app Fichiers, vous le trouvez sous **Sur mon iPad** \> **voyzSESSION**.}}

L'app écrit les enregistrements directement dans le dossier du projet. Pour un projet pas encore enregistré, la première pression sur **REC** affiche le message « L'enregistrement nécessite un dossier de projet ».

Si vous travaillez souvent avec la même répartition des pistes, créez les nouveaux projets via **FICHIER** \> **Nouveau depuis un modèle** ([chapitre 15](#k15)).

### 3.2 Configurer le périphérique audio

1.  Dans la barre d'en-tête, cliquez sur **A/V...**.
2.  {{Sous **SORTIE**, choisissez votre sortie casque ou votre interface, et sous **ENTRÉE** votre micro.}{iPadOS choisit lui-même le périphérique : connectez une interface ou un micro USB, et l'app l'utilise automatiquement. Avec une interface à plusieurs entrées, choisissez l'entrée dans l'en-tête de piste ([section 4.1](#k4-1)).}}
3.  Si vous vous écoutez directement via l'interface (Direct Monitor sur l'appareil), laissez **Écoute matérielle directe (moniteur logiciel muet)** activé. Sans cette possibilité, désactivez l'option. {{Vous vous entendez alors via le logiciel.}{Vous vous entendez alors via l'app. Il vous faut pour cela un casque, de préférence filaire, car le Bluetooth retarde le son. Sur le haut-parleur de l'iPad, un effet Larsen se produirait, et l'app y laisse le micro muet.}}

Enregistrez toujours au casque. Lors d'une lecture sur haut-parleurs, le son de la vidéo entre dans le micro.

### 3.3 Régler le niveau du micro (Contrôle de niveau)

Vous ouvrez le contrôle de niveau via **NIVEAU** dans la barre d'en-tête. Par défaut, il n'apparaît pas de lui-même au lancement.

{{1.  Choisissez le micro en haut.
}{1.  Vérifiez l'entrée en haut.
}}2.  Dites quelques phrases au volume auquel vous enregistrerez ensuite.
3.  Réglez le préampli (gain) de l'interface de sorte que l'affichage indique « Niveau optimal ».

| Affichage      | Niveau crête         | Action                                                              |
|----------------|----------------------|---------------------------------------------------------------------|
| Aucun signal   | sous -50 dBFS        | Vérifier le câble, le choix du micro et l'alimentation fantôme      |
| Trop faible    | sous -18 dBFS        | Augmenter le gain de l'interface                                    |
| Niveau optimal | -18 à -3 dBFS        | Conserver le réglage                                                |
| Trop fort      | au-dessus de -3 dBFS | Réduire le gain, sinon l'enregistrement écrête                      |

Dans la même fenêtre, vous choisissez le profil de loudness, c'est-à-dire la norme pour laquelle vous livrez, par exemple EBU/ARD-ZDF ou Podcast. La case « Ne plus afficher au prochain lancement » est cochée par défaut. Si le contrôle de niveau doit apparaître à chaque lancement, décochez la case ou activez-le sous Réglages \> Général.

### 3.4 Charger une vidéo

{{1.  Cliquez sur **OUVRIR VIDÉO** ou faites glisser le fichier dans la fenêtre.
2.  Les formats MP4, MOV, M4V et MXF sont pris en charge. WebM ne l'est pas.
3.  Pour un MXF, l'app crée d'abord une copie de lecture (proxy). Une barre de progression indique l'opération. À l'ouverture suivante, la copie est réutilisée.
}{1.  Touchez **OUVRIR VIDÉO** et choisissez le fichier, par exemple dans iCloud Drive ou sur une clé USB.
2.  Les formats MP4, MOV et M4V sont pris en charge. Seule la version Mac ouvre le MXF.
3.  L'app copie la vidéo dans son propre dossier. Pour les gros fichiers, cela prend un moment. La copie se trouve dans l'app Fichiers, dans le dossier `Videos` de l'app ; si vous n'en avez plus besoin, supprimez-la à cet endroit.
}}
Si la vidéo comporte plus de deux pistes audio{{, ce qui est fréquent avec le MXF}{}}, la fenêtre « Quelles pistes audio voulez-vous ? » apparaît :

- Cochez chaque piste nécessaire. Par défaut, aucune piste n'est sélectionnée.
- Avec l'accolade à côté d'une paire (1+2, 3+4, etc.), vous créez deux pistes mono sous la forme d'une seule piste stéréo.
- **Choisissez le rôle de chaque ligne :** Prémix IT, Voix, Son direct, Musique, Ambiance, Stade ou Effets. Le rôle pilote ensuite l'AUTO MIX ([chapitre 7](#k7)).
- **Importer** applique la sélection. Si vous fermez la fenêtre à la place, l'import entier est annulé.

Les vidéos comportant une ou deux pistes audio sont reprises sans question avec « Aucun rôle ».

**Avec un modèle de projet :** si le projet contient des pistes hors voix vides issues d'un modèle ([section 15.4](#k15-4)), le son de la vidéo arrive sur ces pistes. La fenêtre est alors préremplie, les cases et les rôles sont réglés comme dans le modèle. Une remarque indique combien de pistes vont sur les pistes existantes du modèle. Vous confirmez avec **Importer**, pour voir un nombre de pistes différent dans le nouveau matériel avant qu'il ne s'applique. Pour les vidéos comportant une ou deux pistes audio, l'app attribue les pistes sans question. Le préremplissage n'a lieu que si le numéro de piste et le format (mono ou stéréo) correspondent au modèle. Sinon, de nouvelles pistes sont créées comme auparavant.

{{Vous reprenez une séquence du montage vidéo via un fichier AAF ([section 3.5](#k3-5)).

}{}}{{### 3.5 Importer une séquence du montage (AAF)

Avec Fichier \> **Importer un AAF...**, vous ajoutez au projet ouvert les pistes audio d'une séquence du montage vidéo, par exemple depuis Avid Media Composer, Adobe Premiere Pro ou DaVinci Resolve. Les pistes sont ajoutées, et chaque clip se place à sa position de timecode.

1.  Choisir Fichier \> **Importer un AAF...** et ouvrir le fichier AAF.
2.  Dans la fenêtre « Importer un AAF », décider si **Reprendre les niveaux de clip du montage** s'applique. Par défaut, l'interrupteur est désactivé : le volume des clips et les keyframes de niveau du montage sont ignorés, et l'AUTO MIX travaille à partir du son brut. Activés, ils agissent en plus du réglage de niveau de l'AUTO MIX, sous forme de ligne de clip gain sur le take.
3.  Cliquer sur **Importer**. L'app lit la séquence et décode les médias. Une barre de progression indique l'opération.
4.  Si des fichiers média ne se trouvent pas au chemin indiqué dans l'AAF, le message « Fichiers média introuvables » apparaît. Avec **Choisir un dossier...**, l'app les cherche dans un dossier et ses sous-dossiers. Avec **Importer sans eux**, les clips concernés manquent.
5.  Vérifier les rôles (voir ci-dessous) et confirmer.

Les médias peuvent être intégrés à l'AAF ou liés sous forme de fichiers séparés, y compris en MXF OP-Atom issu d'Avid. Sont repris : les clips, les noms de clips, les fondus, le pan des pistes et l'automation de pan. Les paires mono qui forment une piste stéréo dans le montage sont combinées en pistes stéréo. Dans un projet vide, l'app reprend le timecode de début de la séquence. Si le projet contient déjà du matériel, les clips sont placés d'après le timecode du projet.

**Rôles :** pour que l'AUTO MIX traite correctement les pistes, chaque piste reçoit un rôle ([section 7.1](#k7-1)).

- **D'après les noms de piste :** si une piste mono s'appelle par exemple « Voice », « Voiceover », « Narrator », « Sprecher » ou « Kommentar », elle devient une piste voix. Des noms comme « Music », « Musik », « Atmo » ou « FX » donnent le rôle correspondant.
- **D'après le contenu :** pour les pistes dont le nom n'indique pas de rôle, l'app écoute le son et propose un rôle dans la fenêtre « Rôles d'après le contenu » : son direct, musique, effets ou ambiance. La parole est toujours proposée comme son direct, car la piste voix du commentaire n'est en général créée qu'ensuite, lors de l'enregistrement. Vérifiez les propositions et modifiez-les si nécessaire. **Sans rôles du contenu** importe ces pistes sans rôle.
- **Clips sans parole sur des pistes de parole :** si un clip sans parole, par exemple un bruit ou un son d'ambiance, se trouve sur une piste son direct ou voix, l'AUTO MIX en réglerait le niveau comme de la parole. L'app liste ces clips. Les clips cochés vont sur une piste propre avec le rôle adapté. **Laisser les clips sur leurs pistes** reprend tout sans modification.

Après l'import, un rapport résume ce qui a été repris et ce qui ne l'a pas été. Ne sont notamment pas repris : les effets de clip et de piste, les déformations temporelles (les clips sont lus à leur vitesse d'origine), le pan sur des clips individuels et les formes de fondu particulières, remplacées par la forme standard. Pour les clips de plus de deux canaux, les canaux 1 et 2 sont repris. L'import n'est pas possible pendant un enregistrement ou une sauvegarde.

}{### 3.5 Importer un projet Hindenburg

}}{{**Reprendre un projet Hindenburg :** Fichier \> **Importer un projet Hindenburg...** ajoute de la même manière un projet}{Avec Fichier \> **Importer un projet Hindenburg...**, vous ajoutez un projet}} Hindenburg (fichier `.nhsx`) au projet ouvert.{{ Vous pouvez aussi faire glisser le fichier dans la fenêtre.}{}}

- Sont repris : les pistes, les régions avec position, durée et nom, les fondus, les régions et pistes muettes, le panoramique, les groupes de régions, le texte existant avec les intervenants et le chutier.
- **Reprendre les niveaux des régions et le volume des pistes** est désactivé par défaut{{, comme pour l'AAF}{}}. Activée, l'option reprend les niveaux des régions, les courbes de niveau et le volume des pistes.
- Dans un projet vide, les chapitres, les marqueurs et les informations de l'épisode sont repris aussi. Si le projet contient déjà du matériel, les chapitres deviennent des marqueurs.
- Les pistes Speak, Interview, Ambience et Music reçoivent leur rôle d'après leur nom.
- Les effets et le solo ne sont pas repris. Le rapport affiché après l'importation les indique.
- Les fichiers audio du projet doivent être accessibles. Sinon, l'application demande le dossier.

### 3.6 Premier enregistrement

1.  Dans l'en-tête de la piste voix, cliquez sur **R** pour armer la piste. La touche s'allume en rouge.
2.  Appuyez sur **REC**{{ ou sur la touche R}{}}. Après le pre-roll (**PRE**, 4 secondes par défaut), l'enregistrement commence.
{{3.  Arrêtez l'enregistrement et la lecture avec la barre d'espace. **STOP REC** ou la touche R ne termine que l'enregistrement, la lecture continue.
4.  La barre d'espace lit l'enregistrement.
}{3.  Arrêtez l'enregistrement et la lecture avec **PLAY/STOP**. **STOP REC** ne termine que l'enregistrement, la lecture continue.
4.  **PLAY/STOP** lit l'enregistrement.

L'enregistrement continue si vous passez à une autre app ou si vous verrouillez l'iPad. Tant que l'app enregistre ou lit, l'écran ne s'éteint pas de lui-même. Un appel met fin à l'enregistrement ; ce qui a été enregistré jusque-là est conservé.
}}
Le [chapitre 4](#k4) décrit l'enregistrement en détail, le [chapitre 7](#k7) le mixage automatique et le [chapitre 12](#k12) l'export.

## 4 Enregistrer

L'enregistrement se fait sur chaque piste armée. Plusieurs pistes peuvent être armées en même temps, et chacune d'elles est audible, comme dans les autres DAW.

### 4.1 En-tête de piste

| Touche  | Nom                           | Fonction                                                                                                                                         |
|---------|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| R       | Armer                         | REC enregistre sur cette piste.{{ Alt+clic agit sur toutes les pistes.}{}}                                                                             |
| I       | Écouter l'entrée (INPUT ONLY) | Activé : l'entrée est toujours audible, aussi pendant la lecture et sans R. Désactivé (Auto Input) : sur une piste armée, l'entrée n'est audible qu'à l'arrêt et pendant l'enregistrement. L'enregistrement n'a lieu qu'avec R. |
| M       | Muet                          | Couper le son de la piste                                                                                                                           |
| S       | Solo                          | N'écouter que cette piste                                                                                                                        |
| AC      | AutoCut                       | Coupe automatiquement le prochain enregistrement aux pauses                                                                                      |
| MM      | Mic Mix | Mixage automatique de plusieurs micros : la piste qui parle reste à niveau, les autres sont atténuées. Chaque clic passe au niveau suivant (MM1 à MM3, puis désactivé) |
| IMPORT  | Import                        | Charger un fichier audio sur cette piste                                                                                                         |
| Entrée  | Choix de l'entrée             | Entrée de l'interface envoyée sur la piste                                                                                                       |

La touche I apparaît lorsque le monitoring matériel est désactivé{{, et toujours sur les pistes dont l'entrée est voyzSESSION Return.}{ ([section 15.2](#k15-2)).}} Vous pouvez aussi basculer **R** et **I** pendant la lecture ; le son continue alors sans interruption.

La touche MM apparaît sur les pistes voix et son direct. Toutes les pistes avec MM forment un seul groupe, voix et son direct ensemble. Il agit à partir de deux pistes, à l'écoute comme à l'export. MM2 et MM3 donnent à une piste la priorité sur les pistes en MM1. Sur une piste stéréo, les deux canaux comptent.{{ Le cue vers le comédien reçoit les pistes sans cette atténuation.}{}} Si MM ne peut pas être activé, le sidechain de la piste dépendrait de son propre groupe ([section 8.6](#k8-6)) ; l'application le signale.

Vous créez de nouvelles pistes avec **+ Pistes** au-dessus des en-têtes de piste. Dans la fenêtre **Nouvelles pistes**, choisissez **Nombre** (1 à 16), **Format** (mono ou stéréo), **Rôle** et **Sortie**, puis cliquez sur **Créer**. Les pistes voix sont toujours mono. Par défaut, la sortie est réglée sur **Groupe du rôle** : les pistes voix vont dans le groupe VOICE, les pistes de tout autre rôle dans le groupe IT. Si ce groupe n'existe pas, la nouvelle piste va sur le master. Vous ne choisissez une autre sortie ici qu'en mode Manual ([section 8.4](#k8-4)). Chaque nouvelle piste reçoit l'entrée libre suivante de l'interface. Un projet compte au maximum 32 pistes.

Par clic droit sur l'en-tête de piste ou via la roue dentée, vous accédez à d'autres commandes :

- **Renommer ...**, **Sortie** ([section 8.4](#k8-4)), **Monter**, **Descendre**
- **Voix de référence** (pistes voix uniquement), combiner en stéréo ou séparer, **Affichage**
- **Rôle :** change le rôle de la piste, y compris celui d'une piste voix. Une piste voix qui reçoit un autre rôle devient une piste hors voix. Ce n'est pas possible pour la piste son d'une vidéo. Seule une piste mono peut devenir une piste voix.
- **Dupliquer la piste**, **Rendre inactive** ou **Rendre active**, **Masquer la piste**, **Afficher toutes les pistes**, **Hauteur de piste** ([section 6.9](#k6-9))
- **Rendu sur place...** (en mode Manual uniquement, [section 12.11](#k12-11))
- **Supprimer la piste**

Vous pouvez aussi déplacer les pistes en faisant glisser leur en-tête. {{Avec Cmd+clic ou Shift+clic, vous sélectionnez plusieurs pistes.}{Pour sélectionner plusieurs pistes, il faut un clavier connecté : maintenez Cmd ou Shift et touchez les en-têtes de piste.}} La dernière piste voix ne peut pas être supprimée. Vous changez la couleur d'une piste dans la table de mixage par double-clic sur le nom de la piste.

### 4.2 Pre-roll, décompte et post-roll

- **PRE** (pre-roll) détermine combien de temps la vidéo démarre avant le point d'enregistrement. Les valeurs vont de 0 à 10 secondes, le réglage par défaut est de 4 secondes. Un double-clic sur le nombre permet de saisir une valeur.
- **POST** (post-roll) détermine combien de temps la lecture continue après la fin d'un enregistrement dans la plage.
- Pendant le pre-roll, le bouton décompte (par exemple « **PRE** 3.2s »), puis il affiche **STOP REC**. Une pression pendant le pre-roll annule. Pendant l'enregistrement, elle ne termine que l'enregistrement et la lecture continue : vous pouvez ainsi entrer et sortir plusieurs fois en un seul passage. {{La barre d'espace arrête les deux.}{**PLAY/STOP** arrête les deux.}}
- **REC pendant la lecture** enregistre immédiatement à la tête de lecture, sans saut ni pre-roll (punch-in en cours de lecture). Le pre-roll ne s'applique qu'au démarrage depuis l'arrêt.
- Si vous enregistrez par-dessus un take existant, le nouvel enregistrement remplace la partie chevauchée. Ce qui se trouve avant et après est conservé. Un take entièrement recouvert par le nouvel enregistrement n'est pas supprimé. Il rejoint la liste des takes ([section 4.6](#k4-6)).

**Décompte et streamer :** par clic droit sur **PRE**, vous choisissez comment l'entrée est annoncée.

| Commande            | Effet |
|---------------------|-------|
| Clic chaque seconde | Un clic à chaque seconde du pre-roll (réglage par défaut) |
| Trois bips (ADR)    | Bips à 1 kHz à 3, 2 et 1 seconde avant l'entrée, le quatrième reste muet. Avec un pre-roll plus court, seuls les bips restants retentissent. |
| Pas de décompte     | Aucun son pendant le pre-roll |
| Streamer sur l'image | Une barre blanche défile de gauche à droite pendant le pre-roll et atteint le bord droit exactement à l'entrée |

{{Le décompte s'entend aussi dans le cue, donc en cabine et sur le site distant de l'enregistrement à distance. Le streamer est affiché par la fenêtre cabine et la fenêtre vidéo au-dessus de l'image. Dans la fenêtre principale, il défile dans la bande de timecode sous la vidéo.}{Le streamer défile dans la bande de timecode sous la vidéo.}} Le choix vaut pour tous les projets, comme la durée du pre-roll.

### 4.3 Plage, boucle et punch

En haut de la règle se trouve une bande destinée à une plage. Cette plage vaut à la fois pour la boucle et pour l'enregistrement dans la plage.

- **Créer une plage :** faites glisser dans la bande vide. Faire glisser un bord modifie la longueur, faire glisser au milieu déplace la plage, un double-clic la supprime. Le début, la fin et la durée peuvent aussi être saisis dans la barre de navigation.
- **LOOP**{{ ou la touche L}{}} répète la plage. Si aucune plage n'est définie, l'app utilise la partie visible.
- **Enregistrer seulement dans la plage (punch) :** un clic droit sur **REC** bascule entre « Enregistrer jusqu'à STOP » et « Enregistrer dans la plage ». Dans le second cas, la plage s'affiche en orange, et l'enregistrement commence et se termine exactement à ses bords. Si vous appuyez sur REC pendant la lecture avant la plage, l'enregistrement attend son début. Jusque-là, le bouton affiche le temps d'attente (par exemple « **PUNCH** 2.5s »). À l'intérieur de la plage, l'enregistrement commence immédiatement. Si la tête de lecture se trouve après la plage ou juste avant sa fin, la lecture s'arrête, et l'enregistrement démarre comme depuis l'arrêt, avec pre-roll.

### 4.4 Voice Punch

Avec **V-PUNCH**, vous définissez par la voix le point d'entrée après une erreur de lecture :

1.  Appuyez sur **V-PUNCH**.
2.  Dites les derniers mots corrects avant l'erreur.
3.  L'app recherche cet endroit, place le point d'entrée dans la pause qui suit, lit le pre-roll et lance l'enregistrement. À partir de là, vous reprenez votre texte.

{{Avec Shift+clic sur **V-PUNCH**, vous dites en plus}{Si vous faites un appui long sur **V-PUNCH**, vous pouvez choisir **Remplacer seulement l'erreur (dites ensuite la suite)** dans le menu. Vous dites alors en plus}} les premiers mots après l'erreur. Seule la partie erronée est alors remplacée, et l'original continue ensuite.

Conditions : le projet est enregistré, le prompteur est affiché, le transport est à l'arrêt, une piste voix est armée, la reconnaissance vocale {{de macOS}{d'iPadOS}} est autorisée et le take est déjà transcrit.

### 4.5 Marqueurs

| Commande                     | Fonction                                       |
|------------------------------|------------------------------------------------|
{{| Alt+M ou MK +                |}{| MK + (clavier : Alt+M)       |}} Poser un marqueur à la tête de lecture     |
{{| 1 à 9                        |}{| Clavier : 1 à 9              |}} Poser un marqueur à l'emplacement 1 à 9        |
{{| Shift+1 à 9                  |}{| Clavier : Shift+1 à 9        |}} Aller au marqueur 1 à 9                        |
{{| Alt+virgule, Alt+point       |}{| MK avec flèche (clavier : Alt+virgule, Alt+point) |}} Au marqueur précédent ou suivant               |
| Faire glisser le fanion      | Déplacer le marqueur                           |
| Clic sur le libellé          | Nommer le marqueur                             |
| Double-clic sur le fanion    | Supprimer le marqueur (peut être annulé)       |

**Marqueurs d'un fichier :** si un fichier WAV importé contient des marqueurs, par exemple d'un enregistreur, l'application les place au bon endroit et indique leur nombre. Annuler retire d'abord les marqueurs seulement, l'importation reste.

**Repères pour l'automation radio :** un clic droit sur le fanion ouvre un menu. Sous **Repère pour l'automation radio (cart)**, vous choisissez ce qui se passe à cet endroit, par exemple « Fin de l'intro, début de la voix » ou « Lancer l'élément suivant ». Le marqueur porte alors l'identifiant comme nom, par exemple `INTe`. **Aucun repère** l'annule. La [section 12.8](#k12-8) explique comment les repères arrivent dans le fichier.

### 4.6 Takes par plage d'enregistrement (liste des takes)

Si vous enregistrez plusieurs fois le même passage, aucun take n'est perdu. Un take entièrement recouvert par un nouvel enregistrement rejoint la liste des takes. Les takes partiellement recouverts sont coupés comme auparavant. Dans la timeline, seul le dernier take choisi est audible.

Par clic droit sur le take, vous ouvrez le sous-menu **Takes**. Le nom est suivi du nombre de takes, par exemple « Takes (3) ».

- Tout en haut figure, coché, le take actuellement audible. Les autres takes de cette plage d'enregistrement suivent en dessous.
- Un clic sur un autre take l'échange contre le take audible. Le take choisi prend sa position d'enregistrement, le précédent passe dans la liste. L'échange porte toujours sur un take entier.
- **Note** attribue au take audible 1 à 5 points ou **Sans note**. Les points apparaissent dans la liste sous forme d'étoiles après le nom.
- **Supprimer les autres takes** retire de la liste les autres takes de cette plage d'enregistrement. Leurs fichiers sont ensuite considérés comme inutilisés (chutier de médias, groupe INUTILISÉ).

Chacune de ces actions peut être annulée. La liste des takes est enregistrée avec le projet. Insérer du temps et Supprimer et décaler emportent les takes de la liste. Dupliquer la piste ne reprend que le take audible. Tant qu'une piste possède une liste de takes, elle ne peut pas être combinée en piste stéréo ni séparée. Supprimez d'abord les autres takes.

Si un take plus court a été échangé contre un plus long, un vide peut subsister derrière lui, car le take plus long avait déjà coupé l'enregistrement précédent à cet endroit.

## 5 Prompteur{{, éditeur de script et fenêtre cabine}{ et éditeur de script}}

Le prompteur affiche le texte à dire pendant l'enregistrement et suit la voix. L'éditeur de script affiche sous forme de texte ce qui a été dit. Vous pouvez y couper l'audio en sélectionnant des mots et en les supprimant.

### 5.1 Prompteur

Avec **CHARGER SCRIPT**, vous ouvrez un fichier texte au format .txt, .rtf ou .pdf (PDF uniquement avec couche texte). {{Vous pouvez aussi faire glisser le fichier dans la fenêtre ou coller le texte avec Cmd+V.}{Ou bien touchez **EDIT** et collez le texte.}}

Pendant que vous parlez, {{la reconnaissance vocale de macOS}{la reconnaissance vocale d'iPadOS}} écoute et fait suivre la ligne en cours. {{Si vous faites défiler avec la molette de la souris}{Si vous faites défiler le texte avec deux doigts}}, le suivi s'interrompt pendant 8 secondes. Si le prompteur ne peut pas suivre la voix, par exemple parce que la fonction de dictée manque, il affiche une remarque. Si la dictée est désactivée {{dans macOS, macOS envoie}{dans iPadOS, iPadOS envoie}} le son du micro aux serveurs d'Apple pour la reconnaissance, et le prompteur suit avec un retard. Si elle est activée, {{le Mac reconnaît lui-même}{l'iPad reconnaît lui-même}} la parole.

| Commande                              | Fonction                                                                                                  |
|---------------------------------------|-----------------------------------------------------------------------------------------------------------|
| LANG                                  | Langue de la reconnaissance vocale, indépendante de la langue de l'app                                   |
| EDIT / TERMINÉ                        | Modifier le texte directement. La reconnaissance vocale est suspendue pendant ce temps.                  |
| A- / A+, Cmd+Moins / Cmd+Plus / Cmd+0 | Taille du texte                                                                                           |
| Touches fléchées                      | Un mot en avant ou en arrière                                                                             |
| Page haut, Page bas                   | 20 mots en avant ou en arrière                                                                            |
| Début                                 | Au début du texte                                                                                         |
| Clic sur un mot                       | Le mot devient la ligne en cours. Si le texte est lié à un enregistrement, la timeline saute aussi.      |
| DEPUIS TAKE                           | Crée un texte de prompteur à partir de la transcription d'un enregistrement                               |

### 5.2 Éditeur de script

L'éditeur de script affiche la transcription de toutes les pistes voix et son direct, chaque piste dans sa couleur. {{La transcription s'effectue sur le Mac lui-même.}{La transcription s'effectue sur l'iPad lui-même, vos enregistrements ne sont envoyés nulle part.}} Elle démarre dès que l'éditeur de script est affiché et couvre alors aussi chaque nouvel enregistrement. Lorsqu'il est masqué, l'app ne transcrit que si une fonction a besoin du texte (Voice Punch, **DEPUIS TAKE** dans le prompteur) ou si « Transcrire automatiquement les enregistrements » est activé dans Réglages \> Général. Si un projet importé contient déjà une transcription ([section 3.5](#k3-5)), l'éditeur de script s'ouvre de lui-même.

{{}{**Charger le modèle vocal :** pour transcrire, l'app a besoin d'un modèle vocal. La première fois, elle demande « Charger le modèle vocal ? ». **Charger** télécharge environ 720 Mo sur Internet, une seule fois et de préférence en Wi-Fi. Vous pouvez continuer à travailler pendant ce temps, et le chargement se poursuit même si vous changez d'app. Ensuite, la transcription fonctionne sans Internet.

}}**Interviews importées :** un fichier audio importé a d'abord « Aucun rôle », sauf si son nom contient une abréviation comme « OT » ou « DX ». Sans rôle, il n'est pas transcrit. Choisissez **Son direct** avec la touche de rôle dans l'en-tête de piste : la piste est alors transcrite ([section 7.1](#k7-1)). Les pistes ayant un autre rôle, comme musique, effets ou ambiance, ne sont pas transcrites.

- **Transcrire** apparaît tant qu'aucun texte n'existe. Si le texte ne manque que pour certains takes, le bouton s'appelle **Transcrire les manquants**.
- Un clic sur un mot place la tête de lecture dans la pause qui le précède.
- **Couper l'audio :** sélectionnez des mots {{en faisant glisser et appuyez sur Suppr.}{en faisant glisser, faites un appui long sur la sélection et choisissez **Supprimer**.}} L'app retire l'audio, place les coupes dans les pauses les plus proches et referme le trou. L'opération peut être annulée en une seule étape. Seules les pistes de parole (Voix, Son direct) sont coupées, y compris avec **Retirer les hésitations**. La musique, l'ambiance et les effets continuent sans coupe ; leur automation avec le ducking de l'AUTO MIX, les courbes de groupe et d'AUX, les marqueurs et les chapitres suivent la parole. Dans un projet avec vidéo, le trou reste, afin que le son reste calé sur l'image.
- **Déplacer des phrases :** {{sélectionnez des mots et appuyez sur Cmd+X (Cmd+C copie seulement). Cliquez ensuite sur le mot devant lequel elles doivent se placer et appuyez sur Cmd+V.}{sélectionnez des mots, faites un appui long dessus et choisissez **Couper** (**Copier** les laisse en place). Faites ensuite un appui long sur le mot devant lequel elles doivent se placer et choisissez **Coller**.}} Le texte et le son se déplacent ensemble, les pistes de parole font de la place à cet endroit, la musique et l'ambiance continuent sans coupe. L'atténuation de la musique, l'automation ainsi que les marqueurs et chapitres situés à cet endroit suivent la phrase. Dans un projet avec vidéo, coller dans le texte n'est pas possible ; collez alors dans la timeline.
- **Corriger un mot :** double-cliquez sur le mot, modifiez le texte, appuyez sur Retour. Seul le texte change, pas l'audio.
- **Détecter les intervenants :** si plusieurs personnes s'expriment sur une piste, cliquez sur **Intervenants** et choisissez **Détecter les intervenants**, puis le nombre, de 2 à 6, ou **Nombre inconnu**. Si plusieurs pistes ont du texte, choisissez d'abord la piste. La détection s'effectue {{sur le Mac lui-même}{sur l'iPad lui-même}}. Le texte indique ensuite qui parle, par exemple « Intervenant 1 ». Si deux voix se ressemblent, indiquez le nombre exact.
- **Modifier un nom :** cliquez sur le nom, saisissez le nouveau nom, appuyez sur Retour. Le nom change dans tout le projet. Deux intervenants portant le même nom sont considérés comme une seule et même personne.
- **Attribuer un intervenant :** sélectionnez des mots, puis choisissez par clic droit **Attribuer un intervenant**, puis un nom ou **Nouvel intervenant**. Vous corrigez ainsi les passages où la détection s'est trompée.
- **Placer chaque intervenant sur sa propre piste** (bouton **Intervenants**) divise la piste par personne. Les nouvelles pistes portent le nom des intervenants et reprennent les réglages de la piste d'origine. Les positions dans la timeline ne changent pas. **Supprimer les noms des intervenants** retire les noms de cette piste.
- Lorsque l'éditeur de script est étroit, le bouton **Intervenants** est masqué. Le menu s'ouvre alors par clic droit dans le texte.
- **Retirer les hésitations** recherche les hésitations comme « euh », **Recherche de texte** trouve des passages dans la transcription.
- **TEXT EXPORT** enregistre la transcription ou des sous-titres (SRT, VTT, TXT, JSON).
- **Biper** et **Déguiser la voix :** sélectionnez des mots et choisissez la commande par clic droit ([section 6.14](#k6-14)).

Les temps des mots servent de repère. Pour des coupes très précises, écoutez le résultat.

{{### 5.3 Fenêtre cabine

La fenêtre cabine (Fenêtre \> Fenêtre cabine, Cmd+Shift+B) est destinée à un moniteur placé dans la cabine et raccordé en HDMI. Elle affiche à gauche le prompteur et à droite l'image avec le timecode. Pendant l'enregistrement, un cadre rouge apparaît. Pendant le pre-roll, le timecode passe au rouge. Le prompteur de la fenêtre cabine défile en synchronisation avec celui de la fenêtre principale. Si un second écran est raccordé, la fenêtre s'y ouvre en plein écran.

}{}}## 6 Montage dans la timeline

La timeline affiche toutes les pistes et reste toujours visible dans la fenêtre principale. Elle gagne de la place si vous masquez les zones au-dessus ou faites glisser le séparateur vers le haut ([section 2.2](#k2-2)). C'est ici que vous coupez et déplacez les takes et que vous leur appliquez des fondus.

### 6.1 Modifier les takes

{{La moitié supérieure et la moitié inférieure d'un take réagissent différemment :

| Zone                          | Le glisser provoque                                         |
|-------------------------------|-------------------------------------------------------------|
| Moitié inférieure             | Déplacer le take                                            |
| Moitié supérieure             | Marquer une sélection jaune dans le take            |
| Bord gauche ou droit          | Rogner ou allonger le take (trim)                       |
| Poignée de fondu dans le coin | Régler un fondu d'entrée ou de sortie                       |
| Surface libre d'une piste     | Tracer une plage sur plusieurs pistes ([section 6.3](#k6-3)) |

- Cmd+clic ajoute des takes à la sélection, Cmd+A sélectionne tous les takes.
}{**Faire glisser** un take le déplace, où que vous le saisissiez, y compris vers une autre piste. **Toucher** un take le sélectionne et affiche ses poignées :

| Poignée sur le take sélectionné | Effet |
|---------------------------------|-------|
| Faire glisser la barre du bord gauche ou droit | Rogner ou allonger le take (trim) |
| Faire glisser le point rond à côté du bord | Régler un fondu d'entrée ou de sortie |
| Appuyer sur la touche avec la valeur en dB | Régler le clip gain ([section 6.8](#k6-8)) |
| Toucher **M** | Couper le son du take |
| Toucher **X** | Supprimer le take |
| Faire glisser dans la moitié supérieure | Marquer une sélection jaune dans le take |

Si un take est très bas ou très étroit, toutes les touches n'y trouvent pas leur place. Zoomez alors avec deux doigts, ou faites un appui long sur le take : le menu contient toutes les commandes. Faire glisser sur la surface libre d'une piste trace une plage ([section 6.3](#k6-3)).

- Pour sélectionner plusieurs takes, il faut un clavier connecté : maintenez Cmd et touchez les takes. Édition \> **Tout sélectionner** sélectionne tous les takes.
}}- Avec la touche Control ou Shift enfoncée, un take que vous faites glisser change seulement de piste, sa position temporelle reste inchangée. La règle affiche alors « TEMPS VERROUILLÉ ».
- En glissant, le take s'aimante à la grille ([section 6.5](#k6-5)). Avec la touche Alt enfoncée, il ne s'aimante pas.
- Cmd+flèche haut ou bas déplace le take sur la piste voisine, avec Shift une copie est créée.
- Flèche gauche ou droite déplace la sélection d'une image, avec Shift d'une seconde.
- Un take dont la position est verrouillée ne peut pas être déplacé ([section 6.6](#k6-6)).

### 6.2 Couper, supprimer, copier

{{}{Au doigt, faites un appui long sur un take : **Scinder ici** le scinde à cet endroit ; le menu propose aussi Supprimer, Couper le son et les autres commandes. Couper, Copier, Coller et Supprimer se trouvent également dans le menu principal, sous **Édition**. Avec un clavier connecté, les touches suivantes s'appliquent :

}}| Commande                                                     | Raccourci                |
|--------------------------------------------------------------|--------------------------|
| Scinder à la tête de lecture ou retirer la sélection | Cmd+E                    |
| Couper                                                       | Cmd+X                    |
| Copier, coller                                               | Cmd+C, Cmd+V             |
| Supprimer                                                    | Suppr ou retour arrière  |
| Dupliquer                                                    | Cmd+D                    |
| Couper le son du take                                          | M                        |
| AutoCut (retirer les silences)                               | S                        |
| Rogner le début jusqu'à la tête de lecture, Rogner la fin à partir de la tête de lecture | Q, W |
| Ranger la sélection dans le chutier 1 à 9 ([section 6.11](#k6-11)) | Cmd+Alt+1 à 9 |
| Annuler, rétablir                                            | Cmd+Z, Cmd+Shift+Z       |

- **Copier** et **Couper** agissent sur une plage si une plage est sélectionnée, sinon sur tous les takes sélectionnés. D'une plage, seul le morceau situé dans la plage est repris. Plusieurs takes conservent leur position relative, y compris sur plusieurs pistes.
- **Couper** et **Supprimer** retirent le morceau situé dans la plage. Le vide reste, rien n'est décalé. Si aucune plage n'est sélectionnée, {{Suppr supprime}{la commande supprime}} les takes sélectionnés.
- **Coller** insère le contenu au début de la plage sélectionnée, sinon à la tête de lecture. La piste cible est la piste la plus haute de la plage, sinon la piste sélectionnée, sinon la piste du take sélectionné. Un contenu issu de plusieurs pistes occupe les pistes visibles en dessous, dans le même ordre. Ce qui est collé écrase ce qui se trouve en dessous. S'il n'y a pas assez de pistes, l'app affiche « Pas assez de pistes sous la piste cible pour coller ».
- **Q** rogne le take de son début jusqu'à la tête de lecture, **W** de la tête de lecture jusqu'à sa fin. Les deux agissent sur les takes sélectionnés sous la tête de lecture, sinon sur le take sous la tête de lecture dans chaque piste sélectionnée. Sans Shuffle, l'espace reste, avec Shuffle la piste se resserre ([section 6.3](#k6-3)).

Les morceaux scindés reçoivent des noms numérotés, par exemple « Take 3-01 » et « Take 3-02 ».

Le clic droit sur un take propose entre autres : **Renommer ...**, **Remplacer l'audio...**, **Exporter la région comme fichier...** ([section 12.10](#k12-10)), **Couper le son**, **Supprimer les silences (AutoCut)**, **Retirer la sélection**, **Ne garder que la sélection**, **Fondu / Fondu enchaîné (F)**, **Scinder ici**, **Armer l'étirement - puis tirer le bord**, les commandes de clip gain ([section 6.8](#k6-8)), **Biper** et **Déguiser la voix** ([section 6.14](#k6-14)), **Takes** ([section 4.6](#k4-6)), **Positionner...**, **Déplacer à l'horodatage d'origine**, **Chercher les canaux de l'enregistreur de terrain...**, **Verrouiller la position**, **Placer le point de synchro ici**, les formes de fondu, **Déplacer le take**, **Copier le take** et **Supprimer**. Un clic droit sur un emplacement vide propose « Insérer de l'audio ici... ».

### 6.3 Plage sur plusieurs pistes

Si vous faites glisser sur un emplacement libre d'une piste, une plage apparaît. Si vous faites glisser en même temps vers le haut ou vers le bas sur d'autres pistes, la plage vaut pour toutes ces pistes. Vous pouvez aussi étendre la sélection jaune d'un take sur d'autres pistes. Elle devient alors une plage sur plusieurs pistes. La plage apparaît en jaune sur toute la hauteur des pistes.

- Un clic bref sans glisser place seulement la tête de lecture.
{{- Shift+clic étend la plage jusqu'à l'endroit et la piste cliqués.
}{}}- Tout autre clic annule la plage.
- Les pistes masquées ne font pas partie de la plage.
- Le début et la fin s'aimantent à la grille, pas avec Alt.

Un clic droit dans la plage ouvre un menu avec **Couper**, **Copier**, **Supprimer**, **Supprimer et décaler** et **Insérer du temps**. Les mêmes commandes figurent dans le menu Édition.

**Supprimer et décaler** retire la plage de tout le projet. Tout ce qui suit avance, sur toutes les pistes, même si la plage ne couvrait que certaines pistes. Sont déplacés avec : les takes, les courbes d'automation des pistes, groupes, bus AUX, master et VCA{{, l'automation des plug-ins}{}}, les marqueurs et les chapitres. Un marqueur situé dans la plage retirée se place à son début.

**Insérer du temps** en est le pendant. Au bord de début de la plage, un silence de la durée de la plage est inséré, là aussi pour tout le projet. Les takes qui dépassent le bord de début y sont scindés, la partie droite recule. L'automation, les marqueurs, les chapitres et les takes de la liste des takes suivent.

Chacune des deux commandes forme une seule étape d'annulation. La vidéo n'est pas décalée, l'app le signale. Si des takes à position verrouillée se trouvent après le bord de début, l'app n'exécute pas la commande et affiche « ... régions verrouillées seraient déplacées - déverrouillez-les d'abord ». Si aucune plage n'est sélectionnée, elle affiche « Sélectionnez d'abord une plage - faites glisser sur les pistes ». Une sélection jaune à l'intérieur d'un take compte aussi comme plage.

**Shuffle :** le bouton **SHUFFLE** dans la barre de transport, à côté du bouton de grille, active et désactive le mode d'édition Shuffle, tout comme Édition \> **Shuffle**. Quand il est activé, son texte est bleu. En mode Shuffle, **Supprimer** et **Couper** referment l'espace, **Coller** fait de la place, et **Q** et **W** rognent sans laisser d'espace. Contrairement à **Supprimer et décaler**, seules les pistes concernées se resserrent : pour une plage, ses pistes, pour des takes sélectionnés, leurs pistes. Toutes les autres pistes, les marqueurs, les chapitres, les groupes et les bus AUX restent en place. Au collage, toutes les pistes cibles se décalent de la longueur de ce qui a été copié, afin de rester synchrones. Un take verrouillé après l'édition empêche sa piste de se décaler. Dans un projet avec vidéo, l'image ne bouge pas et l'application le signale. Chaque commande est une étape d'annulation. Le réglage est enregistré avec le projet.

### 6.4 Menu Édition et historique des annulations

{{Le menu **Édition** de la barre des menus contient les mêmes commandes que les touches. Le menu et les touches déclenchent la même fonction.}{Vous ouvrez le menu **Édition** dans le menu principal (trois traits en haut à gauche).}}

- **Annuler** et **Rétablir** nomment l'étape concernée, par exemple « Annuler : Déplacer la région ». Les étapes sans nom propre s'appellent « Modification ».
- **Historique des annulations** liste les étapes numérotées, la plus récente en haut. Un clic sur une entrée annule toutes les étapes jusqu'à celle-ci incluse. En dessous, sous « {{Annulé - cliquer pour rétablir}{Annulé - toucher pour rétablir}} », figurent les étapes annulées. Un clic les rétablit jusqu'à cette entrée.
- **Couper**, **Copier**, **Coller** et **Supprimer** agissent comme décrit à la [section 6.2](#k6-2). **Coller** est grisé tant que rien n'a été copié.
- **Supprimer et décaler** et **Insérer du temps** ne sont actifs que si une plage est sélectionnée ([section 6.3](#k6-3)).
- **Tout sélectionner** sélectionne tous les takes.
- **Positionner...**, **Verrouiller la position** et **Placer le point de synchro à la tête de lecture** agissent sur le take sélectionné ([section 6.6](#k6-6)).
- **Aimanter à la grille** active et désactive la grille ([section 6.5](#k6-5)).
- **Biper**, **Déguiser la voix** et **Biper des mots...** remplacent des passages par un bip ou par une voix déguisée ([section 6.14](#k6-14)).
- **Shuffle** active et désactive le mode d'édition Shuffle ([section 6.3](#k6-3)).
- **Pré-écouter la coupe** lit jusqu'à la plage sélectionnée, la saute et continue ([section 6.15](#k6-15)).
- **Grouper les régions** et **Dissocier le groupe** réunissent les régions sélectionnées ou les séparent à nouveau ([section 6.15](#k6-15)).

### 6.5 Grille et aimantation

{{Dans la barre de transport, après les interrupteurs à bascule du zoom, se trouve}{Dans la rangée du bas de la barre de transport se trouve}} le bouton de grille. Il indique la valeur de grille : **FRM** pour une image, **SEC** pour une seconde, **10 S** pour dix secondes, **MIN** pour une minute. Si la grille est activée, le texte est bleu, sinon gris. Un clic ouvre le menu :

| Commande                                          | Effet |
|---------------------------------------------------|-------|
| Aimanter                                          | Grille activée ou désactivée |
| 1 image (25), 1 seconde, 10 secondes, 1 minute    | Valeur de grille. Déplacement, trim, plages, tête de lecture, marqueurs, fondus et points de courbe s'aimantent sur cette valeur. Le nombre après « image » est la fréquence d'images du projet. Choisir une valeur active en même temps la grille. |
| Aimanter aux régions et marqueurs                 | L'aimant : bords de régions, marqueurs, limites de plage et tête de lecture attirent lorsqu'ils sont proches, même grille désactivée. |
| Grille relative (conserver le décalage par rapport à la grille) | Lors du déplacement, une région avance par pas de grille et conserve son décalage par rapport à la grille. |

Par défaut, la grille est désactivée et l'aimant activé. Avec la touche Alt enfoncée, vous faites glisser librement. Pour l'étirement, c'est l'inverse : le bord se déplace librement et s'aimante avec Alt. Si un take a un point de synchro, c'est le point de synchro qui s'aimante lors du déplacement, et non le début du take. Le réglage est enregistré avec le projet ; les projets des versions précédentes se comportent comme avant.

### 6.6 Positionner, verrouiller la position, point de synchro et heure d'origine

**Positionner :** par clic droit sur le take et **Positionner...** ou via Édition \> **Positionner...**, vous ouvrez la fenêtre « Positionner la région ». Sous **Début**, saisissez la nouvelle position au format du compteur de position et confirmez avec **OK**. Si le take a un point de synchro, le champ **Point de synchro** s'ajoute. Si vous modifiez ce champ, le point de synchro se trouve ensuite au temps saisi. Le take positionné écrase ce qui se trouve en dessous au nouvel emplacement.

**Heure d'origine (horodatage BWF) :** un fichier WAV ou BWF importé avec horodatage retient l'heure du jour à laquelle son premier échantillon a été enregistré. Le fichier est placé comme auparavant à la tête de lecture.

- La fenêtre « Positionner la région » affiche alors « Horodatage d'origine : » avec l'heure. Le bouton **Heure d'origine** y place le take.
- Dans le menu contextuel du take apparaît **Déplacer à l'horodatage d'origine**.
- La position est calculée à partir du timecode de début du projet (bouton **PROJET...**, [section 15.3](#k15-3)). Si l'horodatage précède le début du projet, l'app affiche « L'horodatage d'origine se situe avant le début du projet. » et l'entrée est grisée.

**Verrouiller la position :** **Verrouiller la position** dans le menu contextuel ou dans le menu Édition verrouille la position temporelle du take. Un cadenas apparaît devant le nom. Un take verrouillé ne peut pas être glissé, ni déplacé avec les touches fléchées, ni positionné, ni déplacé à l'horodatage d'origine. Supprimer et décaler, Insérer du temps et la reconformation ne sont pas exécutés tant que des takes verrouillés devraient se déplacer. Un nouveau clic sur **Verrouiller la position** lève le verrou. Si plusieurs takes sont sélectionnés et que l'un d'eux est libre, la commande du menu Édition les verrouille tous. S'ils sont tous verrouillés, elle les libère tous.

**Point de synchro :** le point de synchro marque un endroit précis du take, par exemple l'attaque d'un mot. Placez-le par clic droit à l'endroit voulu avec **Placer le point de synchro ici** ou via Édition \> **Placer le point de synchro à la tête de lecture**. Dans le second cas, la tête de lecture doit se trouver dans le take. Le point de synchro apparaît sous forme de ligne verticale avec un triangle au bord supérieur. Il reste à sa place dans le son, même si vous faites un trim du take. Vous le retirez par clic droit avec **Retirer le point de synchro**.

Positionner, verrouiller et le point de synchro peuvent être annulés et sont enregistrés avec le projet.

### 6.7 Fondus et fondus enchaînés

{{- **Touche F :** marquez une plage au début ou à la fin d'un take et appuyez sur F. Un fondu est créé. Si la sélection recouvre la limite entre deux takes, un fondu enchaîné est créé.}{- **Sur le take :** touchez le take et faites glisser vers l'intérieur le point rond à côté du bord. Un fondu est créé.
- **À partir d'une sélection :** marquez une plage au début ou à la fin d'un take, faites un appui long dessus et choisissez **Fondu / Fondu enchaîné (F)**. Si la sélection recouvre la limite entre deux takes, un fondu enchaîné est créé.}}
- **Chevauchement :** si vous faites glisser un take sur un autre, un fondu enchaîné se crée automatiquement sur le chevauchement. Si le take se trouve entièrement à l'intérieur d'un autre take, les deux bords reçoivent un fondu enchaîné de 50 ms. Vous désactivez cette fonction sous Réglages \> Fondu enchaîné au chevauchement. Le take déplacé écrase alors celui qui se trouve dessous.
{{- Vous modifiez la longueur d'un fondu enchaîné en faisant glisser les bords de la case du fondu enchaîné.}{- Pour modifier la longueur d'un fondu enchaîné, touchez l'un des deux takes, puis faites glisser les bords de la case du fondu enchaîné.}}
- **Forme du fondu :** si un take a un fondu, choisissez la courbe par clic droit sous **Forme du fondu d'entrée** ou **Forme du fondu de sortie** : **Standard**, **Linéaire**, **Puissance constante**, **Exponentielle** ou **Logarithmique**. Pour un fondu enchaîné, la forme vaut pour les deux côtés. La lecture et l'export utilisent la même forme, et la timeline la dessine ainsi.

### 6.8 Clip gain

{{En bas à gauche de chaque take se trouve un petit réglage. Le faire glisser vers le haut ou vers le bas rend tout le take plus fort ou plus faible, avec Shift par petits pas. Un double-clic réinitialise la correction.}{Touchez le take, puis appuyez sur la touche avec la valeur en dB. Dans la fenêtre qui s'ouvre, vous rendez tout le take plus fort ou plus faible, ou vous réinitialisez la correction.}}

{{Sur la ligne de clip gain du take, vous posez des points par clic,}{Dans la même fenêtre, **Modifier la ligne** débloque la ligne de clip gain : vous touchez la ligne pour poser des points,}} les faites glisser au niveau voulu et les supprimez par double-clic. Vous pouvez ainsi rendre certains mots plus forts ou plus faibles. La ligne de l'AUTO MIX et votre propre correction se superposent en deux couches. Par clic droit sur le take, **Réinitialiser la correction de clip gain** réinitialise votre propre correction, **Retirer le clip gain de l'AUTO MIX** retire la couche de l'AUTO MIX.

**Normaliser le clip gain :** par clic droit et **Normaliser le clip gain...**, vous amenez un take à une valeur cible.

1.  Choisissez la **Méthode** : **Crête (dBFS)** ou **Loudness (LUFS)**.
2.  Sous **Cible**, saisissez la valeur entre -60 et 0. Les valeurs proposées sont -1 dBFS ou -23 LUFS. Ensuite, la fenêtre propose la dernière valeur utilisée.
3.  Si le take cliqué fait partie d'une sélection de plusieurs takes, la commande agit sur tous. Sous **Mode**, choisissez alors **Chaque région séparément** ou **Toutes les régions ensemble**. Ensemble modifie tous les takes de la même valeur, leur rapport de volume est conservé.
4.  Confirmez avec **OK**.

Le take est mesuré tel qu'il sonne avant la tranche et le fader, donc avec la ligne de clip gain. Les fondus ne comptent pas. Le résultat est écrit comme votre propre correction, figure ensuite sur le réglage et peut être annulé ou retiré avec **Réinitialiser la correction de clip gain**. L'AUTO MIX la laisse en place. Les takes silencieux ou trop courts pour une mesure de loudness sont ignorés. Si la marge de la ligne de clip gain ne suffit pas, l'app affiche « limité par la plage du clip gain ».

Le menu n'apparaît que dans l'affichage Forme d'onde de la piste. Dans l'affichage Volume, le clic droit propose seulement la réinitialisation de l'automation.

### 6.9 Dupliquer, masquer, rendre inactives les pistes, hauteur de piste

Les commandes suivantes se trouvent par clic droit sur l'en-tête de piste.

- **Dupliquer la piste** crée juste en dessous de la piste une copie avec tous les réglages et tous les takes. La copie porte le nom de l'original suivi de « .dup ». La liste des takes n'est pas copiée.
- **Rendre inactive** rend la piste muette, en lecture, à l'export et dans l'AUTO MIX. Elle est assombrie et porte la mention « INACTIVE ». Une piste inactive ne peut pas être armée. **Rendre active** annule cela. Les deux peuvent aussi être annulés {{avec Cmd+Z}{avec Annuler}}.
- **Masquer la piste** retire la piste de la timeline. Elle reste audible. Sous la piste précédente, une ligne bleue indique qu'une piste y est masquée. **Afficher toutes les pistes** les affiche à nouveau. Le nombre de pistes masquées figure entre parenthèses.
- **Hauteur de piste** règle la hauteur de cette seule piste : **Petite**, **Moyen**, **Grande** ou **Très grande**. **Hauteur commune** revient à la hauteur de toutes les pistes ([section 6.10](#k6-10)).

Masquer et la hauteur de piste ne modifient que l'affichage et ne sont pas des étapes d'annulation. Les quatre réglages sont enregistrés avec le projet.

### 6.10 Zoom et affichage

| Fonction                  | Commande                                                                                 |
|---------------------------|------------------------------------------------------------------------------------------|
{{| Zoomer l'axe temporel     | Interrupteur à bascule à gauche de la barre de transport, Cmd+= et Cmd+Moins, Cmd+molette |
| Afficher tout le projet   | Touche 0                                                                                 |
| Zoomer sur la sélection   | Touche Z                                                                                 |
| Hauteur de toutes les pistes | Second interrupteur à bascule, Control+Alt+flèche haut/bas, Alt+molette                  |
| Hauteur d'une piste       | Clic droit sur l'en-tête de piste, Hauteur de piste                                      |
| Agrandir la forme d'onde  | Cmd+Alt+flèche haut/bas, Shift+Alt+molette                                               |
| Au début, à la fin        | Retour, Fin                                                                              |
| Défiler                   | Virgule, point (1 seconde chacun)                                                        |

}{| Zoomer l'axe temporel     | Écarter ou rapprocher deux doigts à l'horizontale (clavier : Cmd+= et Cmd+Moins)          |
| Afficher tout le projet   | Affichage \> Afficher tout le projet (clavier : 0)                                       |
| Zoomer sur la sélection   | Affichage \> Zoom sur la sélection (clavier : Z)                                         |
| Hauteur de toutes les pistes | Écarter ou rapprocher deux doigts à la verticale                                      |
| Hauteur d'une piste       | Appui long sur l'en-tête de piste, Hauteur de piste                                      |
| Faire défiler             | Glisser avec deux doigts                                                                 |
| Au début, à la fin        | Touches \|\<\< et \>\>\| de la barre de transport                                        |

**Voir plus de pistes à la fois :** si vous faites glisser le séparateur au-dessus de la timeline tout en bas, les pistes deviennent plus basses au lieu de sortir de l'écran.

}}Sous les pistes se trouve par défaut la piste **Courbe de loudness**, qui montre l'intensité du mix final au fil du temps ([section 12.12](#k12-12)).

### 6.11 Chutier de médias

**MÉDIAS** dans la barre d'en-tête ouvre le chutier de médias (liste des médias). Il contient tout le matériel du projet dans les groupes IMPORTÉ, SON VIDÉO, ENREGISTREMENTS et INUTILISÉ.

- **IMPORT** {{charge des fichiers dans}{charge un fichier dans}} le chutier de médias, mais pas encore sur une piste. Les formats possibles sont WAV, BWF, AIFF, FLAC, OGG, MP3, M4A, AAC et CAF. Les fichiers importés conservent leur nom d'origine.
{{- **Pré-écoute :** laissez brièvement le pointeur sur une ligne ou utilisez les touches fléchées. La barre d'espace lance et arrête la lecture, Esc la termine.}{- **Pré-écoute :** touchez une ligne. Touchez-la de nouveau pour arrêter la lecture.}}
- **Placer :** un double-clic place le fichier à la tête de lecture sur la piste sélectionnée. {{Vous pouvez aussi faire glisser le fichier dans la timeline.}{Ou faites glisser le fichier avec le doigt sur le côté, puis sur une piste. Un balayage vertical fait défiler la liste.}}
- Les régions figurent en retrait sous leur fichier. Un clic montre la région dans la timeline, et en la faisant glisser, seule cette région est déposée.
- **Par clic droit :** Importer sur la piste sélectionnée,{{ Afficher dans le Finder,}{}} Retirer de la liste des médias, Retirer l'inutilisé...

**Chutier 1 à 9 et favoris :** {{Cmd+Alt+1 à 9 (aussi Édition \> **Ranger la sélection dans le chutier**) range}{Édition \> **Ranger la sélection dans le chutier** (clavier : Cmd+Alt+1 à 9) range}} la sélection de la timeline comme copie dans le chutier 1 à 9, exactement comme copier : une région, plusieurs régions ou une plage sur plusieurs pistes. L'original reste, le presse-papiers aussi. Les chutiers 1 à 9 se trouvent en haut du chutier de médias. Un double-clic insère l'entrée à la tête de lecture à partir de la piste sélectionnée et suit le bouton **SHUFFLE** comme coller ; annuler le retire en une étape. Clic droit : Insérer à la tête de lecture, Renommer, Ajouter aux favoris, Retirer du chutier. Un clic droit sur l'en-tête renomme le groupe. Seul l'extrait est enregistré, avec nom, niveau, fondus, correction de clip gain et texte, dans le projet. Les **FAVORIS** sont disponibles dans chaque projet ; un favori retiré emporte ses fichiers. Les entrées d'un chutier ne se glissent pas dans la timeline.

Sans le chutier de médias, vous pouvez aussi procéder ainsi : {{sélectionnez une piste et appuyez sur la touche I. Le fichier choisi est inséré à la tête de lecture.}{touchez **IMPORT** dans l'en-tête de piste. Le fichier choisi est inséré sur cette piste à la tête de lecture.}}

### 6.12 Chercher les canaux de l'enregistreur de terrain

Pour les reportages et documentaires, un enregistreur de terrain enregistre souvent à côté de la caméra, par exemple des micros cravate et une perche en BWF multicanal. voyzSESSION PRO trouve les canaux correspondant à un take grâce à l'horodatage BWF et les crée comme pistes distinctes.

1.  Faites un clic droit sur le take et choisissez **Chercher les canaux de l'enregistreur de terrain...**. L'entrée n'apparaît que pour les takes avec horodatage BWF ([section 6.6](#k6-6)). Pour les takes étirés, elle est grisée.
2.  Dans la fenêtre « Choisir le dossier des fichiers de l'enregistreur de terrain », indiquez le dossier. L'app le parcourt en arrière-plan avec ses sous-dossiers. La recherche peut être interrompue.
3.  Sont trouvés les fichiers WAV et BWF dont la durée d'enregistrement couvre au moins la moitié du take. La fenêtre « Canaux de l'enregistreur de terrain » affiche pour chaque fichier le nom avec bande, scène et take, et en dessous, pour chaque canal, une case avec le nom du canal tiré du fichier. S'il manque un nom, on lit « fichier canal 1 », etc.
4.  Cochez les canaux voulus et cliquez sur **Créer les pistes**.

Chaque canal choisi devient une piste mono juste en dessous de la piste du take. Sa région couvre exactement la durée du take et lui est alignée à l'échantillon près. Le son est enregistré avec le projet. L'ensemble forme une seule étape d'annulation. Les fichiers dont la fréquence d'échantillonnage diffère de celle du projet sont ignorés avec un message. Si l'app ne trouve aucun fichier adapté, elle affiche « Aucun fichier de l'enregistreur ne couvre cette région ».

### 6.13 Reconformation : adapter le projet à un montage modifié

Si le montage image change alors que vous avez déjà enregistré, la reconformation adapte le projet à la nouvelle version. Il vous faut pour cela l'EDL image de l'ancienne et de la nouvelle version au format CMX3600.

1.  Choisissez Fichier \> **Reconformation...**.
2.  Choisissez d'abord l'ancienne EDL image, puis la nouvelle.
3.  La fenêtre « Reconformation » résume les modifications : nombre d'événements image des deux versions, nombre de segments déplacés et combien d'entre eux changent d'ordre, ce qui a été retiré du montage et le nombre d'endroits nouveaux.
4.  Cliquez sur **Appliquer** ou fermez sans modification avec **Annuler**.

L'association se fait par le matériau source : bande, nom du clip et timecode source. Les scènes raccourcies, allongées, supprimées, insérées et déplacées sont donc traitées de la même manière.

- Les takes, l'automation de toutes les pistes et de tous les bus, les marqueurs et les chapitres suivent leur image au nouvel emplacement.
- Les takes situés sur un point de montage modifié y sont scindés.
- Le matériau des segments retirés du montage est supprimé.
- Chaque nouvel endroit du montage reçoit un marqueur « Nouveau dans le montage ». Il faut y réenregistrer.
- Le son du montage, c'est-à-dire le son vidéo et les pistes issues du fichier vidéo, n'est pas déplacé. Chargez ensuite la nouvelle version de la vidéo, son son sera alors récupéré à nouveau.

L'app indique ensuite combien de régions ont été déplacées, scindées et supprimées et combien de marqueurs sont nouveaux. La reconformation forme une seule étape d'annulation.

Conditions : le timecode de début et la fréquence d'images du projet correspondent à l'EDL (bouton **PROJET...**). Si les temps ne correspondent pas, l'app affiche « Les temps de l'EDL ne correspondent pas au timecode de début du projet - vérifiez-le dans la fenêtre du projet ». Si des takes à position verrouillée gênent, la reconformation s'interrompt avec un message. Pendant un enregistrement ou une sauvegarde, la reconformation n'est pas possible.{{ Un fichier AAF en entrée n'est pas encore pris en charge.}{}}

### 6.14 Biper des passages et déguiser la voix

Des mots isolés ou des passages entiers peuvent être remplacés par un bip ou lus avec une voix déguisée. L'app découpe le passage et place une nouvelle région au même endroit. La durée et la position restent identiques. {{Cmd+Z annule l'étape.}{Annuler revient sur cette étape.}}

1.  Sélectionnez le passage : des mots dans l'éditeur de script, une plage de temps, ou un ou plusieurs takes dans la timeline.
2.  Choisissez **Biper** ou **Déguiser la voix** par clic droit. Pour une sélection dans la timeline, les mêmes commandes se trouvent dans le menu **Édition**.

**Déguiser la voix** propose six sonorités : **Plus grave**, **Plus aiguë**, **Fortement**, **Deux voix**, **Robot** et **Chuchotement**.

**Biper des mots...** cherche des mots dans la transcription. Saisissez-en un ou plusieurs, séparés par des virgules. La liste montre toutes les occurrences avec l'heure et le contexte ; un clic sur une ligne y amène la tête de lecture. Les mots entiers sont cochés, les parties de mots ne le sont pas. Seul le bouton en bas à droite remplace les passages cochés. La commande nécessite une transcription ([section 5.2](#k5-2)).

Dans la transcription, un passage bipé apparaît sous la forme `[Beep]`, également dans les sous-titres et textes exportés.{{ En AAF et AES31, le passage remplacé est silencieux dans le fichier audio joint.}{}}

Deux points sont à retenir si un passage doit rester secret :

- L'enregistrement original reste dans le dossier du projet. Transmettez alors l'export, pas le projet.
- Une voix déguisée est plus difficile à reconnaître, mais pas anonyme. La façon de parler, l'accent et le choix des mots restent.

### 6.15 Pré-écouter la coupe et grouper les régions

**Pré-écouter la coupe :** sélectionnez ce que vous voulez couper : une plage temporelle sur les pistes, ou une ou plusieurs régions. {{Appuyez sur **Alt+Espace** ou choisissez Édition \> **Pré-écouter la coupe**.}{Choisissez Édition \> **Pré-écouter la coupe** (clavier : Alt+Espace).}} La lecture commence avant la plage, de la durée PRE ([section 4.2](#k4-2)), saute la plage et continue jusqu'à l'arrêt. Toutes les pistes sautent. Vous entendez la coupe avant de la faire. Le projet ne change pas. Si la lecture est déjà en cours, elle reprend avant la plage.

**Grouper les régions :** sélectionnez au moins deux régions, aussi sur des pistes différentes {{(Cmd+clic), et appuyez sur **Cmd+G** ou choisissez Édition \> **Grouper les régions**.}{(avec un clavier connecté : maintenez Cmd et touchez les régions), et choisissez Édition \> **Grouper les régions** (clavier : Cmd+G).}} Deux maillons apparaissent devant le nom de chaque région du groupe. Un clic sur une région du groupe sélectionne tout le groupe. Agissent alors sur toutes les régions du groupe :

- Déplacer, copier, coller, dupliquer (Cmd+D), supprimer, décaler et positionner
- Rogner et allonger au bord, fondus : toutes les régions changent de la même valeur
- Étirer : si vous armez l'étirement sur une région et faites glisser son bord, tout le groupe s'étire dans le même rapport. Le bord opposé du groupe reste en place.
- Scinder (Cmd+E) : toutes les régions sous la tête de lecture sont scindées. Ce qui est à droite de la coupe forme un groupe à part.
- Verrouiller la position et couper le son (M)

Une copie collée ou dupliquée d'un groupe est de nouveau un groupe. {{**Cmd+Shift+G** ou Édition \> **Dissocier le groupe** dissout}{Édition \> **Dissocier le groupe** (clavier : Cmd+Shift+G) dissout}} le groupe de la sélection. Grouper et dissocier peuvent être annulés et sont enregistrés avec le projet.

## 7 Mode Assist et AUTO MIX

En mode Assist, l'app se charge du mixage. **AUTO MIX**{{ (ou Cmd+M)}{}} traite la voix, abaisse la musique et l'ambiance sous la parole et amène le mix au loudness du profil choisi. Après le lancement, le mode Assist est actif.

### 7.1 Préparation : profil, style de mixage et rôles

Sous **PROJET...** \> Profil de loudness, vous définissez la norme pour laquelle vous livrez. Le profil détermine uniquement la livraison : le loudness cible, la crête maximale admise (True Peak) et la normalisation. La sonorité du mix est déterminée par le style de mixage (voir ci-dessous).

| Groupe    | Profil                  | Loudness                 | True Peak          |
|-----------|-------------------------|--------------------------|--------------------|
| TV/Radio  | EBU/ARD-ZDF             | -23 LUFS                 | -1 dBTP            |
| TV/Radio  | ATSC A/85 (États-Unis)  | -24 LUFS                 | -2 dBTP            |
| TV/Radio  | ARIB TR-B32 (Japon)     | -24 LUFS                 | -1 dBTP            |
| TV/Radio  | OP-59 (Australie)       | -24 LUFS                 | -2 dBTP            |
| TV/Radio  | CST-RT-040 (France)     | -23 LUFS                 | -3 dBTP            |
| Streaming | Podcast                 | -16 LUFS                 | -1 dBTP            |
| Streaming | YouTube                 | -14 LUFS                 | -1 dBTP            |
| Autres    | Livre audio             | -18 LUFS                 | -3 dBTP            |
| Autres    | Studio 0 dB             | pas de cible de loudness | crête à 0 dBTP     |

**Style de mixage :** il définit la façon dont l'AUTO MIX pondère les pistes, indépendamment du profil de loudness. Vous le choisissez avec la touche à côté d'**AUTO MIX** dans la barre de transport ou sous **PROJET...** à la ligne **Style de mixage**. Un changement peut être annulé.

| Style de mixage             | Touche de la barre |
|-----------------------------|--------------------|
| Reportage / magazine        | REPORTAGE          |
| Bande-annonce / promo       | TRAILER            |
| Documentaire                | DOCU               |
| Sport / commentaire         | SPORT              |
| Podcast / talk              | PODCAST            |
| Livre audio / fiction radio | LIVRE AUDIO        |

Le réglage par défaut est **Reportage / magazine**. Le style de mixage fixe les valeurs de départ, par exemple de combien le tapis se situe sous la voix. Avec **Bande-annonce / promo**, la musique et les effets mènent, et la voix se place au-dessus avec un écart plus faible. Si le style de mixage est encore sur le réglage par défaut, le profil de loudness Podcast le fait passer sur **Podcast / talk**, et l'app le signale. Si vous choisissez ensuite un autre profil, le style de mixage revient en arrière, sauf si vous l'avez choisi vous-même.

Avec **Reportage / magazine**, **Podcast / talk** et **Bande-annonce / promo**, l'AUTO MIX abaisse la musique et l'ambiance sous la voix et le son direct de deux façons. Une courbe de volume réduit le niveau, et des bandes d'EQ dynamiques abaissent en plus la plage de fréquences de la voix. Les basses baissent donc moins que les médiums. Les bandes écoutent le bus AUX « Key voix », que l'AUTO MIX crée à cet effet ([section 8.6](#k8-6)). Avec les autres styles de mixage, seule la courbe de volume agit.

**Style de mixage personnel :** si un style de mixage vous convient dans l'ensemble, mais que vous corrigiez les mêmes faders après chaque AUTO MIX, enregistrez cette correction comme style de mixage personnel. Il ne retient que les rapports de niveau entre les rôles, pas le son : l'égaliseur, le compresseur et le reste du traitement viennent toujours des rôles et du style de mixage sur lequel il repose.

1. Choisissez le style de mixage le plus proche de ce que vous voulez et cliquez sur **AUTO MIX**.
2. Déplacez les faders jusqu'à ce que l'équilibre soit bon, par exemple voix et son direct +2,5 dB, effets -2 dB.
3. Cliquez sur la touche du style de mixage et choisissez **Enregistrer comme style de mixage personnel...**. La fenêtre indique pour chaque rôle la moyenne de ses faders ; vous pouvez encore modifier les valeurs. Saisissez un nom et cliquez sur **Enregistrer**.

En mode Assist, les faders sont ensuite ramenés de cette valeur, le plus souvent à 0 : cette part est désormais intégrée au style de mixage, et l'AUTO MIX l'applique. En mode Manual, les faders restent en place ; le style de mixage personnel s'applique au prochain AUTO MIX en mode Assist.

Les styles de mixage personnels figurent sous **Styles de mixage personnels** dans la liste de la touche à côté d'**AUTO MIX** et sous **PROJET...** à la ligne **Style de mixage**. La touche affiche alors leur nom. Le projet enregistre une copie des valeurs et sonne donc de la même façon {{sur un autre ordinateur. **Afficher les styles de mixage personnels dans le Finder** ouvre le dossier des fichiers ; de là, vous pouvez les transmettre à un autre ordinateur ou les supprimer.}{sur un autre appareil. **Supprimer un style de mixage personnel** dans le même menu retire de nouveau un style.}} Si vous enregistrez sous un nom existant, l'app demande s'il faut le remplacer.

Les projets enregistrés avec les anciens profils Trailer, Documentaire, Sport, Podcast ou Livre audio s'ouvrent avec le profil de loudness et le style de mixage correspondants.

Chaque piste a en outre besoin d'un rôle. Il indique à l'automatisme ce qui se trouve sur la piste. Vous choisissez le rôle avec la touche de rôle dans l'en-tête de piste ou dans la table de mixage.

| Rôle               | Abréviation | Niveau par rapport à la voix | Traitement par l'automatisme                                                          |
|--------------------|-------------|------------------------------|---------------------------------------------------------------------------------------|
| Voix               | VOIX        | Niveau de référence          | La voix est traitée et son niveau est stabilisé                                         |
| Son direct         | DIR         | aussi fort (0 LU)            | Équilibré par rapport à la voix, avec sa propre chaîne vocale                                 |
| Musique            | MUS         | 4 LU plus bas                | Abaissée sous la voix et le son direct                                                |
| Effets             | FX          | 4 LU plus bas                | Abaissés                                                                              |
| Ambiance           | AMB         | 14 LU plus bas               | Abaissée                                                                              |
| Stade              | STADE       | 5 LU plus bas                | Les sauts de niveau sont compensés, mais la piste n'est jamais abaissée               |
| Prémix IT          | IT          | environ 2 LU plus bas        | Pour un prémix déjà prêt issu du montage, se comporte comme « Aucun rôle »               |
| Aucun rôle         | ROLE        | environ 2 LU plus bas        | Abaissée sous la voix et le son direct, sans traitement du son              |

Les nouvelles pistes ont le rôle Voix. Une piste hors voix mono devient une piste voix avec la commande « Voix - en faire une piste voix ». Sans piste voix, c'est le son direct qui mène : la musique et l'ambiance sont alors abaissées sous lui. Là où aucune musique ne joue, l'ambiance se place un peu plus haut.

### 7.2 Lancer l'AUTO MIX

1.  Il faut au moins un enregistrement, et aucun solo ne doit être actif.
{{2.  Appuyez sur **AUTO MIX** à droite dans la barre de transport ou sur Cmd+M.}{2.  Touchez **AUTO MIX** à droite dans la barre de transport. Sans abonnement, la page **Abonnement** s'ouvre ([section 1.4](#k1-4)).}}
3.  Une fenêtre de progression affiche les différentes étapes : préparation, traitement de la voix, compression et niveau, son, tapis et ducking, loudness. Avec **Annuler**, vous interrompez l'opération à tout moment.
4.  Lisez ensuite le mix final avec **PLAY**.

Avant le calcul, l'app règle en mode Assist les faders de toutes les pistes, de tous les groupes et de tous les VCA sur 0 dB. Cette opération peut être annulée. Si des points d'automation propres ont déjà été posés sur des pistes hors voix, l'app demande : **Recalculer**, **Garder ma version** ou **Annuler**.

**AUTO MIX** ne démarre pas pendant un enregistrement (« Pas pendant l'enregistrement. »), avec un solo actif (« Désactivez **SOLO** avant l'AUTO MIX. ») ni en mode Manual. En mode Manual, c'est l'export qui normalise à la place.

### 7.3 Résultat de l'AUTO MIX

Toutes les décisions de l'automatisme peuvent être consultées et modifiées :

- **Ligne de clip gain de la voix :** le volume de la parole est stabilisé par une ligne sur le take, dans une plage allant jusqu'à 9 dB vers le haut ou vers le bas. Votre propre correction se superpose en seconde couche.
- **Ducking sous forme d'automation de volume :** l'abaissement de la musique et de l'ambiance sous la parole figure sous forme de courbe dans l'automation de volume de la piste concernée.
- **Valeurs dans la tranche :** l'EQ, le compresseur, le De-Esser et les autres modules reçoivent les valeurs calculées. Clic droit sur une touche \> **Afficher...** montre le module verrouillé avec ces valeurs.

La musique, les effets, l'ambiance et le son direct disposent chacun de leur propre protection des crêtes. Elle n'intervient que si le fichier final dépasserait sinon la limite True Peak du profil. Un impact fort dans la musique n'écrase donc plus tout le tapis.

Si **AUTO MIX** s'allume en bleu, le mix enregistré ne correspond plus au projet, par exemple après un nouvel enregistrement ou une coupe. Appuyez alors de nouveau sur le bouton.

Après une mise à jour de l'app, **AUTO MIX** peut s'allumer en bleu même pour un projet inchangé, car le calcul a changé. Appuyez alors de nouveau sur le bouton.

### 7.4 Réglages possibles en mode Assist

- Les faders des pistes peuvent être déplacés. Les faders du groupe VOICE et du master sont fixes en mode Assist (affichage **FIXED**).
- Les touches de la tranche ne font qu'activer et désactiver les modules. Le réglage des modules est confié à l'automatisme.
{{- Les slots d'insert pour plug-ins sont visibles, mais ne sont actifs qu'en mode Manual.
}{}}- Vous pouvez consulter les sorties, sends, groupes et bus AUX, mais ne les modifier qu'en mode Manual.

Pour mixer vous-même, passez en mode Manual avec **MANUAL**. Le mix de l'AUTO MIX est alors repris intégralement comme point de départ ([chapitre 8](#k8)).

## 8 Mode Manual : table de mixage, tranche, groupes, master

En mode Manual, voyzSESSION PRO est une DAW complète et vous mixez vous-même. L'app ne modifie aucun fader, l'écoute se fait sans traitement supplémentaire, et l'export écrit dans le fichier exactement ce que vous entendez.

### 8.1 Passer en mode Manual

Cliquez sur **MANUAL** dans la barre de transport. Le changement fonctionne aussi pendant la lecture et se fait en fondu, sans clic.

Déroulement habituel : enregistrer en mode Assist et lancer **AUTO MIX**, puis passer en mode Manual. La tranche, les modules, les lignes de niveau et le ducking sont repris tels qu'ils sonnaient en dernier. Vous corrigez ensuite les passages que vous souhaitez autrement.

| Fonction                      | Assist                                   | Manual                                                        |
|-------------------------------|------------------------------------------|---------------------------------------------------------------|
| Bouton AUTO MIX               | visible                                  | masqué                                                        |
| Touches de la tranche         | activation/désactivation seulement       | activation/désactivation, ouvre le module pour modification   |
{{| Slots d'insert (plug-ins)     | visibles, inactifs                       | actifs                                                        |
}{}}| Automation                    | désactivée (affichage AUTO en gris)      | Read, Touch, Latch, Write, Trim                               |
| Faders VOICE et master        | fixes (affichage FIXED)                  | libres                                                        |
| Sorties, sends, groupes, AUX  | consultation                             | modification                                                  |
{{| Polarité (Ø) et BYP           | visibles, non utilisables                | utilisables                                                   |}{| Polarité (Ø)                  | visible, non utilisable                  | utilisable                                                    |}}
| Saturate et réverbération     | inaudibles                               | audibles                                                      |
| Normalisation                 | toujours, par l'AUTO MIX                 | uniquement avec la case « Normaliser » de la fenêtre d'export |

Si le mix écrête en mode Manual, un limiteur en sortie protège l'ouïe. L'app signale alors que l'export écrêterait. Dans ce cas, baissez le fader master ou cochez la case « Normaliser » lors de l'export.

### 8.2 Console de mixage

Vous ouvrez la table de mixage avec **MIXER** {{dans la barre d'en-tête. De gauche}{dans la barre d'en-tête. Elle fait partie de l'abonnement ([section 1.4](#k1-4)). De gauche}} à droite se trouvent les pistes, les groupes (d'abord VOICE et IT, puis les vôtres), les bus AUX et les VCA. Cette zone peut défiler latéralement. {{À droite se trouvent, fixes, le master et la tranche CUE.}{À droite se trouve, fixe, le master.

Au-dessus des tranches se trouvent des touches pour leurs zones : **DSP**, **SENDS**, **ENTRÉE / SORTIE**, **AUTOMATION**, **PAN** et **LINK / VCA**. Par défaut, Entrée / sortie et Link / VCA sont masquées. Moins vous affichez de zones, plus les tranches sont grandes.}}

Chaque piste a une tranche comportant les zones suivantes, de haut en bas :

1.  **Touches DSP :** les neuf modules de traitement intégrés ([chapitre 9](#k9))
2.  **ENTRÉE :** entrée de l'interface. À droite du titre se trouve la touche **Ø** pour la polarité.
{{3.  **INSERTS :** cinq emplacements pour plug-ins ([chapitre 10](#k10)). À droite du titre se trouve la touche **BYP**.
4.  **SENDS :** cinq emplacements pour des sends vers des bus AUX ([section 8.5](#k8-5))
5.  **SORTIE :**}{3.  **SENDS :** trois emplacements pour des sends vers des bus AUX ([section 8.5](#k8-5))
4.  **SORTIE :**}} destination de la piste, à choisir par clic ([section 8.4](#k8-4))
6.  Mode d'automation ([chapitre 11](#k11))
7.  **PAN :** position dans l'image stéréo, **BAL** pour les pistes stéréo
8.  **LINK** et **VCA** ([section 8.7](#k8-7))
9.  Fader avec indicateur de niveau, plage de moins l'infini à +12 dB. Le fader utilise toute la hauteur libre de la fenêtre.
10. **S**, **M**, touche d'enregistrement et **I :** solo, mute, armement, écoute de l'entrée
11. Rôle et nom

Dans les deux modes, le fader agit après les modules de traitement{{ et les plug-ins}{}} de la piste.

- **Ø** inverse la polarité de la piste. C'est le premier étage de la tranche, avant même la réduction de bruit. La polarité ne peut être commutée qu'en mode Manual.
{{- **BYP** contourne d'un coup tous les plug-ins de la tranche. Un nouveau clic les réactive. La touche n'est utilisable qu'en mode Manual et seulement si un plug-in est chargé.
}{}}- **I** correspond à la touche I de l'en-tête de piste ([section 4.1](#k4-1)).{{ Alt+clic agit sur toutes les pistes.}{}}
{{- **Protection solo :** Cmd+clic sur **S**.}{- **Protection solo** (avec un clavier connecté) : maintenez Cmd et touchez **S**.}} Les autres solos ne rendent alors plus cette piste muette. La touche affiche (S).
{{- **Protection d'enregistrement :** Cmd+clic sur la touche d'enregistrement. La piste ne peut alors pas être armée, ni par Alt+clic, ni via l'en-tête de piste, ni depuis la surface de contrôle.}{- **Protection d'enregistrement** (avec un clavier connecté) : maintenez Cmd et appuyez sur la touche d'enregistrement. La piste ne peut alors pas être armée, même via l'en-tête de piste.}} La touche affiche son symbole entre parenthèses.
- **Rôle :** un clic sur le rôle en bas de la tranche le modifie, comme dans l'en-tête de piste.

La polarité, la protection solo et la protection d'enregistrement peuvent être annulées et sont enregistrées avec le projet.

Par clic droit sur une tranche ou sur un emplacement libre de la table de mixage, vous accédez à :

- **Affichage de la tranche :** affiche ou masque des zones dans toutes les tranches. Au choix : Touches DSP,{{ Inserts,}{}} Sends, Entrée / sortie, Mode d'automation, Pan et Link / VCA.
- **Types de tranches affichés :** affiche ou masque individuellement les pistes, groupes, AUX, {{VCA ainsi que master et cue}{VCA et le master}}. **Tout afficher** affiche à nouveau tout. Les tranches masquées continuent d'agir.
- **Les membres du VCA suivent le VCA** ([section 8.7](#k8-7))

L'app retient ces réglages pour tous les projets. Dans le menu contextuel d'une tranche, vous combinez aussi deux pistes mono en une piste stéréo ou les séparez de nouveau.

À côté du fader, une barre cyan indique la réduction de gain (gain reduction) du compresseur, avec des repères à 6 et 12 dB.

### 8.3 Touches DSP

Chaque tranche comporte une grille de neuf touches. Dans le sens de la lecture, elle correspond à l'ordre dans le trajet du signal :

|                  |                  |                  |
|------------------|------------------|------------------|
| REPR Restauration  | NR Réduction de bruit | EQ Égaliseur     |
| TAME Résonance   | DES De-Esser     | CMP Compresseur  |
| BRTH De-Breath   | SAT Saturate     | REV Réverbération |

- L'activation ouvre le module, la désactivation le ferme. Si un module est déjà activé, le premier clic ouvre seulement la fenêtre.
- **Changer l'ordre :** EQ, TAME, DES, CMP, BRTH et SAT peuvent être déplacés à un autre emplacement{{, comme des inserts}{}}. Un astérisque bleu indique que l'ordre a été modifié. Clic droit \> Ordre standard le rétablit. REPR et NR sont fixes au début, REV est fixe à la fin. Ces touches portent un petit point.
- Une touche grise portant la mention « Mode Manual uniquement » n'agit qu'en mode Manual.

Les pistes hors voix (musique, ambiance, son direct, etc.) ont la même grille. Les neuf modules peuvent être activés sur chaque piste, même avec les rôles « Aucun rôle » et « Prémix IT ». Sur toutes les pistes, SAT et REV n'agissent qu'en mode Manual. Sur les pistes hors voix, REPR ne contient que le De-Click, pas le De-Plosive.

Le rôle détermine les modules activés par défaut en mode Assist :

- Avec « Aucun rôle » et « Prémix IT », tous les modules sont désactivés. L'AUTO MIX n'en active aucun non plus.
- **DES** n'est activé que sur les pistes voix et son direct, **BRTH** uniquement sur les pistes voix.
- Vous pouvez activer le **dé-esseur** sur n'importe quelle piste. En dehors de la voix, il démarre avec ALLROUND, car SINGLE VOCAL ne réagit qu'aux sifflantes d'une voix ([section 9.5](#k9-5)).
- **NR** est désactivé sur chaque piste.

**Changer de rôle :** lorsqu'une piste hors voix reçoit un autre rôle, EQ, CMP et DES prennent en mode Assist le réglage par défaut du nouveau rôle. Une touche que vous avez vous-même commutée reste telle quelle. Si vous passez d'un autre rôle à « Aucun rôle » ou « Prémix IT », EQ, TAME, DES et CMP sont toujours désactivés. En mode Manual, les touches restent telles quelles lors d'un changement de rôle. Lorsqu'une piste hors voix devient une piste voix ou inversement, les modules repartent du réglage par défaut dans les deux modes ; NR, REV{{, les inserts et les sends}{ et les sends}} sont conservés.

### 8.4 Groupes et sorties

Chaque piste, chaque groupe et chaque bus AUX a une sortie. Un groupe réunit les pistes dont la sortie pointe vers lui. Un bus AUX est alimenté par des sends ([section 8.5](#k8-5)). Les groupes et les bus AUX ont la même tranche : fader, mode d'automation, **S** et **M**,{{ cinq emplacements d'insert,}{}} sends, sortie, le champ **VCA** et une grille avec **EQ**, **TAME**, **CMP** et **REV**, active uniquement en mode Manual.

**VOICE et IT :** un nouveau projet a deux groupes. Les pistes voix vont dans VOICE, toutes les autres pistes dans IT, c'est-à-dire la version internationale sans la voix. Tous deux sont des groupes ordinaires : vous pouvez les rediriger et les supprimer comme n'importe quel autre. En mode Assist, le fader de VOICE est fixe (affichage **FIXED**).

**Choisir la sortie d'une piste :** cliquez dans la tranche sur le champ sous **SORTIE**, ou choisissez **Sortie** dans le menu contextuel de l'en-tête de piste. Au choix :

- **Master**
- chaque groupe et chaque bus AUX
- **Nouveau groupe** et **Nouvel AUX :** crée le bus et y dirige la piste
- **Aucune sortie :** la piste ne va pas dans le mix.

Les destinations qui fermeraient une boucle sont verrouillées et portent la mention « (fermerait une boucle) ». Si la piste cliquée fait partie de plusieurs pistes sélectionnées, le choix vaut pour toutes les pistes sélectionnées. Ainsi, avec **Nouveau groupe**, vous placez plusieurs pistes sur un nouveau groupe en une seule étape. Vous ne modifiez les sorties qu'en mode Manual. En mode Assist, la première entrée **Modifier en Manual** passe en mode Manual. Chaque modification peut être annulée.

**Groupe dans un groupe :** les groupes et les bus AUX ont eux aussi un champ sous **SORTIE**. Il vous permet de diriger un groupe vers un autre groupe ou vers un bus AUX. Un bus réglé sur **Aucune sortie** n'est pas entendu dans le mix.

**Rôle et sortie :** une nouvelle piste suit le groupe de son rôle. Si vous changez le rôle d'une piste qui allait dans le groupe de son ancien rôle, la sortie passe au groupe du nouveau rôle. Une sortie choisie autrement est conservée.

**S et M sur les groupes et bus AUX :** **M** coupe la sortie et les sends du bus. **S** met le bus en solo. Les pistes et bus qui y arrivent restent audibles.

**Renommer et supprimer :** un clic sur le nom d'une tranche de groupe ou d'AUX ouvre un menu avec **Renommer le groupe...** ou **Renommer l'AUX...** et **Supprimer le groupe** ou **Supprimer l'AUX**. La suppression n'est possible qu'en mode Manual. VOICE et IT se renomment et se suppriment de la même façon. Si le bus est encore utilisé, une demande de confirmation nomme les sorties, sends et sidechains qui pointent vers lui. Après la suppression, ces sorties sont réglées sur **Aucune sortie**. Les pistes concernées sont donc muettes jusqu'à ce que vous choisissiez une nouvelle sortie. Les sends et sidechains vers le bus sont retirés. Annuler (Cmd+Z) rétablit tout, y compris un groupe VOICE ou IT supprimé. Les nouvelles pistes d'un rôle dont le groupe manque vont sur le master.

Un projet peut avoir jusqu'à 32 groupes et bus AUX propres. VOICE et IT ne sont pas comptés.

### 8.5 Bus AUX et sends

Un send dérive une partie du signal d'une piste vers un bus AUX, en plus de la sortie. Exemple typique, une réverbération commune : plusieurs pistes envoient une part vers un bus AUX {{qui porte la réverbération, sous forme de **REV** ou de plug-in.}{sur lequel la réverbération **REV** est activée.}}

**Créer un send :** cliquez sur un emplacement vide de la zone **SENDS**. Le menu affiche les bus AUX et vos propres groupes ainsi que **Nouvel AUX**. Un nouveau bus AUX s'appelle « AUX 1 », « AUX 2 », etc. et va sur le master. La fenêtre du send s'ouvre ensuite. Un nouveau send commence à -inf, afin que rien ne change dans le son tant que vous ne le montez pas.

**Commande sur l'emplacement :** l'emplacement affiche la destination et le niveau. Un P placé devant signifie pré-fader. Glisser vers le haut ou le bas modifie le niveau. Sous -60 dB, le send passe à -inf. {{Alt+clic le règle sur 0 dB, un clic ouvre la fenêtre du send.}{Touchez l'emplacement pour ouvrir la fenêtre du send.}}

| Élément           | Fonction |
|-------------------|----------|
| Niveau            | -inf à +12 dB, double-clic pour 0 dB |
| Pan               | Position dans l'image stéréo de la destination, seulement si « Pan suit la piste » est désactivé |
| Pré-fader         | Prélèvement avant le fader de la piste. Désactivé par défaut (après le fader). |
| Pan suit la piste | Le send reprend le pan de la piste. Activé par défaut. |
| Send muet         | Coupe le send |
| Destination...    | Choisir un autre bus |
| Retirer le send   | Supprime le send |

Un send pré-fader se tait lui aussi quand la piste est en mute. En mode Assist, la fenêtre affiche les valeurs verrouillées, avec le bouton **Modifier en Manual**. Les modifications des sends peuvent être annulées.

**Sends sur les bus :** les groupes et les bus AUX ont eux aussi {{cinq emplacements}{des emplacements}} de send. Leur destination peut être tout autre groupe et tout autre bus AUX, y compris VOICE et IT.

### 8.6 Sidechain

Grâce à un sidechain, {{un plug-in ou une bande}{une bande}} d'EQ réagit à un autre signal que le sien. Exemple : la musique ne recule que lorsque quelqu'un parle. La source est toujours le signal qui entre dans un bus AUX ou dans l'un de vos propres groupes. Déroulement typique :

1.  Sur la piste voix, créez un send avec **Nouvel AUX** et montez-le.
2.  Réglez la sortie du nouveau bus AUX sur **Aucune sortie**. Il n'est alors pas entendu et sert uniquement de source.
3.  {{Dans le plug-in ou la bande}{Dans la bande}} d'EQ de la piste de musique, choisissez ce bus AUX comme sidechain.

{{**Plug-ins :** dans la fenêtre d'un plug-in sur une piste, la ligne **Sidechain** figure en haut. Vous y choisissez **Aucun sidechain** ou un bus. Si le plug-in n'a pas d'entrée sidechain, le choix est verrouillé. Les bus qui fermeraient une boucle sont verrouillés et portent la mention « (fermerait une boucle) ». Le choix peut être annulé.

}{}}**Bandes d'EQ :** les cloches et plateaux du module EQ d'une piste ont la touche **SC**. Elle choisit ce qu'écoute le détecteur de la bande : **Signal propre de la bande** ou un bus. Le sidechain agit avec **DYN** ([section 9.3](#k9-3)). Dans le menu **ANALYZER**, l'entrée **SC** affiche le spectre du sidechain en ligne pointillée de la couleur de la bande, sur la même échelle que le threshold. Vous ne réglez **SC** qu'en mode Manual. La touche n'existe pas sur les groupes, les bus AUX et le master.

Si un bus est supprimé, {{tous les plug-ins et bandes d'EQ qui l'écoutent perdent leur sidechain. Pour les bandes d'EQ, **DYN** se désactive alors aussi.}{toutes les bandes d'EQ qui l'écoutent perdent leur sidechain. **DYN** se désactive alors aussi.}}

**Key voix de l'AUTO MIX :** avec les styles de mixage **Reportage / magazine**, **Podcast / talk** et **Bande-annonce / promo**, l'AUTO MIX crée le bus AUX « Key voix » sans sortie si le projet contient de la musique ou de l'ambiance. Toutes les pistes voix et son direct l'alimentent via un send pré-fader à 0 dB. Sur les pistes de musique et d'ambiance, l'AUTO MIX place dans le module EQ quatre cloches dynamiques à 500 Hz, 1 kHz, 2 kHz et 4 kHz qui écoutent ce bus. Les bandes complètent le ducking de l'automation de volume ([section 7.1](#k7-1)). Les pistes d'effets ne reçoivent pas de telles bandes, pas plus que les pistes dont vous conservez l'automation avec **Garder ma version**. En mode Assist, vous voyez les bandes par clic droit sur **EQ** \> **Afficher...**, en mode Manual vous pouvez les modifier. Avec un autre style de mixage, l'AUTO MIX suivant retire les bandes. Le bus AUX reste en place jusqu'à ce que vous le supprimiez.

### 8.7 VCA et Links

**VCA :** un fader VCA modifie ensemble le volume de plusieurs tranches, mais ne transporte lui-même aucun audio. Son niveau et son automation s'ajoutent au fader de chaque membre. Les membres peuvent être des pistes, des groupes et des bus AUX.

- **Affecter :** cliquez dans la tranche sur le champ **VCA** et choisissez **Aucun VCA**, un VCA existant ou **Nouveau VCA**. Un nouveau VCA s'appelle « VCA 1 », « VCA 2 », etc. Un projet a jusqu'à huit VCA.
- **Tranche VCA :** elle se trouve après les bus AUX et dispose d'un fader, de **S**, **M** et du mode d'automation. Au-dessus du fader figure le nombre de membres. **S** et **M** agissent sur tous les membres. Par clic droit, vous choisissez **Renommer le VCA...** ou **Supprimer le VCA**. Après la suppression, les membres sonnent sans la part du VCA.
- **Les membres du VCA suivent le VCA :** cette entrée se trouve dans le menu contextuel de la table de mixage. Elle est activée par défaut. Le fader d'un membre affiche alors la somme de sa propre valeur et du VCA, et le déplacer modifie la valeur propre. Si l'entrée est désactivée, le fader reste sur sa propre valeur et une marque indique la somme. En fin de course du fader et avec un VCA à -inf, cela vaut aussi lorsque l'entrée est activée.
- **Timeline :** dans l'affichage Volume d'un membre, une ligne bleue portant l'inscription VCA montre ce qui agit au final : courbe propre, valeur du VCA et courbe du VCA. Elle sert uniquement à l'affichage. C'est la courbe propre qui se modifie.
- Si le groupe VOICE est membre d'un VCA, le fader de celui-ci est fixe en mode Assist, comme le fader de VOICE.

**Links :** un Link relie des pistes, de sorte que volume, mute, solo et armement réagissent ensemble. Cliquez dans la tranche d'une piste sur le champ **LINK** et choisissez **Aucun Link**, un Link existant ou **Nouveau Link**. Un nouveau Link s'appelle « Link 1 », « Link 2 », etc. Un projet a jusqu'à 16 Links. Le sous-menu **Réglages de ...** contient **Link actif**, **Lier le volume**, **Lier le mute**, **Lier le solo**, **Lier l'enregistrement**, **Renommer le Link...** et **Supprimer le Link**.

- Les faders se déplacent de façon relative : chaque membre varie de la même valeur en dB.
- {{Maintenez Control enfoncée pour suspendre le Link lors d'une manipulation isolée. }{}}**Suspendre tous les Links (embrayage)** désactive temporairement tous les Links. L'embrayage n'est pas enregistré.
- Les Links agissent dans la table de mixage{{, dans l'en-tête de piste et sur la surface MCU}{ et dans l'en-tête de piste}}. Une piste protégée contre l'enregistrement n'est pas armée, même via un Link.

### 8.8 Master

Le master est la somme qui est exportée.

- Fader master avec automation.
- **PRE-GAIN** (jusqu'à 24 dB vers le haut ou vers le bas) avant le fader. C'est ici que l'AUTO MIX dépose sa correction de niveau, afin que le fader soit sur 0 dB après le passage en mode Manual. Faire glisser modifie la valeur, Shift permet des pas fins, un double-clic la remet à 0.
- **EQ** et **CMP** (compresseur de bus), uniquement en mode Manual.
- **Indicateurs de niveau :** niveau crête gauche et droite ainsi que le loudness en LUFS, en valeurs momentanée, court terme et intégrée. La grande valeur LUFS I s'affiche en vert si elle s'écarte d'au plus 1 LU de la cible, en orange jusqu'à 3 LU et en rouge au-delà.
- **LRA** : la plage de loudness, c'est-à-dire l'ampleur des variations de loudness sur l'ensemble du programme.
- Indicateur **CLIP** : s'allume après un écrêtage. Un clic sur la tranche le réinitialise.
- **MONO** et **DIM** en bas de la tranche master : **MONO** restitue le mix en mono sur les haut-parleurs (L+R), **DIM** abaisse les haut-parleurs de 20 dB. Les deux n'agissent que sur les haut-parleurs, pas sur l'export ni sur les indicateurs de niveau, et ne sont pas enregistrés.

{{La tranche dédiée **CUE** alimente le circuit casque (**CASQUE**) et comporte un emplacement d'insert.

}{}}## 9 Les modules de traitement

Chacun des neuf modules de traitement a sa propre fenêtre. Toutes les fenêtres sont construites de la même manière, pour que vous vous repériez immédiatement dans chaque module. L'affichage repose sur les mêmes valeurs que celles qu'utilisent l'écoute et l'export.

**Structure des fenêtres**

- **En-tête :** à gauche le bouton marche/arrêt, à côté le nom du module et le nom de la piste. Suit l'état avec un point de couleur. À droite figurent, selon le module, le menu des presets, d'autres menus et **Revenir à l'AUTO MIX**.
- **Graphique :** montre ce que fait le module. La courbe effective est claire, ce qui est mesuré (spectre, évolution du niveau) apparaît en surface bleu-violet, la réduction de niveau en cyan. Les bandes et sections ont leurs propres couleurs. À droite du graphique, de nombreux modules affichent des indicateurs de niveau, par exemple IN, OUT et GR.
- **Barre de puces** sous le graphique : modes de fonctionnement, touches d'écoute et, pour certains modules, une touche avec une valeur en dB qui règle la plage d'affichage du graphique. Une ligne d'information indique la latence et les propriétés fixes du module.
- **Barre de réglages :** les réglages par groupes avec titre, par exemple LEVEL, TIME et OUTPUT.

Les libellés des réglages, commutateurs, onglets et groupes sont en anglais dans toutes les langues. L'état, les légendes, les indications et les menus apparaissent dans la langue de l'app.

**État dans l'en-tête**

- « Valeurs de l'AUTO MIX » (point bleu)
- « Modifié (diffère de l'AUTO MIX) » (point orange)
- « Pas encore d'AUTO MIX - affiche l'écoute »
- « Pas encore analysé - enregistrez un take ou lancez AUTO MIX »
- « Assist : lecture seule - modifier en Manual »

**Revenir à l'AUTO MIX** rétablit les valeurs de l'automatisme. EQ, COMP, DE-ESS, TAME et SATURATE disposent de ce bouton.

**Utilisation**

- Vous réglez les réglages en les faisant glisser verticalement. Dans EQ, COMP, DE-ESS, TAME et SATURATE, un clic sans glisser ouvre un champ dans lequel vous saisissez la valeur.
- Les fenêtres restent devant la fenêtre principale, même pendant la lecture. Leur taille peut être modifiée, seule la fenêtre de réverbération a une taille fixe.
{{- Cmd+Z,}{- Avec un clavier connecté, Cmd+Z,}} Cmd+Shift+Z, Cmd+S et la barre d'espace fonctionnent aussi lorsqu'une fenêtre de module est au premier plan.

**En mode Assist**, clic droit sur la touche de la tranche \> **Afficher...** ouvre le module verrouillé. Les réglages sont assombris et affichent les valeurs avec lesquelles l'écoute calcule. Sous le module figurent « Réglé par l'**AUTO MIX** » et « Assist : affichage seul ». Le bouton **Modifier en Manual** passe en mode Manual et déverrouille le module. Pour EQ et COMP sur les groupes et le master, l'indication est « Groupes et master : uniquement en mode Manual ».

**Presets** (EQ, DE-ESS, TAME, SATURATE, REPAIR et REVERB) : le bouton affiche le nom du preset auquel le réglage correspond. Après une modification, un astérisque le suit. Le menu contient les presets d'usine classés par catégories, ainsi que {{« Utilisateur », « Enregistrer le preset... » et « Afficher le dossier des presets ». Les presets personnels se trouvent sous `~/Library/Application Support/voyzSESSION/Presets/`.}{« Utilisateur » et « Enregistrer le preset... ». Vous y retirez un preset personnel avec **Supprimer le preset**.}} En mode Assist, les presets ne peuvent pas être chargés. Le compresseur a son propre menu de presets (voir [9.6](#k9-6)), NR et DE-BREATH n'ont pas de presets.

### 9.1 REPR : Restauration (De-Click et De-Plosive)

Le De-Click retire les clics et les bruits de bouche, le De-Plosive abaisse les plosives sur P et B en dessous de 240 Hz. La fenêtre s'appelle REPAIR.

[[IMG:repr.png|Le module REPAIR avec De-Click et De-Plosive]]

Le graphique montre en haut toute la piste et en dessous une loupe autour de la tête de lecture. Les clics trouvés apparaissent sous forme de points au-dessus de la forme d'onde. La légende distingue « Enregistrement » et « Retiré par De-Click » (cyan). La ligne d'information indique la latence (0 ms) et le nombre de clics réparés, aussi par minute.

La barre de réglages comporte deux groupes, chacun avec son propre bouton marche/arrêt dans le titre : **DE-CLICK** et **DE-PLOSIVE**.

| Réglage        | Plage       | Réglage par défaut | Fonction |
|----------------|-------------|--------------------|----------|
| SENSITIVITY    | 0 à 10      | 4                  | Nombre de clics détectés, une valeur plus élevée inclut aussi des clics plus faibles |
| FREQUENCY SKEW | -10 à +10   | 0                  | Décale la détection et la réparation vers des fréquences plus graves ou plus aiguës |
| CLICK WIDENING | 0 à 10 ms   | 4 ms               | Prolonge la réparation autour de chaque clic, pour les clics avec traîne |

Un double-clic remet un réglage sur sa valeur par défaut{{, avec la touche Shift enfoncée vous réglez finement}{}}. **CLICKS ONLY** ne lit que ce que le De-Click retire. Cela n'agit qu'en lecture, jamais à l'export. Le De-Plosive travaille en direct et sans latence avec des réglages fixes. Il n'agit que sur les pistes voix.

REPAIR n'a pas de presets d'usine, vous pouvez enregistrer vos propres presets. En mode Assist, le De-Click ne travaille pas sur les pistes voix. L'état y est « Assist : réglage fixe, activer avec REPR ». En mode Manual, vous activez le De-Click et le De-Plosive dans le module.

### 9.2 NR : Réduction de bruit

NR retire les bruits de fond réguliers comme les ventilateurs, le ronflement ou le bruit de la pièce. Un réseau neuronal sépare pour cela la voix et le bruit.

[[IMG:nr-2.png|Le module NR avec le réglage AMOUNT]]

Comme pour tous les modules, le bouton marche/arrêt se trouve à gauche dans l'en-tête. L'état est « Actif en direct à l'écoute et à l'export », « NR est désactivé - activez-le en haut à gauche », « Pas de NR pendant l'écoute de l'entrée (piste armée) » ou « Démarre avec la lecture ».

Pendant la lecture, le graphique montre le spectre : l'entrée sous forme de ligne, la sortie sous forme de surface et ce qui est retiré en cyan. Sans lecture, on lit « Lancez la lecture pour voir les niveaux ».

Le groupe **REDUCTION** a un seul réglage, **AMOUNT** (0 à 100, réglage par défaut 100). Un double-clic le règle sur 100{{, avec la touche Shift enfoncée vous réglez finement}{}}. La modification agit immédiatement sur l'écoute.

NR est disponible sur toutes les pistes, sur les pistes voix et sur toutes les pistes hors voix. Il est désactivé par défaut, et l'AUTO MIX ne l'active pas non plus. En mode Assist, la touche NR ne fait qu'activer et désactiver, en mode Manual elle ouvre le module.

### 9.3 EQ : Égaliseur

L'EQ modifie le son d'une piste, par exemple pour rendre une voix plus claire ou plus chaude, ou pour atténuer des fréquences qui résonnent.

[[IMG:eq.png|Le module EQ avec analyseur, bandes et réglages dynamiques]]

Outre les éléments habituels, l'en-tête contient le menu des presets et le bouton **ANALYZER**. Sous le graphique se trouvent neuf boutons de bande avec fréquence et gain : Low cut (passe-haut, 20 Hz à 1 kHz, 12 dB/oct), Bell 1 à Bell 5, High shelf, High cut (passe-bas, 1 à 20 kHz, 12 dB/oct, désactivé par défaut) et Air (plateau, 8 kHz, désactivé par défaut). Un « D » sur le bouton de bande signale une bande dynamique, un « S » une bande écoutée en solo. Vous pouvez faire glisser les points de bande dans le graphique.{{ La molette sur un point modifie le facteur de qualité.}{}} Le graphique dessine chaque courbe de bande en trait fin et la courbe globale en clair. À droite, IN et OUT montrent le niveau avant et après l'EQ.

La barre de réglages s'applique à la bande choisie. Groupe **BAND** :

| Réglage   | Plage                                                                   |
|-----------|-------------------------------------------------------------------------|
| FREQ (Hz) | Fréquence en Hz                                                         |
| GAIN (dB) | -18 à +18 dB                                                            |
| Q         | Cloches 0,15 à 14, plateaux 0,1 à 10, coupe-bas et coupe-haut 0,3 à 4   |

S'y ajoutent le bouton marche/arrêt de la bande et **SOLO**. {{SOLO (ou Alt+clic sur un point de bande, tant qu'il est maintenu) ne lit}{SOLO ne lit}} que la plage de fréquences de cette bande. Cela fonctionne aussi en mode Assist et n'agit jamais sur l'export.

Groupe **DYNAMICS** : les cloches et les plateaux peuvent être rendus dynamiques avec **DYN**. La bande réagit alors au niveau et n'abaisse par exemple une fréquence que lorsqu'elle devient trop forte. Réglages : **RANGE** (-24 à +24 dB), **THRESHOLD** (-80 à 0 dB), **ATTACK** (0,1 à 500 ms), **RELEASE** (5 ms à 5 s). Avec **AUTO**, le temps de retour s'adapte au matériau, le réglage RELEASE est alors au repos.

**Sidechain :** avec **SC**, la bande dynamique écoute un bus AUX au lieu de son propre signal. Le menu propose « Signal propre de la bande » et les bus AUX existants. Un bus qui fermerait une boucle est verrouillé et porte la mention « (fermerait une boucle) ». Sans bus AUX, on lit « Aucun bus AUX ». SC agit avec DYN. La ligne à côté des réglages indique alors par exemple « Le détecteur écoute ... (sidechain) ». Dans l'analyseur, le niveau du sidechain apparaît en ligne pointillée de la couleur de la bande, marquée SC. Le sidechain existe sur les pistes, pas sur les groupes ni le master. La création d'un bus AUX est décrite {{au chapitre 8}{à la [section 8.5](#k8-5)}}.

**Analyseur :** il affiche des niveaux par bandes de sixième d'octave. Le menu **ANALYZER** propose :

- Affichage : **POST** (après l'EQ), **PRE+POST** (avant l'EQ en ligne, après l'EQ en surface, accentuation en clair, atténuation en cyan), **OFF** et **SC** (ligne du sidechain).
- Résolution : Basse (1024) à Maximale (8192).
- Vitesse : Très lent à Très rapide.
- Plage : 60, 90 ou 120 dB.
- Tilt : OFF, 3.0 ou 4.5 dB/oct.
- Freeze (maintien des crêtes). Un trait bleu sur le bouton indique que Freeze est actif.

La légende en bas à gauche du graphique indique ce qui est affiché.

### 9.4 TAME : Résonance

TAME détecte les sons isolés gênants, tranchants ou résonnants et ne les abaisse qu'au moment où ils apparaissent.

[[IMG:tame.png|Le module TAME (résonance)]]

Le graphique montre le spectre d'entrée sous forme de surface (axe des fréquences en haut). L'abaissement creuse des vallées depuis le haut dans la surface sous la ligne zéro. **MAX CUT** y figure en ligne pointillée, que vous pouvez faire glisser avec la poignée à gauche. « MAX » indique l'abaissement le plus important. Dans l'en-tête, deux boutons fléchés à gauche du champ des presets font défiler les presets.

**Bandes de sensibilité :** avec jusqu'à huit bandes, vous déterminez dans quelles plages de fréquences TAME travaille plus ou moins fortement. Formes : Low cut, Low shelf, Bell, Band pass, Band reject, Tilt, High shelf, High cut.

- Un double-clic sur un emplacement libre crée une bande (Low cut au bord gauche, High cut au bord droit, sinon Bell). Un double-clic sur un point de bande active ou désactive la bande.
- Clic droit sur un emplacement libre : « Ajouter ... » avec la forme. Clic droit sur un point de bande : choisir la forme, « Contourner la bande » ou « Activer la bande », « Supprimer la bande ».
- Pour la bande choisie, un panneau de bande apparaît dans le graphique : marche/arrêt, les huit formes, **FREQ**, **DEPTH** et, selon la forme, **Q** ou **SLOPE**, ainsi qu'une corbeille.{{ La molette sur un point modifie Q ou SLOPE.}{}}

| Réglage         | Plage           | Fonction |
|-----------------|-----------------|----------|
| DEPTH           | 0 à 10          | Intensité de l'abaissement |
| DETAIL          | 0 à 10          | Finesse de séparation des sons isolés |
| ATTACK, RELEASE | 0 à 10          | Temps d'attaque et de retour |
| TILT, LO et HI  | 0,1 à 10        | DETAIL, ATTACK et RELEASE séparément pour les graves et les aigus |
| MAX CUT         | OFF à 24 dB     | Abaissement maximal |
| WET TRIM        | -18 à +18 dB    | Niveau du signal traité |
| MIX             | 0 à 100         | Part du signal traité |
| OUT             | -18 à +18 dB    | Niveau de sortie |

Les groupes s'appellent AMOUNT (DEPTH, DETAIL), TIME (ATTACK, RELEASE), TILT, SCALE (MAX CUT, WET TRIM) et OUTPUT (MIX, OUT).

Barre de puces : **SOFT** / **HARD** (fonctionnement doux ou énergique), **BYPASS** (comme le bouton marche/arrêt), **DELTA** (ne lit que ce qui est retiré), **LOW LATENCY** et la plage d'affichage. La ligne d'information indique la latence. Sans LOW LATENCY, elle peut porter la mention « faible latence pendant l'écoute de la piste ».

Il existe 15 presets d'usine dans les catégories Général, Parole, Mix et Musique, par exemple « Voix - point de départ ».

### 9.5 DES : De-Esser

Le De-Esser adoucit les sons S, CH et Z trop aigus, sans rendre la voix terne. La fenêtre s'appelle DE-ESS.

[[IMG:deesser.png|Le module DE-ESS]]

Dans la barre de puces sous le graphique se trouvent les commutateurs **SINGLE VOCAL** / **ALLROUND** (voix seule ou matériel mixé) et **WIDE** / **SPLIT** (abaisser tout le signal ou seulement la plage de fréquences agressive).

Le graphique comporte deux parties. À gauche, **DETECTOR BAND** montre la plage de fréquences à laquelle le De-Esser réagit (avec SPLIT : DETECTOR BAND - SPLIT REDUCTION). Vous pouvez y faire glisser les limites. À droite figure l'évolution du niveau : niveau du détecteur en surface, entrée en ligne, abaissement en cyan. Le threshold est une ligne que vous pouvez faire glisser. Juste à droite, DET et GR affichent le niveau du détecteur et l'abaissement.

| Réglage   | Plage                    | Fonction |
|-----------|--------------------------|----------|
| THRESHOLD | -INF à 0 dB              | Seuil de déclenchement |
| RANGE     | 0 à 24 dB                | Abaissement maximal |
| HIGH-PASS | 2 à 20 kHz               | Limite inférieure de la bande du détecteur |
| LOW-PASS  | 2 à 20 kHz               | Limite supérieure de la bande du détecteur |
| LOOKAHEAD | 0 à 15 ms, ON ou OFF     | Agit déjà juste avant le son S |

Les groupes s'appellent LEVEL, DETECTOR et TIME. **TRIGGER** et **REMOVED** en haut du graphique de gauche lisent respectivement le signal auquel le De-Esser réagit et ce qui est retiré. Pendant l'écoute, l'indication correspondante figure dans le graphique. La ligne d'information indique la latence en vigueur. En mode Assist, RANGE s'adapte à la voix mesurée sur les pistes voix et son direct ; sur toutes les autres pistes, RANGE est fixé à 2 dB. Par défaut, le De-Esser n'est activé dans ce mode que sur les pistes voix et son direct. Il existe huit presets d'usine dans les catégories Voix et Mix, par exemple « Voix masculine - large bande ».

### 9.6 CMP : Compresseur

Le compresseur rapproche les passages forts et faibles, pour que la voix sonne régulière et présente. La fenêtre s'appelle COMP.

[[IMG:comp.png|Le module compresseur avec courbe caractéristique et évolution du niveau]]

Dans la barre de puces sous le graphique, vous choisissez le mode de fonctionnement : **SMOOTH** (doux, orienté valeur moyenne), **CLEAN** (orienté crête, pour la parole) ou **BUS** (orienté crête, stéréo couplée, pour les groupes et le master). La ligne d'information à côté décrit ce qui est réglé de façon fixe dans le mode choisi.

Le graphique montre à gauche la courbe caractéristique (TRANSFER CURVE). À droite défile l'évolution du niveau : entrée en surface, sortie en ligne, réduction de gain en cyan. Le threshold est une ligne avec sa valeur et peut être déplacé dans le graphique. À droite, IN, OUT et GR affichent les niveaux.

| Réglage   | Plage                  | Fonction |
|-----------|------------------------|----------|
| THRESHOLD | -60 à 0 dB             | Niveau à partir duquel la compression agit |
| RATIO     | 1:1 à 100:1            | Intensité de la compression |
| KNEE      | 0 à 24 dB              | Entrée en action douce ou dure |
| RANGE     | 0 à 60 dB (60 = OFF)   | Réduction de gain maximale |
| ATTACK    | 0,1 à 250 ms           | Temps d'attaque |
| RELEASE   | 5 ms à 2,5 s, AUTO     | Temps de retour |
| HOLD      | 0 à 500 ms             | Temps de maintien avant le retour |
| MAKEUP    | -12 à +24 dB, AUTO     | Compense la réduction de gain |
| MIX       | 0 à 100 %              | Part du signal compressé |

Les groupes s'appellent LEVEL, TIME et OUTPUT. HOLD et RANGE n'agissent qu'en CLEAN et BUS. En SMOOTH, ils n'affichent aucune valeur. **AUTO** sous RELEASE adapte le temps de retour au matériau. En SMOOTH, il varie entre 0,75 et 1,5 fois la valeur réglée, les extrémités de l'échelle du réglage indiquent cette plage. **AUTO** sous MAKEUP existe en CLEAN et BUS. Le bouton affiche la compensation en dB.

Le bouton des presets dans l'en-tête indique le preset auquel le réglage correspond. S'il est suivi d'un astérisque, Ratio et Threshold sont mesurés à partir de la voix. Un preset règle le mode de fonctionnement, Ratio, Knee, les temps et Mix, mais pas Threshold ni Makeup. Presets d'usine pour les pistes : Parole - broadcast, Parole - douce, Musique - glue de bus, Musique - tapis dense, Ambiance - nappe, Effets - contenir les crêtes. Pour les groupes et le master : Master - glue, Master - densité, Master - contrôle des crêtes, Groupe - dialogue, Groupe - musique. « Valeurs AUTO MIX » rétablit le réglage de l'automatisme.

### 9.7 BRTH : De-Breath

Le De-Breath abaisse les bruits de respiration entre les phrases, sans modifier la parole. Les respirations sont reconnues à leur son, et pas seulement à leur volume. La fenêtre s'appelle DE-BREATH.

[[IMG:debreath-2.png|Le module DE-BREATH avec vue d'ensemble et loupe]]

Le graphique montre en haut toute la piste et en dessous une loupe autour de la tête de lecture avec la forme d'onde avant et après le traitement. La légende distingue « Enregistrement », « Atténué » et « Incertain ».

- Un clic sur une respiration détectée l'exclut du traitement, un nouveau clic l'y réintègre.
- Un clic sur une respiration incertaine l'abaisse.
{{- Avec la touche Alt enfoncée, vous faites glisser sur une respiration pour la marquer à la main.

Lorsque la souris survole une respiration, une indication nomme son état et l'effet d'un clic.
}{- Avec un clavier connecté : maintenez Alt et faites glisser sur une respiration pour la marquer à la main.
}}
Barre de puces : la sensibilité passe à la valeur suivante à chaque clic : **NORMAL**, **THOROUGH** (prend aussi les respirations courtes et faibles), **CAREFUL** (n'abaisse que les respirations évidentes). En mode Assist, elle est fixée sur NORMAL. **BREATHS ONLY** ne lit que les respirations, uniquement à l'écoute et jamais à l'export. La ligne d'information indique la latence (0 ms) et par exemple « Respirations trouvées : 12, 2 à la main, 1 incertaines ».

Dans le groupe **REDUCTION**, **RANGE** règle de combien chaque respiration détectée est abaissée (0 à 24 dB, réglage par défaut 12 dB). Un double-clic sur le réglage ouvre un champ de saisie. Le groupe **HELP** résume l'utilisation.

Le De-Breath agit là où BRTH se trouve dans la chaîne (par défaut : après le compresseur). Il agit à la lecture et à l'export, mais pas pendant l'enregistrement. La touche BRTH existe sur chaque piste. En mode Assist, elle active ou désactive le De-Breath ; par défaut, il est activé sur les pistes voix et désactivé sur les pistes hors voix.

### 9.8 SAT : Saturate

Saturate ajoute une saturation semblable à celle que produit un tube ou une bande magnétique. Le module n'agit qu'en mode Manual et il est désactivé par défaut. La fenêtre s'appelle SATURATE.

[[IMG:sat-2.png|Le module SATURATE avec courbe caractéristique et spectre]]

Dans la barre de puces sous le graphique, vous choisissez **TUBE** ou **TAPE**, chacun combinable avec **WARM**. Le graphique montre à gauche la courbe caractéristique (TRANSFER CURVE) et à droite le spectre, l'entrée (IN) en ligne et la sortie (OUT) en surface. À droite, IN et OUT affichent le niveau de crête. Au-dessus de 0 dBFS, l'affichage devient rouge.

| Réglage | Plage          | Fonction |
|---------|----------------|----------|
| DRIVE   | 0 à 100        | Intensité de la saturation |
| MIX     | 0 à 100        | Part du signal saturé |
| OUTPUT  | -24 à +24 dB   | Niveau de sortie |

Les groupes s'appellent AMOUNT (DRIVE, MIX) et OUTPUT. Sous DRIVE figure la variation du niveau pour un signal faible, par exemple « Niveau +1.5 dB ». La ligne d'information indique la latence. Il existe neuf presets d'usine dans les catégories Général, Lampe, Bande et Warm, par exemple « Propre » ou « Lampe - coloration douce ».

### 9.9 REV : Réverbération

La réverbération place une voix dans un espace, de la petite cabine à la grande salle. Elle n'agit qu'en mode Manual et constitue le dernier maillon de la chaîne. À partir de la réverbération, une piste voix devient stéréo, et la queue de réverbération est incluse dans l'export. La fenêtre s'appelle REVERB.

[[IMG:rev-2.png|Le module de réverbération (REVERB)]]

Dans l'en-tête se trouvent le bouton marche/arrêt (comme la touche REV de la tranche), le menu des presets et **Enregistrer**. Enregistrer conserve le réglage actuel comme preset personnel.

Le graphique montre le spectre de la sortie et les courbes des bandes. Avec les onglets **DECAY TIME** et **POST EQ**, vous choisissez les bandes que vous modifiez. Un clic dans le graphique crée une bande. Chaque onglet a jusqu'à six bandes. Une bande a marche/arrêt, forme, **FREQ**, **Q** et

- pour DECAY TIME, **RATE** : modifie le temps de réverbération dans cette plage de fréquences (formes Bell, Low Shelf, High Shelf, Notch) ;
- pour POST EQ, **GAIN** et la pente : modifie le son de la réverbération (formes Bell, Low Shelf, Low Cut, High Shelf, High Cut).

| Réglage      | Plage        | Réglage par défaut | Fonction                                 |
|--------------|--------------|--------------------|------------------------------------------|
| DISTANCE     | 0 à 100 %    | 50 %               | Distance perçue de la voix               |
| BRIGHTNESS   | 0 à 100 %    | 50 %               | Clair ou sombre                          |
| CHARACTER    | 0 à 100 %    | 30 %               | Couleur sonore de l'espace               |
| SPACE        | 0,2 à 10 s   | 2,5 s              | Temps de réverbération, taille de l'espace |
| DECAY RATE   | 50 à 200 %   | 100 %              | Vitesse de décroissance                  |
| STEREO WIDTH | 0 à 120 %    | 70 %               | Largeur stéréo                           |
| MIX          | 0 à 100 %    | 30 %               | Part de la réverbération                 |
| PREDELAY     | 0 à 500 ms   | 0 ms               | Écart entre la voix et la réverbération  |

Les groupes s'appellent ROOM (DISTANCE, BRIGHTNESS, CHARACTER), DECAY (SPACE, DECAY RATE) et OUTPUT (STEREO WIDTH, MIX). En bas se trouvent INPUT et OUTPUT (-60 à +12 dB), chacun avec un PAN. Il existe 29 presets d'usine dans les groupes Ambience, Small, Medium, Large, Very Large et Voice, par exemple Vocal Booth, Narrator Polish et Radio Studio.

{{## 10 Plug-ins et slots d'insert

Dans les slots d'insert, vous chargez des plug-ins d'autres fabricants aux formats Audio Unit (AU, y compris AUv3) et VST3. Les instruments ne sont pas proposés. Les plug-ins ne sont actifs qu'en mode Manual. En mode Assist, les slots sont visibles, mais sans effet.

Chaque piste, chaque groupe, chaque bus AUX et le master disposent chacun de cinq slots, la tranche CUE d'un seul. Les plug-ins travaillent dans l'ordre de haut en bas et viennent après les modules intégrés.

### 10.1 Insérer un plug-in

1.  Cliquez sur un slot vide. La liste de choix s'ouvre, triée par fabricant.
2.  Choisissez le plug-in. La fenêtre du plug-in s'ouvre immédiatement.

### 10.2 Commandes du slot

| Commande                          | Fonction                                                              |
|-----------------------------------|-----------------------------------------------------------------------|
| Clic sur le nom                   | Ouvrir la fenêtre du plug-in                                          |
| Symbole marche/arrêt ou Cmd+clic  | Bypass (contourner le plug-in)                                        |
| x au survol de la souris          | Retirer le plug-in (Cmd+Z le rétablit)                                |
| Clic droit                        | Menu avec Ouvrir l'éditeur, Bypass, Retirer et Analyser les plug-ins... |

La touche **BYP** à droite du titre **INSERTS** d'une tranche de piste contourne d'un coup tous les plug-ins ([section 8.2](#k8-2)). Les plug-ins sur les pistes peuvent écouter un sidechain ([section 8.6](#k8-6)).

Lorsqu'une fenêtre de plug-in est au premier plan, l'app continue de transmettre au transport la barre d'espace (Play/Stop), la touche R (enregistrement) et la touche Début.

### 10.3 Liste des plug-ins et nouvelle analyse

Au lancement, l'app vérifie les plug-ins installés. Chaque plug-in est testé dans un processus auxiliaire distinct. Si un plug-in plante, il est placé sur une liste de blocage et ne met pas l'app en danger. Après l'installation de nouveaux plug-ins ou la mise à jour d'un plug-in, choisissez **Analyser les plug-ins...** dans le menu du slot. La liste de blocage est alors vidée, et les plug-ins qui n'existent plus disparaissent de la liste.

La latence des plug-ins est compensée automatiquement, y compris sur les groupes, les bus AUX et le master, et sur tous les chemins que forment les sorties et les sends.

}{}}## 11 Automation

L'automation enregistre les mouvements des réglages et les rejoue à chaque lecture. Un passage peut ainsi devenir automatiquement plus faible et un autre plus fort. L'automation est disponible en mode Manual. En mode Assist, la touche AUTO s'affiche en gris.

### 11.1 Paramètres automatisables

- Volume (fader) sur les pistes, les groupes, les bus AUX, les VCA et le master
- Pan
- Mute
{{- **Paramètres de plug-in :** chaque réglage d'un plug-in que vous bougez pendant l'écriture de l'automation, sur les pistes comme sur les groupes, les bus AUX et le master

La tranche CUE n'a pas d'automation.
}{}}
### 11.2 Modes d'automation

Vous choisissez le mode avec la touche d'automation de la tranche. Les désignations et le comportement correspondent à ceux des DAW courantes :

| Mode          | Couleur     | Comportement                                                                                                                                 |
|---------------|-------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| READ          | gris        | Lit la courbe. Le fader reste déplaçable, un repère affiche la valeur de l'automation.                                                       |
| TOUCH         | bleu clair  | N'écrit que tant que le réglage est touché. Après le relâchement, il revient en 0,25 seconde à la courbe existante.                          |
| LATCH         | bleu foncé  | Écrit dès le premier contact et maintient la dernière valeur jusqu'à STOP.                                                                   |
| WRITE         | rouge       | Écrit en continu dès PLAY, même sans contact. Après un passage, la piste passe automatiquement en TOUCH.                                     |
| TRIM (option) | jaune       | N'écrit pas de valeurs absolues, mais une correction de la courbe existante, par exemple tout un ducking 2 dB plus bas.                      |

Automation du mute : en **TOUCH**, la touche Mute agit comme un bouton poussoir et coupe le son tant qu'elle est enfoncée. En **WRITE**, l'écriture se fait dès le démarrage, en **LATCH** jusqu'à STOP.

### 11.3 L'automation dans la timeline

Dans l'en-tête de piste, vous basculez l'affichage entre Forme d'onde et Volume.{{ Alt+clic bascule toutes les pistes.}{}} Dans l'affichage Volume, vous voyez la courbe et pouvez {{poser, déplacer et supprimer des points (sélectionner et appuyer sur Suppr).}{poser et déplacer des points, ou les supprimer par un double appui.}} Le ducking de l'AUTO MIX y apparaît aussi sous forme de courbe.

Les groupes, les bus AUX et le master peuvent chacun afficher leur propre piste sous les pistes. Par défaut, ces pistes sont masquées. Le bouton **BUS** au-dessus des en-têtes de piste ouvre un menu dans lequel vous affichez ou masquez chaque piste séparément. Votre choix est enregistré dans le projet. En mode Manual, {{vous y modifiez la courbe de volume ou, via **Choisir un paramètre ...**, un paramètre d'un plug-in du bus.}{vous y modifiez la courbe de volume.}} En mode Assist, la piste affiche seulement la courbe de volume. Une étoile après le nom indique que le bus porte de l'automation. Une piste masquée continue d'agir. **Tout afficher** les affiche toutes.

Les modes d'automation sont enregistrés avec le projet.

## 12 Export

Avec **EXPORT** dans la barre de transport, vous créez les fichiers de livraison : le mix final, sur demande la voix sous forme de fichier {{séparé, la vidéo avec le nouveau son ou un MXF pour la diffusion.}{séparé ou la vidéo avec le nouveau son.}} Tous les fichiers sont placés dans un dossier de livraison propre, et les fichiers existants ne sont pas écrasés.

### 12.1 Déroulement

1.  En mode Assist, lancer **AUTO MIX** ([chapitre 7](#k7)), en mode Manual, finaliser le mix.
{{2.  Appuyer sur **EXPORT**. La fenêtre d'export s'ouvre.}{2.  Toucher **EXPORT**. La fenêtre d'export s'ouvre. Sans abonnement, c'est la page **Abonnement** qui s'ouvre ; vous y exportez les pistes montées sans traitement ([section 1.4](#k1-4)).}}
3.  Dans le champ **Nom**, saisir un nom pour la livraison. S'il reste vide, le nom du projet est utilisé. En dessous, la ligne « Dossier et fichiers : » montre le nom qu'auront le dossier de livraison et les fichiers.
4.  Choisir les fichiers à créer ([sections 12.2](#k12-2), [12.4](#k12-4) et [12.8](#k12-8)). Pour ne livrer qu'une partie du projet, cochez la case du groupe **PLAGE** ([section 12.7](#k12-7)).
5.  {{Cliquer sur **EXPORT** ou appuyer sur Retour.}{Toucher **EXPORT**.}} Si **Destination** est réglé sur « Demander à chaque export », choisissez maintenant le dossier de destination. Sinon, l'app écrit directement dans la destination choisie.

Au lieu d'exporter immédiatement, vous pouvez rassembler plusieurs exports avec **Ajouter à la file** et les faire exécuter les uns après les autres ([section 12.9](#k12-9)).

La fenêtre d'export est divisée en groupes : **NOM ET DESTINATION**, **PLAGE**, **VIDÉO**, **AUDIO**, **POUR D'AUTRES PROGRAMMES** et **LOUDNESS**. Si une case est verrouillée, la raison figure à côté, par exemple « Aucune vidéo dans le projet »{{, « Plage définie - audio uniquement » ou « Uniquement avec une source MXF »}{ ou « Plage définie - audio uniquement »}}.

{{**Destination :** dans la ligne **Destination** de la fenêtre d'export, vous choisissez « Demander à chaque export », l'une des dernières destinations utilisées ou **Choisir un dossier...**, par exemple un dossier sur un serveur. La destination est enregistrée dans le projet, et donc aussi dans les modèles de projet. Si elle n'est pas accessible lors de l'export, par exemple parce que le lecteur réseau n'est pas connecté, ou si les droits d'écriture manquent, l'export s'interrompt avec un message au lieu d'enregistrer les fichiers à un autre endroit. La fenêtre affiche alors « Destination inaccessible - le serveur est-il connecté ? ».

}{**Destination :** dans la ligne **Destination** de la fenêtre d'export, vous choisissez « Demander à chaque export » ou **Choisir un dossier...**, par exemple un dossier dans iCloud Drive, sur une clé USB ou dans le dossier de l'app. L'app retient le dossier même après un redémarrage. S'il n'est plus accessible, par exemple parce que la clé USB manque, la fenêtre l'indique ; branchez-la ou choisissez de nouveau le dossier. La destination est enregistrée dans le projet.

}}Dans le dossier de destination, un sous-dossier portant le nom de la livraison est créé. Les fichiers s'appellent par exemple `Beitrag_2026-11-19_v1_mix.wav` et `Beitrag_2026-11-19_v1_voice.wav`. À chaque export suivant, le numéro de version augmente (v2, v3, etc.).

### 12.2 Audio

| Ligne                                            | Contenu                                                                                                       | Réglage par défaut |
|--------------------------------------------------|---------------------------------------------------------------------------------------------------------------|--------------------|
| Mix audio                                        | Mix final (stéréo ou mono)                                                                                            | activé, WAV 24 bits |
| Stem voix                                        | Uniquement la ou les voix, par exemple pour un remixage ultérieur                                             | désactivé          |
| Chaque piste séparément (un fichier par piste, avant groupes et master) | Un fichier par piste avec le fader, le pan et l'automation de la piste, mais sans groupes, master ni normalisation. Format identique au stem voix | désactivé |

{{Formats disponibles : WAV, AIFF, AAC (.m4a), MP3, MP2 (.mp2), MP2 (.wav), FLAC et Opus.}{Formats disponibles : WAV, AIFF, AAC (.m4a) et FLAC. Seule la version Mac écrit les formats MP3, MP2 et Opus ; pour cela, transférez le projet vers le Mac ([section 15.9](#k15-9)).}}

| Réglage                       | Choix                                            | Restriction                                          |
|-------------------------------|--------------------------------------------------|------------------------------------------------------|
| Fréquence d'échantillonnage   | Projet, 44,1, 48, 88,2 ou 96 kHz                 | {{MP2 et MP3 48 kHz au maximum, Opus toujours 48 kHz  }{}} |
| Résolution (WAV, AIFF, FLAC)  | 16 bits avec dither, 24 bits, 32 bits flottant   | FLAC 24 bits au maximum                              |
| Débit {{(MP3, AAC, MP2, Opus)  }{(AAC)                  }} | 128, 192, 256 ou 320 kbit/s                      | {{384 kbit/s uniquement en MP2}{256 kbit/s au maximum en mono}}                         |

**Mono :** dans la ligne **Mix audio**, choisissez **Stereo** ou **Mono** à droite du format. Le fichier mono a un seul canal et contient la moyenne des canaux gauche et droit du mix final. Ce qui se trouve au centre, comme la voix, sonne aussi fort sur deux enceintes que dans le mix stéréo. Un indicateur qui mesure le fichier seul affiche 3 LU de moins que la cible. Le message après l'export le précise. Les parties stéréo larges perdent du niveau en mono. À partir d'un écart de 1 LU, l'application indique de combien le mix mono est moins fort que le mix stéréo.{{ Le mono a des débits plus faibles : MP2 192 kbit/s au maximum, AAC et Opus 256 kbit/s au maximum. Selon ses propres exigences, Apple Podcasts n'accepte les fichiers mono qu'en MP3.}{}}

Les fichiers WAV reçoivent un horodatage selon la norme BWF, calculé à partir du timecode de début du projet.

**Chaque piste séparément :** les fichiers se trouvent dans le même dossier de livraison et portent le numéro et le nom de la piste, par exemple `Beitrag_2026-12-04_v1_01_Sprecher.wav`. Tous les fichiers ont la même durée et commencent au début de la timeline. Vous pouvez donc les aligner directement les uns sous les autres dans un autre programme. Les fichiers de piste ne sont pas limités. Si une piste dépasse 0 dBFS, l'app signale après l'export que des fichiers de piste sont écrêtés. Choisissez alors pour le stem voix le WAV en 32 bits flottant.

{{La liste de montage pour d'autres DAW se trouve dans le groupe **POUR D'AUTRES PROGRAMMES** ([section 12.8](#k12-8)).}{Le relevé musical se trouve dans le groupe **POUR D'AUTRES PROGRAMMES** ([section 12.8](#k12-8)).}}

### 12.3 Normaliser

La case « Normaliser à -23 LUFS (...) » amène le fichier au loudness cible du profil et limite les crêtes avec un limiteur True Peak. La valeur indiquée dans le libellé dépend du profil. Avec le profil Studio 0 dB, la normalisation se fait à la place sur un niveau crête de 0 dBTP.

- En mode Assist, l'AUTO MIX normalise déjà. L'export sort le mix final.
- En mode Manual, la normalisation n'a lieu que si la case est cochée. Une ligne de la fenêtre indique alors de combien le fichier s'écarte de votre écoute.
- La case ne vaut que pour l'export en cours.
- Vous pouvez en outre choisir « Limiter la plage de loudness (LRA à 6 LU, multibande) ». Cette option réduit les fortes variations de volume.

{{### 12.4 Vidéo et MXF

Dans le groupe **VIDÉO**, choisissez **Vidéo (MOV/MP4)** ou **MXF (diffusion)**. L'option active est celle qui correspond à la vidéo chargée. L'image est reprise telle quelle et le nouveau son y est inséré. Si une plage est choisie ([section 12.7](#k12-7)), les deux options sont verrouillées. L'intégration de la vidéo peut être interrompue avec **Annuler** dans la fenêtre de progression : le fichier vidéo commencé est supprimé, les fichiers audio déjà écrits restent.

Pour le MXF, il existe des réglages supplémentaires :

- **Profil de livraison :** EBU R128, US ATSC - IT 8, Stereo, DE ARD/ZDF - HDF01a, JP ARIB - RDD9, FR CST - AS-10. Si la normalisation est activée ([section 12.3](#k12-3)), le profil de loudness suit le profil de livraison lors de l'export MXF. La fenêtre affiche alors « Le profil de loudness suit le profil de livraison : ... », et la ligne de normalisation indique déjà la nouvelle cible. L'app adapte le profil de loudness du projet en conséquence lors de l'export et signale ce changement dans le message après l'export. Annuler revient sur ce changement. Les niveaux des takes, les lignes de l'AUTO MIX et le clip gain restent inchangés.
- **Nombre de pistes :** 8 ou 16 pistes audio. Les profils de livraison JP ARIB - RDD9 et FR CST - AS-10 n'autorisent que 8 pistes audio. Pour eux, l'app passe à 8 et le signale.
- Preset des pistes audio, par exemple « Mix 1+2, voix 7+8 ». Sous « Mes presets » figurent vos affectations enregistrées.
- **Affectation des pistes :** pour chaque piste (T1 à T8 ou T16), vous définissez ce qu'elle contient (mix G ou D, voix, muet ou un canal de la source). Le libellé d'une piste n'est qu'un nom et ne modifie pas son contenu.

Avec **Enregistrer l'affectation comme preset...** dans la liste des presets, vous enregistrez l'affectation actuelle sous un nom. Sont enregistrés le nombre de pistes ainsi que le contenu et le libellé de chaque piste.

À côté du MXF, une fiche d'affectation (`<Nom>_tracks.txt`) est créée automatiquement. Elle décrit l'affectation réelle des pistes.

}{### 12.4 Vidéo

Dans le groupe **VIDÉO**, choisissez **Vidéo (MOV/MP4)**. L'image est reprise telle quelle et le nouveau son y est inséré. Si une plage est choisie ([section 12.7](#k12-7)), l'option est verrouillée. L'intégration de la vidéo peut être interrompue avec **Annuler** dans la fenêtre de progression : le fichier vidéo commencé est supprimé, les fichiers audio déjà écrits restent. Seule la version Mac écrit un MXF pour la diffusion.

}}### 12.5 Podcast : chapitres et informations d'épisode

Pour commencer un nouveau podcast, choisissez **FICHIER** \> **Nouveau depuis un modèle** \> **Podcast (4 pistes, -16 LUFS)**. Le projet comporte alors quatre pistes, une pour la voix, une pour le son direct, une pour l'ambiance et une pour la musique, ainsi que le profil de loudness Podcast et le style de mixage Podcast / talk. L'éditeur de script est affiché, la vidéo et le prompteur sont masqués.

1.  Placer la tête de lecture au début du chapitre et choisir **Placer un chapitre à la tête de lecture** dans le menu **MARKER** sous la timeline{{ (Cmd+Shift+Retour)}{}}. C'est aussi possible pendant la lecture.
2.  Saisir le titre : le chapitre apparaît comme un signet violet dans la règle. Un clic sur son libellé ouvre le champ du titre, faire glisser le signet déplace le chapitre, un double-clic dessus le supprime. Les chapitres sans titre ne sont pas exportés. L'image et le lien s'ajoutent dans la fenêtre Chapitres (**MARKER** \> **Modifier les chapitres...**{{, Cmd+Shift+K)}{)}}.
3.  Sous **PROJET...** \> ÉPISODE, saisir le titre, l'auteur, l'émission, le commentaire et la pochette. La pochette doit être carrée et mesurer de 1400 à 3000 pixels, les images de chapitre au moins 600 pixels.

Sous ÉPISODE, la fenêtre d'export affiche le titre et le nombre de chapitres et indique où ils sont écrits.{{ Seul le format MP3 contient le titre, la pochette et les chapitres.}{}} Tant que le projet n'est pas enregistré, la fenêtre propose le titre de l'épisode comme nom de fichier. {{Lors de l'export, le mix reçoit des balises ID3 et des chapitres. Un fichier de chapitres `<Nom>-chapters.json` conforme à la norme Podcasting 2.0 est également créé,}{Le titre, la pochette et les chapitres ne figurent dans le fichier audio lui-même qu'au format MP3, que seule la version Mac écrit. L'export crée toutefois un fichier de chapitres `<Nom>-chapters.json` conforme à la norme Podcasting 2.0,}} avec les images de chapitre. À partir de trois chapitres, l'export crée aussi `<Nom>-youtube-chapters.txt` avec les horodatages et les titres à coller dans la description de la vidéo sur YouTube. Le premier chapitre y figure à 00:00. YouTube exige au moins trois chapitres d'au moins 10 secondes chacun. Si un chapitre est plus court, le fichier n'est pas créé et le message après l'export en donne la raison. Les chapitres, le fichier de chapitres et la liste YouTube ne sont créés que si le **Mix audio** est exporté.

**Chapitres d'un MP3 :** si vous importez un MP3 avec chapitres comme premier matériel dans un projet vide, l'application reprend les chapitres avec titre, image et lien, ainsi que le titre, l'auteur et l'émission. Vous pouvez ainsi continuer à travailler sur un épisode terminé. Si le projet contient déjà du matériel, les chapitres deviennent des marqueurs.

### 12.6 Sous-titres et transcription

Vous exportez les sous-titres dans l'éditeur de script (bouton **SCRIPT**) avec **TEXT EXPORT**. Les formats proposés sont SubRip (.srt), WebVTT (.vtt), texte brut (.txt) et JSON (Podcast 2.0). Le même menu contient deux options. **Noms des intervenants** (activé par défaut) écrit les noms des intervenants dans le texte brut et les sous-titres : en SubRip avant le texte dès qu'un autre intervenant commence, en WebVTT sous forme de balise d'intervenant pour chaque sous-titre. Les sous-titres ne nomment les intervenants que s'il y en a plus d'un. **Horodatage dans le texte** (désactivé par défaut) place l'heure devant chaque paragraphe du texte brut, par exemple `[00:01:35]`. Les paragraphes sont les mêmes que dans l'éditeur de script. Le texte des prises et des pistes muettes n'est pas repris dans le fichier, y compris lorsqu'une piste est coupée par le solo d'une autre piste. Le menu indique les pistes concernées avant l'export.

### 12.7 Exporter seulement une plage

Au lieu de tout le projet, vous pouvez exporter la plage définie dans la règle ([section 4.3](#k4-3)) :

1.  Définir une plage dans la règle.
2.  Dans la fenêtre d'export, groupe **PLAGE**, cocher « Uniquement la plage de la règle : ... ». Suivent le début et la fin de la plage, en temps à partir du timecode de début. Si **LOOP** est activé, la case est déjà cochée.
3.  Cliquer sur **EXPORT**.

Si aucune plage n'est définie, la case s'intitule « Uniquement une plage (définissez d'abord une plage dans la règle) » et ne peut pas être cochée.

- Une plage ne livre que du son. {{Vidéo, MXF, liste de montage et AAF sont alors verrouillés, car ils décrivent tout le projet.}{La vidéo est alors verrouillée, car elle a besoin de tout le projet.}}
- C'est le mix final qui est découpé, donc exactement ce que vous entendez à cet endroit, y compris une queue de réverbération qui commence avant la plage. Rien ne se prolonge au-delà de la fin de la plage.
- Le loudness et la normalisation se rapportent à tout le programme, pas à l'extrait. Le message après l'export le signale.
- Le nom du mix et du stem voix contient la plage, par exemple `_range-10h00m05s-10h00m35s`. Ainsi, une livraison partielle ne ressemble jamais à la livraison complète.
- **Chaque piste séparément** et le relevé musical ne tiennent compte que de la plage.

{{Un export via Stream Deck ou OSC livre toujours tout le projet, même si une plage est définie dans la règle.

}{}}{{### 12.8 Pour d'autres programmes : liste de montage, AAF et relevé musical}{### 12.8 Pour d'autres programmes : relevé musical et données cart}}

Dans le groupe **POUR D'AUTRES PROGRAMMES**, vous choisissez des pièces jointes à la livraison.

| Case                                                | Résultat | Condition |
|-----------------------------------------------------|----------|-----------|
{{| Liste de montage pour d'autres DAW (AES31, .adl)    | Liste de montage pour ouvrir le projet dans une autre DAW | Projet enregistré, pas de plage |
| Relevé musical (CSV et PDF)                         | Liste de tous les passages musicaux sous forme de tableau (CSV) et de PDF | au moins un passage musical |
}{| Relevé musical (CSV)                                | Liste de tous les passages musicaux sous forme de tableau (CSV)           | au moins un passage musical |
}}{{| Projet pour d'autres DAW avec médias (AAF, .aaf)   | Fichier AAF avec toutes les pistes et toutes les régions, accompagné d'un dossier de copies des fichiers audio | Projet enregistré, pas de plage |
}{}}| Données cart pour l'automation radio (dans le WAV du mix) | Données cart dans le fichier WAV du mix | **Mix audio** {{en WAV ou MP2 (.wav)}{en WAV}} |

{{**Projet avec médias (AAF) :** il en résulte le fichier `<Name>.aaf` et, à côté, le dossier `<Name>_AAF_Media` avec des copies des fichiers audio utilisés. L'AAF renvoie à ces copies, le dossier de livraison est donc complet.

L'AAF contient :

- chaque piste avec ses régions : position, point d'entrée dans le fichier source et durée ;
- le niveau des régions avec la ligne de clip gain ;
- les fondus et fondus enchaînés ;
- le timecode de début et la fréquence d'images du projet.

Les pistes stéréo sont écrites comme deux pistes mono (gauche et droite). Les formes de fondu que l'AAF ne connaît pas sont exportées en fondu linéaire.

Ne figurent pas dans l'AAF : les faders, le pan, l'automation, les plug-ins et le traitement intégré (modules de traitement). Le mixage se fait dans le programme qui reçoit. Les régions en mute et les régions dont la fréquence d'échantillonnage diffère de celle du projet sont absentes. Le message après l'export indique ce qui a été omis ou adapté, par exemple « AAF écrit - 2 régions omises (muettes, non enregistrées ou autre fréquence) ». Si le projet n'est pas encore enregistré, le message « Enregistrez d'abord le projet - l'AAF renvoie à ses fichiers audio. » apparaît.

}{}}**Relevé musical :** il liste chaque passage musical dans l'ordre chronologique, par exemple pour la déclaration à une société de gestion des droits. Est comptée chaque région d'une piste ayant le rôle Musique. Les pistes muettes ou inactives et les régions en mute sont exclues. Les mutes par automation, le solo d'autres pistes et les passages recouverts par d'autres régions ne sont pas pris en compte. En cas de doute, la liste peut donc contenir un passage de plus que ce qui est audible.

| Colonne                                                          | Contenu |
|------------------------------------------------------------------|---------|
| N°                                                               | Numéro d'ordre |
| Titre, Interprète, Compositeur, Éditeur, Album, ISRC, Copyright  | Informations du fichier musical. S'il manque le titre, le nom du fichier y figure |
| Fichier source                                                   | Nom du fichier importé |
| Piste                                                            | Nom de la piste |
| Entrée, Sortie                                                   | Timecode à partir du timecode de début du projet |
| Durée                                                            | Minutes:secondes |

L'app lit ces informations dans le fichier lors de l'import d'un fichier audio{{ et lors de l'import AAF}{}}, par exemple dans les balises ID3 d'un MP3 ou les informations d'un fichier M4A, AIFF ou WAV. Elles restent attachées à la région, même si le fichier a été converti dans un autre format dans le projet. Les modifications ultérieures du fichier original n'atteignent pas le projet.

{{Il en résulte `<Name>_music_report.csv` et `<Name>_music_report.pdf`. Le fichier CSV utilise des points-virgules et s'ouvre dans les tableurs courants avec des caractères accentués corrects. Le PDF au format A4 paysage indique en haut le nombre de passages musicaux et leur durée totale, par exemple « Passages musicaux : 4, total 3:12 ». }{Il en résulte `<Name>_music_report.csv`. Le fichier utilise des points-virgules et s'ouvre dans les tableurs courants avec des caractères accentués corrects. Une version PDF est écrite par l'app Mac. }}Le relevé musical ne nécessite pas de projet enregistré. Avec une plage ([section 12.7](#k12-7)), il ne contient que les passages de la plage, raccourcis à celle-ci. Si le projet ne contient pas de musique, aucun fichier n'est écrit, et le message après l'export le dit.

**Données cart pour l'automation radio :** de nombreux systèmes d'automation radio lisent le titre, l'identifiant et la période de diffusion directement dans le fichier WAV (cart chunk selon AES46). Saisissez ces informations sous **PROJET...** \> AUTOMATION RADIO (CART) ([section 15.3](#k15-3)). Si la case est cochée, elles sont écrites dans le fichier du mix, pas dans les stems. Les marqueurs portant un identifiant cart ([section 4.5](#k4-5)) sont ajoutés comme repères, huit au maximum. Le message affiché après l'export les indique.

### 12.9 File d'export

Avec la file, vous créez plusieurs exports avec des réglages différents et les faites exécuter les uns après les autres, par exemple {{un mix WAV, un mix MP3 et un MXF}{un mix WAV et un mix AAC}}.

1.  Dans la fenêtre d'export, choisir les réglages du premier export et cliquer sur **Ajouter à la file**. La fenêtre **File d'export** s'ouvre, la fenêtre d'export reste ouverte.
2.  Modifier les réglages du prochain export et cliquer à nouveau sur **Ajouter à la file**.
3.  Dans la fenêtre **File d'export**, cliquer sur **Lancer la file**.

Vous ouvrez la fenêtre à tout moment via Fichier \> **File d'export...**. Chaque tâche affiche le nom, les sorties et le dossier de destination ainsi que son état : en attente, en cours, terminé, terminé avec remarques, échec ou annulé. **Retirer** supprime la tâche choisie, **Retirer les terminés** toutes celles qui ne sont plus en attente. À la fin, l'app affiche « File d'export terminée : ... faites, ... non faites. »

- Sont enregistrés les réglages de la fenêtre d'export : sorties et formats, nom, destination, normalisation, plage de loudness et une plage choisie. Lors du traitement, le calcul se fait chaque fois avec l'état actuel du projet. Chaque tâche livre les mêmes fichiers que le même export via **EXPORT**.
- Si **Destination** est réglé sur « Demander à chaque export », une tâche utilise le dernier dossier d'export utilisé. Aucune question n'est posée.
- Si le dossier de destination d'une tâche n'est pas accessible, la tâche est ignorée avec « échec : destination inaccessible », et les autres continuent.

### 12.10 Exporter la région comme fichier

{{Un clic droit sur une région et **Exporter la région comme fichier...** enregistre le son de cette région dans un fichier distinct. Vous choisissez le nom du fichier et le dossier dans la boîte de dialogue suivante. Le nom de la région et le dernier dossier d'export utilisé sont proposés.}{Faites un appui long sur une région et choisissez **Exporter la région comme fichier...**. L'app enregistre le son de cette région dans un fichier distinct. Vous choisissez le dossier dans la boîte de dialogue suivante ; le fichier porte le nom de la région. Cela fonctionne aussi sans abonnement.}}

- Est exporté le son audible dans la région, donc dans ses limites sur la timeline.
- Format : WAV 24 bits à la fréquence d'échantillonnage de la région. Une région mono reste mono.
- Le clip gain, les fondus et le traitement de la piste ne sont pas inclus. Si vous avez besoin du résultat sonore, exportez avec **Chaque piste séparément** et une plage ([section 12.7](#k12-7)) ou utilisez le rendu sur place ([section 12.11](#k12-11)).
- Le fichier porte un horodatage BWF avec la position de la région sur la timeline, à partir du timecode de début du projet.

### 12.11 Rendu sur place

Le rendu sur place calcule une piste {{avec sa tranche et ses inserts dans une nouvelle piste audio.}{avec ses modules de traitement dans une nouvelle piste audio. Cette fonction fait partie de l'abonnement ([section 1.4](#k1-4)).}} Vous économisez ainsi de la puissance de calcul ou figez un état sonore. {{Cette fonction n'existe}{Elle n'existe}} qu'en mode Manual.

1.  Faites un clic droit sur l'en-tête de piste et choisissez **Rendu sur place...**.
2.  Dans la fenêtre **Rendu sur place**, réglez :
    - **Nom de la nouvelle piste :** le nom de la piste suivi de l'extension `.rnd` est proposé.
    - **Rendre :** **Tranche et inserts** ou **Sortie de piste avec fader et pan**.
    - **Piste source :** **Rendre inactive** (réglage par défaut), **Couper le son** ou **Conserver**.
3.  Cliquez sur **Rendre**.

La nouvelle piste est créée juste en dessous de la piste source. Elle n'a ni rôle,{{ ni inserts,}{}} ni modules de traitement, car le son se trouve déjà dans le fichier. L'opération forme une seule étape d'annulation.

| Rendre                            | Ce qui est calculé | Nouvelle piste |
|-----------------------------------|--------------------|----------------|
| Tranche et inserts                | Signal avant le fader | Reprend fader, pan, automation, sends, sortie, VCA et Link de la piste source et sonne donc comme elle |
| Sortie de piste avec fader et pan | Sortie de la piste avec fader, pan et automation | Fader à 0 dB, pan au centre, pas d'automation. Sortie et sends comme pour la piste source |

Si vous avez sélectionné une plage sur la piste ([section 6.3](#k6-3)), seule cette plage est rendue. La fenêtre l'indique, et la ligne **Piste source** s'appelle alors **Régions de la plage sur la piste source** : seules les régions de la plage sont rendues inactives ou mises en mute.

La piste doit être active et audible, donc pas en mute, et le solo doit être désactivé sur les autres pistes. Si une piste mono devient stéréo à cause de sa tranche et que son pan n'est pas au centre, rendez la sortie de piste. L'app le signale dans ce cas.

### 12.12 Courbe de loudness

La courbe de loudness montre, sur une piste propre « LOUDNESS » sous les pistes et pistes de bus, l'intensité du mix rendu au fil du temps. Vous l'activez et la désactivez via Affichage \> **Courbe de loudness** ; elle est affichée par défaut. Le réglage est conservé après un redémarrage.

- C'est le mix que l'export écrit qui est mesuré, pas l'écoute en cours. Avant le premier **AUTO MIX** ou export et après chaque modification qui rend le mix obsolète, la piste est grise et affiche « AUTO MIX ou l'export mesure le mix ».
- La ligne bleue est le loudness momentané (Momentary, 400 ms), la ligne blanche le loudness à court terme (Short-Term, 3 s), mesurés toutes les 100 ms selon EBU R128.
- À gauche figurent le loudness intégré de tout le programme et la valeur cible du profil de loudness.
- La ligne verte indique la valeur cible, la bande verte la tolérance de 1 LU au-dessus et au-dessous. La ligne rouge se situe 5 LU au-dessus de la cible. Les passages où le loudness à court terme la dépasse sont sur fond rouge.

{{## 13 Enregistrement à distance, caméra virtuelle et cue

Lors d'un enregistrement à distance, le comédien se trouve à un autre endroit et il est connecté via un service de navigateur ou de visioconférence. voyzSESSION PRO apporte pour cela son propre périphérique audio virtuel et une caméra virtuelle. Le comédien voit votre image, entend la vidéo et la régie, et parle directement dans votre piste d'enregistrement.

### 13.1 Configuration unique

1.  **Installer le pilote audio :** Réglages \> Audio/vidéo..., puis, pour le périphérique audio virtuel, cliquer sur **Installer**. Redémarrer ensuite l'app. Deux périphériques sont créés : voyzSESSION Send (sortie de l'app) et voyzSESSION Return (entrée dans l'app). Pour le retirer, cliquer au même endroit sur **Retirer**.
2.  **Installer la caméra :** dans le menu de l'app, choisir **Installer la caméra virtuelle...**. L'app doit pour cela se trouver dans le dossier Applications. macOS demande une autorisation sous Réglages Système \> Général \> Ouverture et extensions \> Extensions de caméra. Un redémarrage peut être nécessaire. **État de la caméra virtuelle...** indique si la caméra est active. Pour la supprimer : **Supprimer la caméra virtuelle...** dans le menu de l'app.
3.  Dans les réglages A/V, activer **Caméra virtuelle (vidéo vers navigateurs)**.


### 13.2 Mener une session

1.  Dans le service de visioconférence ou de navigateur (par exemple SessionLink PRO, Zoom ou Teams), régler : micro = voyzSESSION Send, haut-parleur = voyzSESSION Return, caméra = voyzSESSION.
2.  Dans voyzSESSION PRO, affecter la piste voix à l'entrée voyzSESSION Return L (ou R).
3.  Dans la table de mixage, sur la tranche **CUE**, mesurer la latence avec **MESURER**. L'app envoie un signal de test discret au comédien et le recherche dans le retour. Le résultat s'affiche en millisecondes.
4.  Enregistrer comme d'habitude ([chapitre 4](#k4)).
5.  **Après l'enregistrement :** clic droit sur le take \> **Aligner selon la latence de liaison**. Le take est avancé de la latence mesurée et se retrouve ensuite en synchronisation avec l'image.

### 13.3 Cue : ce qu'entend le comédien

Le circuit de cue vers le comédien contient le son de la vidéo et des pistes hors voix, les takes déjà enregistrés et les ordres de la régie (talkback). Sa propre voix en direct ne lui est pas renvoyée, pour qu'il ne s'entende pas avec un décalage.

- **TALK** dans la tranche **CUE** active le micro de talkback, uniquement à l'arrêt. Le talkback n'est jamais audible sur vos propres haut-parleurs.
- Le fader de cue règle le volume envoyé au comédien (-48 à +6 dB). L'envoi se fait à -23 LUFS.
- En lecture normale, le retour n'est audible que si la touche I (écouter l'entrée) est active sur la piste. Pendant l'enregistrement, il est toujours audible.

### 13.4 Fenêtre cabine et fenêtre vidéo

Pour un comédien dans votre propre cabine, il existe la fenêtre cabine (Fenêtre \> Fenêtre cabine, Cmd+Shift+B). Elle s'affiche sur un moniteur raccordé en HDMI et est donc sans latence. À gauche se trouve le prompteur, à droite l'image avec le timecode, et pendant l'enregistrement un cadre rouge apparaît. La fenêtre vidéo (Fenêtre \> Fenêtre vidéo, Cmd+9) n'affiche que la vidéo, sans cadre. Sous Fenêtre \> Vidéo sur, vous choisissez où elle apparaît (automatiquement, sur un écran externe ou en fenêtre) et affichez le timecode. L'image ou la vue de la cabine peut aussi être envoyée vers un appareil vidéo ([section 13.5](#k13-5)).

### 13.5 Envoyer l'image vers un appareil vidéo

voyzSESSION PRO peut envoyer l'image par un appareil vidéo de Blackmagic Design, par exemple vers un moniteur de contrôle ou vers le moniteur de la cabine. La sortie a été testée avec l'UltraStudio Express Monitor 3G. Le son continue de passer par votre interface.

**Configuration**

1.  Téléchargez « Desktop Video » en version 16 ou plus récente depuis la page d'assistance de Blackmagic Design et installez-le. Vérifiez quelle version de macOS le pilote exige : elle peut être plus récente que celle requise par voyzSESSION PRO.
2.  macOS signale ensuite de nouvelles extensions. Ouvrez Réglages Système \> Général \> Ouverture et extensions, choisissez sous « Extensions » l'onglet « Par catégorie » et activez les entrées de Blackmagic. Il y en a plusieurs, et la suivante n'apparaît parfois qu'une fois la précédente activée.
3.  Raccordez l'appareil avec un câble Thunderbolt. Un simple câble de charge USB-C entre dans la prise mais ne suffit pas : l'app ne trouve alors pas l'appareil.

**Activation :** ouvrez Réglages \> Audio/vidéo... et choisissez dans la section **MATÉRIEL VIDÉO**, sous **CONTENU**, ce que l'appareil affiche. Le même choix se trouve dans le menu sous Fenêtre \> Vidéo sur \> Matériel vidéo.

- **Image seule :** la vidéo en plein écran, sans incrustation. Pendant le pre-roll, le streamer défile s'il est activé ([section 4.2](#k4-2)).
- **Image et timecode :** la vidéo en grand, avec une bande affichant le timecode en dessous. Il devient rouge pendant le pre-roll et l'enregistrement.
- **Cabine (prompteur, image, timecode) :** la vue de la fenêtre cabine, avec le prompteur à gauche, l'image et le timecode à droite, et un cadre rouge pendant l'enregistrement.
- **FORMAT :** le format accepté par votre moniteur. Le 1080p50 convient aux images à 25 et à 50 images par seconde. Pour des images à 23,976 ou 24 images par seconde, choisissez le format de même fréquence, sinon des images se répètent de façon irrégulière.
- **DÉCALAGE DE L'IMAGE :** de nombreux moniteurs affichent l'image avec un retard. Choisissez une valeur suivie de « plus tôt » jusqu'à ce que l'image et le son concordent.

Les réglages valent pour le Mac, pas pour le projet, et sont conservés après un redémarrage. Si vous débranchez l'appareil, l'app continue de fonctionner ; lorsque vous le rebranchez, l'image revient.

**L'entrée est grisée :** la raison est indiquée à côté. Soit le pilote manque, soit il est trop ancien (il faut Desktop Video 16 ou plus récent), soit aucun appareil n'est connecté. Si l'app signale « L'appareil vidéo est utilisé par une autre application. », arrêtez-y la sortie vidéo.

## 14 Commande externe : Stream Deck, surfaces de contrôle, OSC

voyzSESSION PRO peut être piloté avec un Elgato Stream Deck, une surface Mackie Control ou par OSC. C'est utile par exemple lorsqu'un comédien travaille seul dans la cabine.

### 14.1 Stream Deck

1.  Dans le menu de l'app, choisir **Stream Deck : installer le plug-in...**. Le logiciel Elgato reprend le plug-in.
2.  Sous **Stream Deck : charger une disposition**, choisir le modèle adapté : Stream Deck (15 touches), Stream Deck MK.2 (15 touches), Stream Deck Mini (6 touches), Stream Deck XL (32 touches) ou Stream Deck + (molettes).
3.  Dans les réglages A/V, activer **Commande à distance OSC**. Le plug-in communique avec l'app via OSC.

Les touches affichent l'état de l'app, par exemple activé/désactivé ou les valeurs actuelles. Les touches de tranche suivent le même ordre que dans la table de mixage et commutent aussi les pistes hors voix.

### 14.2 Surface Mackie Control (MCU)

Dans les réglages A/V, sous **CONTRÔLEUR DE FADERS MCU (MIDI)**, choisissez le port MIDI de votre surface. La mention **RÉCEPTION** indique que des données arrivent de la surface.

| Élément de la surface             | Fonction                                                   |
|-----------------------------------|------------------------------------------------------------|
| 8 faders (sensibles au toucher)   | Volume des tranches, comme le fader à l'écran              |
| V-Pot, V-Pot enfoncé              | Pan, pan au centre                                         |
| REC, SOLO, MUTE, SELECT           | Par canal (REC sur les pistes, pas sur les bus)             |
| PLAY, STOP, RECORD                | Transport (STOP à l'arrêt revient au début)                |
| CYCLE                             | Boucle                                                     |
| Retour rapide, avance rapide      | Défilement                                                 |
| BANK, CHANNEL                     | Décaler la banque de faders de 8 tranches ou d'une tranche |

La banque de faders contient d'abord les pistes, puis vos groupes et bus AUX, les faders VCA, les groupes VOICE et IT s'ils existent, et enfin le master. L'affichage du timecode de la surface suit la position.

### 14.3 OSC et affichages dans le navigateur

- **OSC :** avec **Commande à distance OSC**, l'app reçoit sur le port 8000. Par défaut, elle n'accepte que les commandes de programmes situés sur le même ordinateur, par exemple du Stream Deck. Pour une surface de contrôle ou un script sur un autre ordinateur, activez **Accepter l'OSC d'autres ordinateurs**. Tout appareil du réseau peut alors piloter l'app, car OSC n'a pas de mot de passe. L'interrupteur agit immédiatement et n'est utilisable que si la commande à distance OSC est activée. Si OSC était déjà activé avant la mise à jour vers la version 2.1, la réception depuis le réseau reste activée.
- **Retours :** l'app renvoie les états, par défaut à 127.0.0.1:9000 (modifiable sous **RÉPONSE OSC VERS**, par exemple `192.168.1.42:9000` pour un autre ordinateur).
- Par OSC, vous accédez au transport, aux fonctions de piste (Arm, Solo, Mute, mode d'automation, polarité), au montage, aux marqueurs, aux affichages, au mono et au dim de l'écoute, à l'**AUTO MIX**, à la sauvegarde, à l'export et au talkback. Un export via OSC livre toujours tout le projet ([section 12.7](#k12-7)). Sur une console OSC avec banque de faders, les faders VCA se trouvent après les bus AUX, avec fader, mute, solo et nom.
- **Affichages de la surface de contrôle dans le navigateur :** activer **Affichages de la surface (web)**, copier les adresses avec **COPIER LES URL** et les ouvrir sur une tablette ou un second ordinateur du même réseau (port 8422, avec une clé d'accès dans l'adresse). La connexion n'est pas chiffrée : toute personne capable de lire le trafic réseau voit la clé d'accès et peut aussi ouvrir les affichages. Le projet et le mix ne peuvent pas être modifiés ainsi, seulement consultés ; la tuile tactile peut en plus faire défiler et zoomer la vue de la timeline.

}{}}## 15 Réglages, projets, sauvegarde et restauration

### 15.1 Réglages > Général{{ (Cmd+,)}{}}

| Ligne                 | Fonction |
|-----------------------|----------|
| Langue                | Automatique (langue du système), Deutsch, English, Français, Español, Italiano, Português. La modification prend effet au prochain lancement. |
| Langue du prompteur   | Langue dans laquelle la reconnaissance vocale suit le texte |
| Contrôle de niveau    | « Contrôle de niveau au lancement » activé ou désactivé. Désactivé par défaut. |
| Transcription         | « Transcrire automatiquement les enregistrements » activé ou désactivé. {{Désactivé par défaut :}{Nécessite le modèle vocal. Désactivé par défaut :}} l'application transcrit alors dès que l'éditeur de script est affiché ou qu'une fonction a besoin du texte ([section 5.2](#k5-2)). |
| Langue de la transcription | **Automatique (détecter)** ou une langue fixe. S'applique aux enregistrements transcrits ensuite. |
| Astuces               | « Réafficher les astuces » affiche de nouveau les remarques qui n'apparaissent qu'une fois |
| Sauvegardes du projet | Nombre de versions antérieures du fichier de projet conservées : Désactivé, 3, 5, 10, 20 ou 50. 10 par défaut ([section 15.4](#k15-4)) |

Directement dans le menu Réglages se trouve l'interrupteur **Fondu enchaîné au chevauchement** (activé par défaut, voir [chapitre 6](#k6)).

### 15.2 Réglages > Audio/vidéo (bouton A/V...)

La fenêtre est divisée en groupes {{**PÉRIPHÉRIQUE AUDIO**, **MATÉRIEL VIDÉO**, **ROUTAGE**, **ÉCOUTE ET ENREGISTREMENT** et **COMMANDE**.}{**PÉRIPHÉRIQUE AUDIO**, **ROUTAGE** et **ÉCOUTE ET ENREGISTREMENT**.}}

{{- **SORTIE et ENTRÉE :** périphériques de sortie et d'entrée, sélectionnables indépendamment l'un de l'autre, par exemple un micro USB avec une interface.
}{- **SORTIE et ENTRÉE :** c'est iPadOS qui choisit le périphérique. Une interface, un micro USB ou un casque connecté est utilisé automatiquement.
}}- **FRÉQUENCE D'ÉCHANTILLONNAGE et TAILLE DU TAMPON :** taille de la mémoire tampon de 32 à 1024 samples. Une petite mémoire tampon réduit la latence au casque, mais augmente la charge de calcul. En dessous figure la latence totale mesurée (« Aller-retour ... ms »).
{{- **MATÉRIEL VIDÉO :** sortie de l'image par un appareil vidéo de Blackmagic Design, avec **APPAREIL**, **CONTENU**, **FORMAT** et **DÉCALAGE DE L'IMAGE** ([section 13.5](#k13-5)). Si le pilote manque, seule une indication à ce sujet s'affiche ici.
}{}}- **Écoute matérielle directe (moniteur logiciel muet) :** laisser activé si vous vous écoutez via l'interface (réglage par défaut). L'écoute logicielle est alors muette, pour que vous ne vous entendiez pas deux fois.
- **DÉLAI D'ENREGISTREMENT :** décale les nouveaux takes de quelques samples si l'interface les enregistre avec un décalage.
{{- **Écoute à faible latence - sur les pistes armées / écoutées :** réduit la latence d'écoute pendant l'enregistrement. Sur les pistes armées et écoutées, les plug-ins sont contournés dès que leur latence cumulée dépasse la valeur **Limite** (0 à 30 ms, 5 ms par défaut). Ces plug-ins sont signalés en orange. En outre, ces pistes sortent de la compensation de latence des groupes et bus AUX, afin que leur entrée soit audible sans latence supplémentaire. L'export n'est pas concerné. Après chaque lancement, l'interrupteur est désactivé. L'app retient la valeur **Limite**.
- **En outre :** surface MCU, périphérique audio virtuel, affichages de la surface de contrôle dans le navigateur, OSC et caméra virtuelle ([chapitre 13](#k13) et 14).

}{- **Écoute à faible latence - sur les pistes armées / écoutées :** réduit la latence d'écoute pendant l'enregistrement. Les pistes armées et écoutées sortent alors de la compensation de latence des groupes et bus AUX. L'export n'est pas concerné. Après chaque lancement, l'interrupteur est désactivé.

}}### 15.3 Réglages du projet (bouton PROJET...)

Les modifications prennent effet immédiatement.

- **AUDIO, fréquence d'échantillonnage :** la fréquence d'échantillonnage est déterminée par le projet, pas par l'interface. Pour un projet vide, vous la réglez directement. Si le projet contient déjà du matériel, choisissez **Enregistrer une copie à une autre fréquence d'échantillonnage**. L'app convertit alors une copie, et l'original reste inchangé.
- **TEMPS ET IMAGE :** fréquence d'images (23,976 à 60 fps, y compris drop frame), timecode de début (choix rapide 00:00:00:00 ou 10:00:00:00) et **Depuis la vidéo**. Si la fréquence d'images de la vidéo diffère, elle s'affiche en rouge.
- **LOUDNESS :** profil de loudness et style de mixage ([section 7.1](#k7-1)).
- **ÉPISODE :** informations pour les podcasts ([section 12.5](#k12-5)).
- **AUTOMATION RADIO (CART) :** ID de cut, catégorie, classification, ID client, derniers mots, adresse web et période de diffusion. Sans date, l'élément est valable immédiatement et sans expiration. Le titre, l'auteur et le commentaire viennent de l'épisode. Ces informations ne sont écrites dans le fichier que si la case **Données cart** est cochée dans l'export ([section 12.8](#k12-8)).

### 15.4 Sauvegarde, modèles, restauration

- {{Enregistrer avec Cmd+S, Enregistrer sous avec Cmd+Shift+S ou via le bouton **FICHIER**. Un projet est un dossier portant l'extension `.voyz`.}{Enregistrer et Enregistrer sous se trouvent dans le menu **FICHIER**. Un projet porte l'extension `.voyz` et se trouve dans le dossier `Projects` de l'app. Dans l'app Fichiers, vous le trouvez sous **Sur mon iPad** \> **voyzSESSION**. Les projets que vous y déposez apparaissent sous **FICHIER** \> **Ouvrir un projet...**.}} Les projets des versions jusqu'à 2.2.0 portent l'extension `.satkproj` ; l'app continue de les ouvrir et conserve leur extension à la sauvegarde. Ces versions plus anciennes ne peuvent pas ouvrir `.voyz`. Les enregistrements audio sont placés directement dans le sous-dossier `audio` du projet enregistré. Il est donc conseillé d'enregistrer un nouveau projet avant le premier enregistrement audio. Le projet retient aussi la position de la tête de lecture ; à la prochaine ouverture, elle se trouve au même endroit.
- **Sauvegardes du projet :** chaque fois que vous enregistrez le projet, l'app place le fichier de projet enregistré jusque-là dans le sous-dossier `Backups` du projet. Il s'agit uniquement du fichier de projet, sans le son. Vous réglez le nombre de sauvegardes conservées sous Réglages \> **Général...** (10 par défaut). Une fois ce nombre atteint, la sauvegarde la plus ancienne est supprimée.
- **Revenir à une version antérieure :** dans le bouton **FICHIER**, **Revenir à la version enregistrée** ouvre le projet tel qu'il a été enregistré en dernier. Toutes les modifications depuis la dernière sauvegarde sont alors perdues, et cela ne peut pas être annulé. Sous **Revenir à une sauvegarde** figurent les sauvegardes avec date et heure, la plus récente en premier. La sauvegarde choisie est ouverte, le projet enregistré reste inchangé jusqu'à ce que vous enregistriez. Il devient alors lui-même une sauvegarde. Les deux commandes demandent confirmation et ne sont disponibles que pour un projet enregistré.
- {{Un Cmd+S pendant un **AUTO MIX** est mis en attente et exécuté ensuite.}{Si vous enregistrez le projet pendant un **AUTO MIX**, la commande est mise en attente et exécutée ensuite.}}
- **Modèles :** **FICHIER** \> **Enregistrer l'actuel comme modèle...** enregistre les pistes, les réglages,{{ les inserts,}{}} le profil et le texte du prompteur, mais aucun enregistrement audio, aucune vidéo, aucun chapitre et aucun marqueur. Les valeurs des modules sonores réglées à la main sont reprises, y compris celles de l'EQ. Ce que l'AUTO MIX a calculé à partir du son n'est pas repris, pas plus que la vitesse de lecture et le mode Shuffle. Vous créez ensuite de nouveaux projets avec **FICHIER** \> **Nouveau depuis un modèle**. Dans le modèle, les pistes hors voix conservent leur rôle et leur attribution aux pistes audio de la vidéo. Lors du prochain import vidéo, l'app remplit ces pistes ([section 3.4](#k3-4)). La destination d'export est aussi enregistrée dans le modèle.{{}{ Vous retirez un modèle personnel avec **FICHIER** \> **Supprimer le modèle**.}}
- **Sauvegarde automatique :** en cas de modifications, l'app enregistre toutes les 30 secondes un état de restauration. Après un plantage, elle propose cet état au lancement suivant. **Restaurer** l'ouvre, {{**Abandonner** le place dans la corbeille. **Plus tard** ou Échap le laisse}{**Abandonner** le supprime. **Plus tard** le laisse}} en place, et l'app redemande au lancement suivant. S'il existe plusieurs états, une seule fenêtre les affiche tous avec le nom du projet et l'heure ; le plus récent est sélectionné.
- **Enregistrement interrompu :** si un enregistrement en cours a été interrompu par un plantage, l'app affiche à l'ouverture suivante « Enregistrement interrompu trouvé ». **Restaurer** le crée sous forme de take, {{**Abandonner** place les fichiers dans la corbeille. **Plus tard**, Esc ou la fermeture de la fenêtre les laissent}{**Abandonner** supprime les fichiers. **Plus tard** ou la fermeture de la fenêtre les laisse}} en l'état, et l'app pose de nouveau la question à l'ouverture suivante.
{{- **Quitter :** en cas de modifications non enregistrées, l'app demande s'il faut enregistrer, rejeter ou annuler. La même question apparaît pour Nouveau et Ouvrir.}{- **Quitter l'app :** lorsque vous passez à une autre app, voyzSESSION PRO sauvegarde automatiquement l'état du projet. Même si iPadOS a fermé l'app entre-temps, elle rouvre le même projet au lancement suivant, avec les modifications non enregistrées. L'enregistrement et la lecture continuent en arrière-plan. Pour Nouveau et Ouvrir, l'app demande s'il faut enregistrer ou rejeter les modifications non enregistrées.}}
- **Sessions :** {{le champ avec le nom du projet dans la barre d'en-tête}{le symbole de liste dans la barre d'en-tête}} ouvre la liste de vos sessions. Chaque projet ouvert s'y ajoute de lui-même, jusqu'à 100 projets. Un clic sur un autre projet enregistre celui qui est ouvert et change de projet{{ ; Ctrl+Tab et Ctrl+Maj+Tab mènent à la session suivante et précédente.}{.}} À côté de chaque projet, vous voyez s'il est exporté, modifié depuis l'export ou pas encore exporté. **Ajouter un projet aux sessions...** ajoute un projet, **Retirer des sessions** le retire seulement de la liste ; les fichiers restent.

{{}{### 15.9 Transférer un projet vers le Mac

Vous pouvez poursuivre un projet de l'iPad dans voyzSESSION PRO sur le Mac, avec toutes les pistes, toutes les coupes et tous les réglages. Le transfert ne nécessite pas d'abonnement sur l'iPad.

1.  Choisissez **FICHIER** \> **Transférer vers le Mac...**. L'app enregistre le projet et ouvre la fenêtre de partage.
2.  Choisissez le moyen de transfert, par exemple AirDrop ou **Enregistrer dans Fichiers** (iCloud Drive, clé USB).
3.  Ouvrez le projet sur le Mac dans voyzSESSION PRO.

Si le projet contient une vidéo, elle est transmise dans un second fichier. Sur le Mac, laissez le projet et la vidéo dans le même dossier : l'app retrouve ainsi la vidéo. Le projet sur l'iPad reste tel quel.

Une version actuelle de voyzSESSION PRO doit être installée sur le Mac.

}}### 15.5 Réglages > Raccourcis clavier (Alt+K)

Sous Réglages \> **Raccourcis clavier...**, vous attribuez les touches de l'app selon vos souhaits. La fenêtre **Raccourcis clavier** liste les commandes classées par domaines, par exemple Transport, Édition, Fichier et Affichage. Les touches de chaque commande figurent à côté d'elle.

- **Ajouter une touche :** cliquez sur le signe plus à côté de la commande et appuyez sur la touche ou la combinaison de touches voulue.
- **Modifier ou supprimer une touche :** cliquez sur la touche et choisissez **Modifier ce raccourci** ou **Supprimer ce raccourci**.
- **Conflits :** si la touche est déjà attribuée à une autre commande, l'app demande si elle doit être attribuée à la nouvelle commande à la place (**Réattribuer**).
- **Réglages d'usine** rétablit, après confirmation, toutes les touches sur l'attribution par défaut ([annexe A](#anhang-a)).

L'attribution est enregistrée immédiatement et vaut pour tous les projets. Une touche que vous retirez à une commande ne déclenche plus cette commande.

## Annexe

### A Raccourcis clavier

{{Le tableau montre les réglages d'usine.}{Les touches s'appliquent avec un clavier connecté. Le tableau montre les réglages d'usine.}} Sous Réglages \> **Raccourcis clavier...** (Alt+K), vous pouvez modifier les touches ([section 15.5](#k15-5)). Les touches sans Cmd, Alt ou Control n'agissent pas tant qu'un champ de texte est actif.

| Domaine    | Touche                             | Fonction                                                     |
|------------|------------------------------------|--------------------------------------------------------------|
| Transport  | Barre d'espace                     | Lecture, arrêt                                               |
| Transport  | Alt+Espace | Pré-écouter la coupe ([section 6.15](#k6-15)) |
| Transport  | R                                  | Lancer ou terminer l'enregistrement                          |
| Transport  | L                                  | Boucle activée ou désactivée                                 |
| Transport  | Retour, Fin, Début                 | Au début, à la fin, à la position 0                          |
| Transport  | Virgule, point                     | 1 seconde en arrière ou en avant                             |
| Marqueurs  | Alt+M                              | Poser un marqueur                                            |
| Marqueurs | Cmd+Shift+Retour | Placer un chapitre à la tête de lecture |
| Marqueurs  | 1 à 9, Shift+1 à 9                 | Poser un marqueur, aller à un marqueur                       |
| Marqueurs  | Alt+virgule, Alt+point             | Marqueur précédent ou suivant                                |
| Édition    | Cmd+Z, Cmd+Shift+Z                 | Annuler, rétablir                                            |
| Édition    | Cmd+E                              | Scinder                                                      |
| Édition    | Cmd+G, Cmd+Shift+G | Grouper les régions, dissocier le groupe |
| Édition    | Cmd+X                              | Couper                                                       |
| Édition    | Cmd+C, Cmd+V, Cmd+D                | Copier, coller, dupliquer                                    |
| Édition    | Cmd+A                              | Sélectionner tous les takes                                  |
| Édition    | Suppr ou retour arrière            | Supprimer la sélection (plage, takes ou pistes sélectionnées) |
| Édition    | M                                  | Couper le son du take                                          |
| Édition    | S                                  | AutoCut                                                      |
| Édition | Q, W | Rogner le début jusqu'à la tête de lecture, Rogner la fin à partir de la tête de lecture |
| Édition | Cmd+Alt+1 à 9 | Ranger la sélection dans le chutier 1 à 9 ([section 6.11](#k6-11)) |
| Édition    | F                                  | Fondu ou fondu enchaîné                                      |
| Édition    | I                                  | Importer de l'audio à la tête de lecture                 |
| Édition    | Cmd+flèche haut/bas                | Déplacer le take sur la piste voisine, le copier avec Shift  |
| Édition    | Flèche gauche/droite               | Déplacer la sélection d'1 image, d'1 seconde avec Shift      |
| Affichage  | Cmd+=, Cmd+Moins                   | Zoom                                                         |
| Affichage  | 0, Z                               | Tout le projet, sélection                                    |
| Affichage  | Control+Alt+flèche haut/bas        | Hauteur des pistes                                           |
| Affichage  | Cmd+1, Cmd+2, Cmd+3                | Vidéo, prompteur, éditeur de script activés/désactivés           |
| Affichage  | Cmd+Alt+flèche haut/bas            | Hauteur de la forme d'onde                                   |
| Mixage     | Cmd+M                              | AUTO MIX                                                     |
| Projet | Cmd+N, Cmd+O | Nouveau projet vide, ouvrir un projet |
| Projet     | Cmd+S, Cmd+Shift+S                 | Enregistrer, enregistrer sous                                |
| Fenêtre    | Cmd+,                              | Réglages \> Général                                          |
| Fenêtre    | Alt+K                              | Réglages \> Raccourcis clavier                               |
{{| Fenêtre    | Cmd+9                              | Fenêtre vidéo                                                |
| Fenêtre    | Cmd+Shift+B                        | Fenêtre cabine                                               |
}{}}| Fenêtre    | Cmd+Shift+K                        | Chapitres                                                    |
| Prompteur  | Cmd+Plus, Cmd+Moins, Cmd+0         | Taille du texte                                              |
| Aide       | Cmd+Shift+/                        | Manuel                                                       |

### B Glossaire

| Terme                           | Signification                                                                                   |
|---------------------------------|-------------------------------------------------------------------------------------------------|
| AUTO MIX                        | Mixage automatique en mode Assist                                                               |
| Bus AUX                         | Canal collecteur alimenté par des sends, par exemple pour une réverbération commune |
| Bounce                          | Écrire le mix dans un fichier tel qu'on l'entend                                                |
| Clip gain                       | Volume appliqué directement au take, avant la tranche                                           |
| Fondu enchaîné                  | Transition progressive entre deux takes                                                         |
| Ducking                         | Abaissement automatique de la musique ou de l'ambiance pendant que quelqu'un parle              |
| Fader                           | Curseur de réglage du volume                                                                    |
| Groupe                          | Canal collecteur dans lequel les pistes arrivent par leur sortie, par exemple VOICE et IT |
{{| Insert                          | Emplacement pour un plug-in dans la tranche                                                     |
}{}}| IT (version internationale)     | Tous les éléments sauf la voix : son direct, musique, ambiance, effets                          |
| Link                            | Liaison de pistes dont le fader, le mute, le solo et l'armement réagissent ensemble |
| LRA                             | Plage de loudness, c'est-à-dire l'ampleur des variations de loudness sur l'ensemble du programme |
| LUFS, LU                        | Unités de mesure du loudness perçu. -23 LUFS est la norme de la télévision en Europe.       |
| Son direct                      | Son d'origine de la vidéo, par exemple une interview                                            |
| Polarité                        | Orientation de l'oscillation. Inversée, elle s'annule avec l'original. |
| Pré-fader, post-fader           | Prélèvement d'un send avant ou après le fader |
| Pre-roll, post-roll             | Temps de défilement avant et après un enregistrement                                            |
| Punch                           | Enregistrement limité à une plage définie, pour remplacer un passage                             |
| Reconformation                       | Adaptation du projet à un montage image modifié |
| Rôle                            | Type de contenu d'une piste (voix, musique, etc.), pilote l'automatisme                         |
| Armer                           | Préparer une piste pour l'enregistrement                                                        |
| Send                            | Dérivation d'un signal vers un bus AUX, en plus de la sortie |
| Sidechain                       | Signal externe auquel réagit {{un plug-in ou une bande}{une bande}} d'EQ |
| Stem                            | Élément isolé du mix sous forme de fichier séparé, par exemple la voix seule                    |
| Point de synchro                | Endroit marqué dans un take, déterminant lors du déplacement et du positionnement |
| Take, région                    | Morceau d'audio enregistré ou importé sur une piste                                             |
| Groupe de régions | Régions sélectionnées et modifiées ensemble{{ (Cmd+G)}{}} |
| True Peak (dBTP)                | Valeur crête maximale réelle du signal                                                          |
| VCA                             | Fader sans audio propre, qui modifie ensemble le volume de ses membres |

### C Dépannage

| Problème                                                    | Solution                                                                                                                                                                                       |
|-------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Le contrôle de niveau affiche « Aucun signal »              | {{Vérifier le micro dans le contrôle de niveau et sous A/V... \> ENTRÉE. Vérifier aussi que macOS autorise l'accès au micro (Réglages Système \> Confidentialité et sécurité \> Micro).}{Vérifier le branchement du micro et l'entrée dans l'en-tête de piste. Vérifier aussi qu'iPadOS autorise l'accès au micro (Réglages \> Confidentialité et sécurité \> Micro).}}          |
| REC ne lance pas d'enregistrement                           | Une piste doit être armée (R). Sans piste armée, l'app affiche « Aucune piste armée ». Un nouveau projet doit d'abord être enregistré.                                                        |
| Votre propre voix s'entend en double ou avec de l'écho      | La voix arrive en même temps par l'interface et par le logiciel. Sous A/V..., activer Écoute matérielle directe ou désactiver le Direct Monitor de l'interface.                              |
| AUTO MIX ne démarre pas                                     | Désactiver le solo, terminer l'enregistrement en cours, passer en mode Assist. Au moins un take doit exister.                                                                                 |
| AUTO MIX s'allume en bleu                                   | Le mix enregistré ne correspond plus au projet. Relancer AUTO MIX.                                                                                                                             |
| Message indiquant que l'export écrêterait (mode Manual)     | Baisser le fader master ou activer « Normaliser » lors de l'export.                                                                                                                            |
{{| Un plug-in manque dans la liste                             | Dans le menu du slot, choisir Analyser les plug-ins... Les instruments ne sont jamais proposés.                                                                                               |
| Un plug-in fait planter l'app                               | Le plug-in est placé sur la liste de blocage au lancement suivant. Après une mise à jour du plug-in, relancer l'analyse.                                                                     |
}{}}| Le prompteur ne suit pas la voix                            | Autoriser la reconnaissance vocale {{dans macOS et activer la dictée}{(Réglages \> Confidentialité et sécurité \> Reconnaissance vocale) et activer la dictée}}. Régler la langue du texte avec LANG.                                                                                      |
| L'éditeur de script reste vide                                 | Vérifier le rôle de la piste : seules les pistes voix et son direct sont transcrites. Un fichier importé a souvent « Aucun rôle » ; choisir alors **Son direct**. Appuyer ensuite sur Transcrire si le bouton apparaît ([section 5.2](#k5-2)).                                                                                                                        |
{{| La caméra virtuelle n'apparaît pas                          | L'app doit se trouver dans le dossier Applications. Autoriser l'extension dans les Réglages Système, redémarrer le Mac si nécessaire et, sous A/V..., activer la caméra.                      |
| voyzSESSION Send ou Return manque                           | Installer le pilote sous A/V... et redémarrer l'app.                                                                                                                                           |
| Le matériel vidéo est grisé ou n'affiche pas d'image | La raison est indiquée : installer ou mettre à jour Desktop Video (version 16 ou plus récente), activer ses extensions dans les Réglages Système, raccorder l'appareil avec un câble Thunderbolt. Si une autre application utilise l'appareil, y arrêter la sortie vidéo ([section 13.5](#k13-5)). |
}{| Le modèle vocal ne se charge pas | Vérifier la connexion Internet. L'iPad doit disposer d'environ 720 Mo libres. Toucher ensuite de nouveau Transcrire. |
| Un abonnement n'est pas reconnu | Ouvrir Réglages \> Abonnement... et toucher Restaurer les achats. L'iPad doit être connecté avec le compte Apple qui a acheté l'abonnement. |
}}| La fréquence d'images s'affiche en rouge                    | La vidéo et le projet ont des fréquences d'images différentes. Sous PROJET..., choisir « Depuis la vidéo ».                                                                                   |
| L'export s'interrompt : destination inaccessible            | {{Connecter le lecteur réseau ou choisir un autre dossier sous Destination dans la fenêtre d'export.}{Dans la fenêtre d'export, choisir de nouveau le dossier sous Destination ou régler « Demander à chaque export ».}} |
{{| Import AAF : fichiers média introuvables                    | Cliquer sur **Choisir un dossier...** et indiquer le dossier contenant les médias du montage. L'app cherche aussi dans les sous-dossiers. |
}{}}| Un take ne peut pas être déplacé | Sa position est verrouillée (cadenas devant le nom). Par clic droit, désactiver Verrouiller la position. |
| Insérer du temps ou Supprimer et décaler ne fait rien | Tracer d'abord une plage sur les pistes. Si l'app signale des régions verrouillées, les déverrouiller. |
| Coller n'insère pas tout | Il manque des pistes sous la piste cible pour un contenu multipiste. Créer des pistes ou coller plus haut. |
| Déplacer à l'horodatage d'origine manque ou est grisé | Le fichier n'a pas d'horodatage BWF, ou l'horodatage précède le timecode de début du projet. Vérifier le timecode de début sous PROJET... |
| Reconformation : les temps ne correspondent pas au timecode de début | Adapter le timecode de début et la fréquence d'images à la séquence sous PROJET... et relancer la reconformation. |
| Une piste a disparu après l'ouverture | Elle est masquée. Une ligne bleue sous la piste précédente indique l'endroit. Clic droit sur un en-tête de piste, Afficher toutes les pistes. |
| Une piste est muette après la suppression d'un groupe | Sa sortie est réglée sur Aucune sortie. Dans la tranche, sous SORTIE, choisir une nouvelle destination {{ou annuler la suppression avec Cmd+Z}{ou revenir sur la suppression avec Annuler}}. |
| L'app a planté                                              | Au lancement suivant, choisir la restauration. En cas de modifications, l'app sauvegarde toutes les 30 secondes.                                                                              |
{{| Le support demande le journal | Dans le menu de l'app voyzSESSION PRO, choisir Afficher le journal dans le Finder. Le Finder sélectionne le fichier `voyzSESSION.log`. |
}{}}| Plusieurs régions bougent ensemble | Elles sont groupées (maillons devant le nom). {{Cmd+Shift+G dissout le groupe.}{Les séparer avec Édition \> Dissocier le groupe.}} |
| Mauvaise langue d'interface                                 | Choisir Réglages \> Général \> Langue et redémarrer l'app.                                                                                                                                     |

### D Marques

Tous les noms de produits et de sociétés cités dans ce manuel sont des marques ou des marques déposées de leurs propriétaires respectifs. Ils ne sont cités que pour indiquer avec quoi voyzSESSION PRO fonctionne. Leur mention n'implique aucun lien avec ces sociétés ni aucune recommandation de leur part.
