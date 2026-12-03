"""mTALKIE, document « Guide » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide de l'utilisateur", "User guide"), "cover-guide.jpg")
d.cover(("Ouvrir un jeu, retrouver une réplique par son texte, l'écouter, l'exporter en WAV, AIFF ou FLAC, ou l'envoyer à mCASTING.",
         "Open a game, find a line by its text, play it, export it as WAV, AIFF or FLAC, or send it to mCASTING."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Prise en main", "Getting started"),
         ("mTALKIE lit les fichiers de voix des jeux d'aventure classiques. Vos fichiers d'origine ne sont jamais modifiés.",
          "mTALKIE reads the speech files of classic adventure games. Your original files are never modified."),
         "start.jpg", ("Démarrer", "Start"))

d.add(title(("Installation", "Installation"), ("En quatre étapes", "In four steps")) +
      cards([("1 · Télécharger", "Prenez le fichier <code>.zip</code> de la dernière version sur GitHub (page « Releases »).", "1 · Download", "Take the latest <code>.zip</code> from GitHub (“Releases” page)."),
             ("2 · Installer", "Décompressez, puis glissez <b>mTALKIE.app</b> dans Applications.", "2 · Install", "Unzip, then drag <b>mTALKIE.app</b> into Applications."),
             ("3 · Ouvrir", "Glissez sur la fenêtre le fichier de voix, le jeu ou son dossier.", "3 · Open", "Drop the voice file, the game or its folder on the window."),
             ("4 · Écouter", "Double-cliquez sur une réplique, ou appuyez sur Espace.", "4 · Listen", "Double-click a line, or press Space.")]) +
      table((["Il vous faut", "Détail"], ["You need", "Detail"]),
            [(["Un Mac", "Apple Silicon, macOS 15 ou plus récent"], ["A Mac", "Apple Silicon, macOS 15 or later"]),
             (["Vos jeux", "Vos propres copies, en CD, GOG, Steam ou ScummVM"], ["Your games", "Your own copies: CD, GOG, Steam or ScummVM"]),
             (["Réseau", "Seulement pour chercher les mises à jour sur GitHub"], ["Network", "Only to look for updates on GitHub"]),
             (["Langues", "Français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"])]),
      ("Démarrer", "Start"))

d.add(title(("Accueil", "Home"), ("Avant d'ouvrir un jeu", "Before you open a game")) +
      shot("vide", ("À gauche, les fichiers ouverts récemment. Au centre, la zone où déposer un fichier ou un dossier.",
                    "On the left, recently opened files. In the middle, the area where you drop a file or a folder.")) +
      note(("Déposez le dossier du jeu si vous ne savez pas quel fichier contient les voix : mTALKIE le cherche pour vous.",
            "Drop the game's folder if you do not know which file holds the voices: mTALKIE finds it for you.")),
      ("Démarrer", "Start"))

d.add(title(("Démarrer", "Start"), ("Pourquoi mTALKIE ?", "Why mTALKIE?")) +
      text(["J'ai eu besoin de mTALKIE en développant un jeu d'aventure personnel, un jeu de fan pour les fans des jeux vidéo des années 90 et 2000. Pour donner une voix à mes personnages, je revenais sans cesse aux jeux qui m'ont donné envie d'en faire un, à la façon dont leurs comédiens jouaient et dont on les dirigeait. mTALKIE me permet de retrouver une réplique précise, de la réécouter avec son texte et de la garder comme référence dans mCASTING, l'outil de casting vocal du DESKTOP MAC TOOLKIT.", "L'appli ne contient aucun fichier de jeu et n'en télécharge aucun. Elle lit les fichiers d'un jeu que vous avez déjà, sans les modifier. Les voix, les textes et les sons appartiennent toujours à leurs auteurs et à leurs éditeurs. Ce que vous en tirez est réservé à un usage privé, pour écouter, étudier ou préparer un casting. L'appli n'est pas faite pour republier ces enregistrements, les revendre ou remplacer un comédien dans une production diffusée.", "mTALKIE est gratuite et open source, et je n'en tire aucun revenu. Ces jeux ont été faits il y a parfois plus de trente ans par des équipes de scénaristes, de comédiens, d'ingénieurs du son et de programmeurs, et je les aime trop pour vouloir leur prendre quoi que ce soit. Si une réplique vous rappelle à quel point l'un d'eux était bon, achetez-le et rejouez-y."],
           ["I needed mTALKIE while developing a personal adventure game, a fan game for fans of the video games of the 1990s and 2000s. To give my characters a voice, I kept going back to the games that made me want to make one, and to the way their actors performed and were directed. mTALKIE lets me find a specific line, listen to it again with its text and keep it as a reference in mCASTING, the voice-casting app of the DESKTOP MAC TOOLKIT.", "The app contains no game files and downloads none. It reads the files of a game you already own and never changes them. The voices, text and sounds still belong to their authors and publishers. What you take from them is for private use: listening, studying or preparing a casting. The app is not meant for republishing these recordings, selling them or replacing an actor in a released production.", "mTALKIE is free and open source, and I make no money from it. These games were made, sometimes more than thirty years ago, by teams of writers, actors, sound engineers and programmers, and I love them too much to want to take anything from them. If a line reminds you how good one of them was, buy it and play it again."], tags=True),
      ("Démarrer", "Start"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Les jeux pris en charge", "Supported games"),
         ("LucasArts, Sierra, Revolution, Telltale et quelques autres : une vingtaine de formats de voix.",
          "LucasArts, Sierra, Revolution, Telltale and a few others: about twenty speech formats."),
         "games.jpg", ("Jeux", "Games"), right=True)

d.add(title(("Jeux", "Games"), ("Quel fichier ouvrir", "Which file to open")) +
      table((["Jeu", "Fichier"], ["Game", "File"]),
            [(["Indiana Jones and the Fate of Atlantis, Day of the Tentacle, Sam & Max (CD)", "<code>MONSTER.SOU</code>, ou <code>.SO3</code>, <code>.SOG</code>, <code>.SOF</code>"],
              ["Indiana Jones and the Fate of Atlantis, Day of the Tentacle, Sam & Max (CD)", "<code>MONSTER.SOU</code>, or <code>.SO3</code>, <code>.SOG</code>, <code>.SOF</code>"]),
             (["Monkey Island 1 et 2, Special Edition", "<code>audio/Speech.xwb</code>"], ["Monkey Island 1 and 2, Special Edition", "<code>audio/Speech.xwb</code>"]),
             (["The Dig, The Curse of Monkey Island", "<code>DIGVOICE.BUN</code>, <code>VOXDISK1.BUN</code>"], ["The Dig, The Curse of Monkey Island", "<code>DIGVOICE.BUN</code>, <code>VOXDISK1.BUN</code>"]),
             (["Escape from Monkey Island", "<code>voiceAll.m4b</code>"], ["Escape from Monkey Island", "<code>voiceAll.m4b</code>"]),
             (["Jeux Sierra en CD (Space Quest 6…)", "<code>RESOURCE.AUD</code>"], ["Sierra CD games (Space Quest 6…)", "<code>RESOURCE.AUD</code>"]),
             (["Broken Sword, Reforged, Broken Sword 2 Remastered", "<code>speech1.clv</code>, <code>english.osa</code>, <code>Speech_english.dat</code>"],
              ["Broken Sword, Reforged, Broken Sword 2 Remastered", "<code>speech1.clv</code>, <code>english.osa</code>, <code>Speech_english.dat</code>"]),
             (["Thimbleweed Park", "<code>ThimbleweedPark.ggpack2</code>"], ["Thimbleweed Park", "<code>ThimbleweedPark.ggpack2</code>"]),
             (["Flight of the Amazon Queen (CD)", "<code>queen.1c</code>"], ["Flight of the Amazon Queen (CD)", "<code>queen.1c</code>"]),
             (["Tales of Monkey Island (épisodes 1 à 5)", "<code>…_pc_voice.ttarch</code>"], ["Tales of Monkey Island (episodes 1 to 5)", "<code>…_pc_voice.ttarch</code>"]),
             (["Star Trek: Judgment Rites (CD)", "<code>STJR1.dat</code> ou fichiers <code>.VCC</code>"], ["Star Trek: Judgment Rites (CD)", "<code>STJR1.dat</code> or <code>.VCC</code> files"]),
             (["Leisure Suit Larry (CrazyBunch, 2 jeux)", "le jeu lui-même"], ["Leisure Suit Larry (CrazyBunch, 2 games)", "the game itself"]),
             (["Doom, Doom II, Duke Nukem 3D et jeux Build", "<code>DOOM.WAD</code>, <code>DUKE3D.GRP</code>…"], ["Doom, Doom II, Duke Nukem 3D and Build games", "<code>DOOM.WAD</code>, <code>DUKE3D.GRP</code>…"])]),
      ("Jeux", "Games"))

d.add(title(("Textes", "Texts"), ("Ce que dit chaque réplique", "What each line says")) +
      text(["mTALKIE retrouve la phrase prononcée dans les scripts ou les sous-titres du jeu. Selon le jeu, le texte existe en une seule langue ou en plusieurs : jusqu'à huit pour les Leisure Suit Larry, sept pour Broken Sword 2 Remastered.",
            "Quand le jeu propose plusieurs langues, le lien <b>Langue des textes…</b> de la colonne de gauche permet d'en changer. Pour les jeux LucasArts en CD, <b>Textes d'une autre langue…</b> lit le fichier de scripts d'une autre édition : même doublage, sous-titres traduits."],
           ["mTALKIE finds the spoken sentence in the game's scripts or subtitles. Depending on the game, the text exists in one language or in several: up to eight for the Leisure Suit Larry games, seven for Broken Sword 2 Remastered.",
            "When the game offers several languages, the <b>Text language…</b> link in the left column switches between them. For LucasArts CD games, <b>Texts in another language…</b> reads the script file of another edition: same voices, translated subtitles."], tags=True) +
      note(("Certains jeux donnent aussi le nom de chaque réplique (éditions spéciales, Broken Sword 2, Tales of Monkey Island) : une colonne Nom apparaît alors.",
            "Some games also name each line (Special Editions, Broken Sword 2, Tales of Monkey Island): a Name column then appears.")),
      ("Jeux", "Games"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Écouter et chercher", "Listen and search"),
         ("Des milliers de répliques dans une liste rapide, avec le texte, la forme d'onde et la durée de chacune.",
          "Thousands of lines in a fast list, each with its text, waveform and length."),
         "listen.jpg", ("Écouter", "Listen"))

d.add(title(("Fenêtre", "Window"), ("Un jeu ouvert", "A game open")) +
      shot_marked("liste", [(88.5, 2.6), (16.5, 7.6), (5, 30.6), (16.5, 34.6), (28, 8.8), (20.3, 24.7), (71, 91.6), (88, 91.6)],
            [("Ouvrir un autre fichier. Le nom du jeu s'affiche à côté.", "Open another file. The game's name is shown next to it."),
             ("Format, nombre de répliques, durée totale, fréquence et textes trouvés.", "Format, number of lines, total length, sample rate and texts found."),
             ("Choisir la langue des textes, ou ceux d'une autre édition.", "Choose the text language, or the texts of another edition."),
             ("Format et dossier de l'export. Cliquez sur le chemin pour en changer.", "Export format and folder. Click the path to change it."),
             ("Filtrer par texte, numéro ou décalage.", "Filter by text, number or offset."),
             ("Cochez les répliques à exporter ou à envoyer.", "Tick the lines to export or send."),
             ("Envoyer la sélection ou le jeu entier à mCASTING.", "Send the selection or the whole game to mCASTING."),
             ("Exporter la sélection, ou toutes les répliques.", "Export the selection, or every line.")]),
      ("Écouter", "Listen"))

d.add(title(("Chercher", "Search"), ("Retrouver une réplique", "Find a line")) +
      shot("filtre", ("Le filtre « phare » ne garde que les répliques qui contiennent ce mot.", "The filter “lighthouse” keeps only the lines that contain the word.")) +
      table((["Tapez", "Vous obtenez"], ["Type", "You get"]),
            [(["un mot", "les répliques dont le texte ou le nom le contient, accents ignorés"], ["a word", "the lines whose text or name contains it, accents ignored"]),
             (["<code>0012</code>", "la réplique numéro 12"], ["<code>0012</code>", "line number 12"]),
             (["<code>01b836</code>", "la réplique à ce décalage dans le fichier"], ["<code>01b836</code>", "the line at that offset in the file"]),
             (["<code>&gt; 3</code>", "les répliques de plus de 3 secondes"], ["<code>&gt; 3</code>", "the lines longer than 3 seconds"])]) +
      bullets([("Cliquez sur un en-tête de colonne pour trier par numéro, texte, durée ou décalage.", "Click a column header to sort by number, text, length or offset."),
               ("Double-clic ou Espace : écouter. Glisser une ligne vers le Finder : un fichier WAV.", "Double-click or Space: play. Drag a row to the Finder: a WAV file.")]),
      ("Écouter", "Listen"))

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("Exporter", "Exporting"),
         ("Toutes les répliques ou une sélection, en WAV, AIFF ou FLAC, avec des noms de fichiers à votre goût.",
          "All lines or a selection, as WAV, AIFF or FLAC, with file names the way you want them."),
         "export.jpg", ("Exporter", "Export"), right=True)

d.add(title(("Exporter", "Export"), ("Formats et noms", "Formats and names")) +
      table((["Format", "Contenu"], ["Format", "Contents"]),
            [(["WAV", "copie exacte des échantillons d'origine (8 bits pour les jeux en CD)"], ["WAV", "exact copy of the original samples (8-bit for CD games)"]),
             (["AIFF", "16 bits, pour les logiciels qui refusent le 8 bits"], ["AIFF", "16-bit, for software that refuses 8-bit audio"]),
             (["FLAC", "compressé sans perte, plus léger"], ["FLAC", "lossless and smaller"])]) +
      table((["Balise", "Remplacée par"], ["Tag", "Replaced by"]),
            [(["<code>{fichier}</code>", "le nom du fichier de voix"], ["<code>{file}</code>", "the voice file's name"]),
             (["<code>{n°}</code>", "le numéro de la réplique"], ["<code>{n}</code>", "the line number"]),
             (["<code>{décalage}</code>", "la référence utilisée par les scripts du jeu et ScummVM"], ["<code>{offset}</code>", "the reference used by the game scripts and ScummVM"]),
             (["<code>{texte}</code>, <code>{nom}</code>", "le début du texte, le nom de la réplique"], ["<code>{text}</code>, <code>{name}</code>", "the start of the text, the line's name"])]) +
      shot_side("export", *("<p>Pendant l'export, la feuille montre l'avancement et le temps restant. À la fin, elle compte les fichiers écrits et ouvre le dossier dans le Finder.</p>",
                           "<p>During the export, the sheet shows progress and time left. At the end, it counts the files written and opens the folder in the Finder.</p>"), width="70mm"),
      ("Exporter", "Export"))

d.add(title(("Réglages", "Settings"), ("Une seule fenêtre", "A single window")) +
      shot("reglages", ("Format par défaut, modèle de nom, sous-dossier par jeu et mises à jour.", "Default format, name pattern, one subfolder per game and updates."), width="120mm") +
      bullets([("« Sous-dossier par jeu » : chaque jeu exporté a son propre dossier.", "“Subfolder per game”: each exported game gets its own folder."),
               ("« Variante » : un clic pose le modèle <code>{n°}_{décalage}</code>, pratique pour retrouver la réplique dans ScummVM.", "“Variant”: one click sets the <code>{n}_{offset}</code> pattern, handy to find the line in ScummVM."),
               ("Les mises à jour sont cherchées une fois par jour, jamais installées pendant un export.", "Updates are checked once a day and never installed during an export.")]),
      ("Exporter", "Export"))

# 5 -------------------------------------------------------------------------------------------------------------------------------
d.opener("5", ("Envoyer à mCASTING", "Sending to mCASTING"),
         ("mCASTING, l'appli de casting de voix du DESKTOP MAC TOOLKIT, reçoit une voix à cloner ou toutes les répliques d'un jeu.",
          "mCASTING, the voice-casting app of the DESKTOP MAC TOOLKIT, receives a voice to clone or every line of a game."),
         "casting.jpg", ("mCASTING", "mCASTING"))

d.add(title(("Voix", "Voice"), ("Une voix à cloner", "A voice to clone")) +
      shot_side("voix", *("<p>Sélectionnez quelques répliques d'un même personnage, puis <b>Envoyer à mCASTING › Voix à cloner</b>.</p><p>mTALKIE assemble un extrait de 15 à 25 secondes, avec 0,3 s de silence entre les répliques et un volume égalisé. Le texte de référence est repris des sous-titres, vous n'avez donc rien à transcrire.</p><p>Donnez un nom à la voix, sa langue et son genre, écoutez l'extrait, puis certifiez avoir le droit de l'utiliser.</p>",
                         "<p>Select a few lines of one character, then <b>Send to mCASTING › Voice to clone</b>.</p><p>mTALKIE assembles a 15 to 25 second clip, with 0.3 s of silence between lines and matched levels. The reference text is taken from the subtitles, so you have nothing to transcribe.</p><p>Name the voice, set its language and gender, listen to the clip, then certify you have the right to use it.</p>"), width="62mm"),
      ("mCASTING", "mCASTING"))

d.add(title(("Répliques", "Lines"), ("Une base de répliques", "A line database")) +
      shot_side("lignes", *("<p><b>Répliques vers la base</b> envoie la sélection ou le jeu entier : texte, personnage quand le jeu le donne, étiquettes automatiques (rire, cri, question…) et, si vous le voulez, un son AAC léger.</p><p>Dans mCASTING, ces répliques deviennent une base où chercher une intonation.</p>",
                           "<p><b>Lines to the database</b> sends the selection or the whole game: text, speaker when the game names it, automatic tags (laugh, scream, question…) and, if you want, light AAC audio.</p><p>In mCASTING, these lines become a database where you can search for a delivery.</p>"), width="72mm") +
      note(("Les répliques et les voix des jeux sont protégées : usage privé et essais seulement.",
            "Game lines and voices are copyrighted: private use and tests only.")),
      ("mCASTING", "mCASTING"))

# 6 -------------------------------------------------------------------------------------------------------------------------------
d.chapter("6", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mTALKIE fait partie du DESKTOP MAC TOOLKIT.", "mTALKIE is part of the DESKTOP MAC TOOLKIT.") +
      text(["L'appli est publiée sous <b>licence MIT</b>, en l'état et sans garantie. Le code est sur <b>github.com/starbudweiser/mTALKIE</b>. Elle est écrite en Swift, sans ffmpeg ni autre dépendance.",
            "Servez-vous-en avec vos propres copies des jeux. mTALKIE n'a aucun lien avec LucasArts, Sierra, Revolution Software, Telltale Games, Interplay ni le projet ScummVM. Les captures de ce guide montrent un jeu inventé, « Le Phare de Brumeval »."],
           ["The app is published under the <b>MIT license</b>, as is and without warranty. The code is at <b>github.com/starbudweiser/mTALKIE</b>. It is written in Swift, with no ffmpeg or other dependency.",
            "Use it with your own copies of the games. mTALKIE is not affiliated with LucasArts, Sierra, Revolution Software, Telltale Games, Interplay or the ScummVM project. The screenshots in this guide show a made-up game, “The Brumeval Lighthouse”."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, aucune fonction bloquée. Lien en bas de la fenêtre « À propos » : github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, no feature locked. Link at the bottom of the “About” window: github.com/sponsors/starbudweiser.")) +
      stats([("20+", ("formats de voix", "speech formats")), ("3", ("formats d'export", "export formats")), ("4", ("langues", "languages")), ("2.2", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
