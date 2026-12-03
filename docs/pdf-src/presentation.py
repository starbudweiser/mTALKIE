"""mTALKIE, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Les voix des jeux d'aventure classiques, réplique par réplique, avec leur texte. À écouter, exporter ou envoyer à mCASTING.",
         "The voices of classic adventure games, line by line, with their text. Play them, export them or send them to mCASTING."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Ce que fait l'appli", "What the app does"),
         ("Glissez un jeu sur la fenêtre : chaque réplique apparaît avec ce qu'elle dit.",
          "Drop a game on the window: every line appears with what it says."),
         "listen.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Quatre points forts", "Four strong points")) +
      cards([("Le jeu suffit", "Déposez le fichier de voix, le jeu ou son dossier : mTALKIE trouve les voix tout seul.", "The game is enough", "Drop the voice file, the game or its folder: mTALKIE finds the voices on its own."),
             ("Le texte de chaque réplique", "Lu dans les scripts ou les sous-titres du jeu, parfois en sept ou huit langues.", "The text of every line", "Read from the game's scripts or subtitles, sometimes in seven or eight languages."),
             ("Une liste rapide", "Des milliers de répliques, triées et filtrées à la volée, écoutées d'un double-clic.", "A fast list", "Thousands of lines, sorted and filtered on the fly, played with a double-click."),
             ("Vos fichiers intacts", "mTALKIE lit sans rien écrire dans le jeu. Écrit en Swift, sans dépendance.", "Your files untouched", "mTALKIE reads without writing anything to the game. Written in Swift, with no dependency.")]),
      ("Présentation", "Overview"))

d.add(title(("Fenêtre", "Window"), ("Un jeu ouvert", "A game open")) +
      shot("liste", ("À gauche, le fichier et l'export ; au centre, les répliques avec leur texte, leur forme d'onde et leur durée.",
                     "On the left, the file and the export; in the middle, the lines with their text, waveform and length.")),
      ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Pourquoi mTALKIE ?", "Why mTALKIE?")) +
      text(["J'ai eu besoin de mTALKIE en développant un jeu d'aventure personnel, un jeu de fan pour les fans des jeux vidéo des années 90 et 2000. Pour donner une voix à mes personnages, je revenais sans cesse aux jeux qui m'ont donné envie d'en faire un, à la façon dont leurs comédiens jouaient et dont on les dirigeait. mTALKIE me permet de retrouver une réplique précise, de la réécouter avec son texte et de la garder comme référence dans mCASTING, l'outil de casting vocal du DESKTOP MAC TOOLKIT.", "L'appli ne contient aucun fichier de jeu et n'en télécharge aucun. Elle lit les fichiers d'un jeu que vous avez déjà, sans les modifier. Les voix, les textes et les sons appartiennent toujours à leurs auteurs et à leurs éditeurs. Ce que vous en tirez est réservé à un usage privé, pour écouter, étudier ou préparer un casting. L'appli n'est pas faite pour republier ces enregistrements, les revendre ou remplacer un comédien dans une production diffusée.", "mTALKIE est gratuite et open source, et je n'en tire aucun revenu. Ces jeux ont été faits il y a parfois plus de trente ans par des équipes de scénaristes, de comédiens, d'ingénieurs du son et de programmeurs, et je les aime trop pour vouloir leur prendre quoi que ce soit. Si une réplique vous rappelle à quel point l'un d'eux était bon, achetez-le et rejouez-y."],
           ["I needed mTALKIE while developing a personal adventure game, a fan game for fans of the video games of the 1990s and 2000s. To give my characters a voice, I kept going back to the games that made me want to make one, and to the way their actors performed and were directed. mTALKIE lets me find a specific line, listen to it again with its text and keep it as a reference in mCASTING, the voice-casting app of the DESKTOP MAC TOOLKIT.", "The app contains no game files and downloads none. It reads the files of a game you already own and never changes them. The voices, text and sounds still belong to their authors and publishers. What you take from them is for private use: listening, studying or preparing a casting. The app is not meant for republishing these recordings, selling them or replacing an actor in a released production.", "mTALKIE is free and open source, and I make no money from it. These games were made, sometimes more than thirty years ago, by teams of writers, actors, sound engineers and programmers, and I love them too much to want to take anything from them. If a line reminds you how good one of them was, buy it and play it again."], tags=True),
      ("Présentation", "Overview"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Les jeux", "The games"),
         ("Des jeux LucasArts en CD aux remasters récents, une vingtaine de formats de voix.",
          "From LucasArts CD games to recent remasters, about twenty speech formats."),
         "games.jpg", ("Jeux", "Games"), right=True)

d.add(title(("Jeux", "Games"), ("Ce que mTALKIE sait ouvrir", "What mTALKIE can open")) +
      table((["Éditeur", "Jeux"], ["Publisher", "Games"]),
            [(["LucasArts", "Indiana Jones 4, Day of the Tentacle, Sam & Max, The Dig, Monkey Island 1 à 4 (dont les Special Editions)"],
              ["LucasArts", "Indiana Jones 4, Day of the Tentacle, Sam & Max, The Dig, Monkey Island 1 to 4 (Special Editions included)"]),
             (["Sierra", "jeux SCI32 en CD, comme Space Quest 6"], ["Sierra", "SCI32 CD games, such as Space Quest 6"]),
             (["Revolution", "Broken Sword (ScummVM et Reforged), Broken Sword 2 Remastered"], ["Revolution", "Broken Sword (ScummVM and Reforged), Broken Sword 2 Remastered"]),
             (["Telltale", "Tales of Monkey Island, épisodes 1 à 5"], ["Telltale", "Tales of Monkey Island, episodes 1 to 5"]),
             (["Terrible Toybox", "Thimbleweed Park"], ["Terrible Toybox", "Thimbleweed Park"]),
             (["Autres", "Flight of the Amazon Queen, Star Trek: Judgment Rites, Leisure Suit Larry (CrazyBunch), Doom, Duke Nukem 3D et les jeux Build"],
              ["Others", "Flight of the Amazon Queen, Star Trek: Judgment Rites, Leisure Suit Larry (CrazyBunch), Doom, Duke Nukem 3D and Build games"])]) +
      note(("Servez-vous de vos propres copies des jeux. Les captures de ce document montrent un jeu inventé.",
            "Use your own copies of the games. The screenshots in this document show a made-up game.")),
      ("Jeux", "Games"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Exporter et partager", "Export and share"),
         ("Des fichiers audio propres, ou une voix prête à cloner dans mCASTING.",
          "Clean audio files, or a voice ready to clone in mCASTING."),
         "export.jpg", ("Exporter", "Export"))

d.add(title(("Exporter", "Export"), ("Deux façons de s'en servir", "Two ways to use it")) +
      cards([("WAV, AIFF ou FLAC", "Toutes les répliques ou une sélection. Le WAV copie les échantillons d'origine à l'octet près. Noms de fichiers au choix : numéro, décalage, texte.", "WAV, AIFF or FLAC", "All lines or a selection. WAV copies the original samples byte for byte. File names as you like: number, offset, text."),
             ("Envoyer à mCASTING", "Un extrait de 15 à 25 s d'un personnage, prêt à cloner, ou toutes les répliques d'un jeu dans une base où chercher.", "Send to mCASTING", "A 15 to 25 s clip of one character, ready to clone, or every line of a game in a searchable database.")]) +
      shot_side("voix", *("<p>La feuille « Voix à cloner » assemble l'extrait et reprend le texte des sous-titres.</p>",
                         "<p>The “Voice to clone” sheet builds the clip and takes the text from the subtitles.</p>"), width="56mm") +
      identity("mTALKIE fait partie du DESKTOP MAC TOOLKIT. Libre et gratuit, licence MIT. macOS 15 ou plus, Apple Silicon. Français, anglais, espagnol, italien.",
               "mTALKIE is part of the DESKTOP MAC TOOLKIT. Free and open source, MIT license. macOS 15 or later, Apple Silicon. English, French, Spanish, Italian."),
      ("Exporter", "Export"))
