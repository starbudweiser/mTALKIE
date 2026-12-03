// mTALKIE — mode démo pour les captures des docs (version de développement seulement) : jeu inventé, voix de synthèse,
// aucune donnée réelle. Fenêtres transparentes et derrière les autres : rien ne passe devant le travail en cours.
//   "mTALKIE dev.app/Contents/MacOS/mTALKIE" -AppleLanguages '(fr)' -demoShot liste -demoOut /chemin/liste-fr.png
// Vues : vide, liste, filtre, export, voix, lignes, reglages, apropos.
import AppKit
import SwiftUI

@MainActor
enum Demo {
    static let active = Bundle.main.bundleIdentifier?.hasSuffix(".dev") == true && UserDefaults.standard.string(forKey: "demoShot") != nil
    private static var shot: String { UserDefaults.standard.string(forKey: "demoShot") ?? "" }
    private static var out: URL { URL(fileURLWithPath: UserDefaults.standard.string(forKey: "demoOut") ?? NSTemporaryDirectory() + "mtalkie-demo.png") }
    private static var fr: Bool { Loc.lang == "fr" }
    private static var home: URL { URL(fileURLWithPath: NSHomeDirectory()) }
    private static var game: String { fr ? "Le Phare de Brumeval" : "The Brumeval Lighthouse" }

    /// Fenêtre posée sans se montrer : transparente, derrière les autres.
    static func hide(_ w: NSWindow) { w.alphaValue = 0; w.orderBack(nil) }

    /// Avant l'interface : quelques fichiers récents inventés pour l'écran d'accueil.
    static func prepare() {
        let games = fr ? ["Le Phare de Brumeval", "La Malle du capitaine Gorgonzola", "Pique-nique sur Phobos"]
                       : ["The Brumeval Lighthouse", "Captain Gorgonzola's Trunk", "Picnic on Phobos"]
        let files = ["MONSTER.SOU", "MONSTER.SO3", "MONSTER.SOG"]
        let list = zip(games, files).map { home.appendingPathComponent("Jeux/\($0)/\($1)").path }
        UserDefaults.standard.set(shot == "vide" ? list.joined(separator: "\n") : "", forKey: "recents")
        UserDefaults.standard.set(true, forKey: "subfolder")
    }

    static func run() {
        Task { @MainActor in
            if shot != "vide" { await loadGame() }
            switch shot {
            case "liste": Store.shared.selection = [3, 4, 5]
            case "filtre": Store.shared.filter = fr ? "phare" : "lighthouse"; Store.shared.selection = [2]
            case "export":
                Store.shared.export(selectionOnly: false)
                while Store.shared.exportReport == nil { try? await Task.sleep(for: .milliseconds(200)) }
            case "voix": Store.shared.selection = [1, 3, 5, 7, 9, 11, 19]
            case "lignes": Store.shared.selection = []
            case "reglages": Main.delegate.showSettings()
            case "apropos": About.show()
            default: break
            }
            try? await Task.sleep(for: .seconds(2.5))
            switch shot {
            case "export": render(ExportSheet())
            case "voix": render(CastVoiceSheet())
            case "lignes": render(CastLinesSheet())
            case "reglages", "apropos":
                NSApp.windows.forEach { $0.makeFirstResponder(nil) }
                capture(NSApp.windows.last { $0.title != "mTALKIE" && $0.isVisible && $0.styleMask.contains(.titled) })
            default: capture(NSApp.windows.first { $0.title == "mTALKIE" })
            }
            exit(0)
        }
    }

    /// Fenêtre entière (boutons compris), au double de sa taille.
    private static func capture(_ window: NSWindow?) {
        guard let view = window?.contentView?.superview else { return }
        write(view)
    }

    /// Feuille (export, mCASTING) rendue seule dans une fenêtre invisible.
    private static func render<V: View>(_ v: V) {
        let host = NSHostingView(rootView: v.environment(\.colorScheme, .dark))
        host.frame.size = host.fittingSize
        let w = NSWindow(contentRect: host.frame, styleMask: [.borderless], backing: .buffered, defer: false)
        w.contentView = host
        w.appearance = NSAppearance(named: .darkAqua)
        hide(w)
        host.layoutSubtreeIfNeeded()
        write(host)
    }

    private static func write(_ view: NSView) {
        guard let image = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: Int(view.bounds.width) * 2, pixelsHigh: Int(view.bounds.height) * 2,
                                           bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB,
                                           bytesPerRow: 0, bitsPerPixel: 0) else { return }
        image.size = view.bounds.size
        view.cacheDisplay(in: view.bounds, to: image)
        try? image.representation(using: .png, properties: [:])?.write(to: out)
    }

    // MARK: Jeu inventé

    private static func loadGame() async {
        let dir = home.appendingPathComponent("Jeux/\(game)")
        try? FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
        let music = home.appendingPathComponent(fr ? "Musique" : "Music")
        try? FileManager.default.createDirectory(at: music, withIntermediateDirectories: true)
        Store.shared.exportFolder = music.path
        let url = dir.appendingPathComponent("MONSTER.SOU")
        let lines = fr ? linesFR : linesEN
        let (data, offsets) = makeSou(lines)
        try? data.write(to: url)
        Store.shared.open(url)
        while Store.shared.bank == nil { try? await Task.sleep(for: .milliseconds(100)) }
        var t: [Int: String] = [:]
        for (o, s) in zip(offsets, lines) { t[o] = s }
        Store.shared.setDemoTexts(ScriptTexts(url: dir.appendingPathComponent("PHARE.001"), texts: t, language: Loc.lang))
    }

    /// .SOU : en-tête, puis pour chaque réplique un bloc VCTL et un fichier VOC 8 bits à 11 111 Hz.
    private static func makeSou(_ lines: [String]) -> (Data, [Int]) {
        func be32(_ v: Int) -> [UInt8] { [UInt8(v >> 24 & 255), UInt8(v >> 16 & 255), UInt8(v >> 8 & 255), UInt8(v & 255)] }
        func le(_ v: Int, _ n: Int) -> [UInt8] { (0 ..< n).map { UInt8(v >> (8 * $0) & 255) } }
        var sou = Array("SOU ".utf8) + [0, 0, 0, 0]
        var offsets: [Int] = []
        var rng = Rng(seed: 7)
        for (i, text) in lines.enumerated() {
            let samples = voice(text, rate: 11_111, f0: [118.0, 196, 142, 230, 104][i % 5], rng: &rng)
            let tags = (0 ..< 4).flatMap { be32($0 * 9)[2...] }
            offsets.append(sou.count)
            sou += Array("VCTL".utf8) + be32(8 + tags.count) + tags
            sou += Array("Creative Voice File\u{1a}".utf8) + le(26, 2) + le(0x010A, 2) + le(0x1129, 2)
            sou += [1] + le(samples.count + 2, 3) + [166, 0] + samples + [0]
        }
        return (Data(sou), offsets)
    }

    /// Voix de synthèse : une syllabe par groupe de lettres, enveloppe douce, silence entre les mots.
    private static func voice(_ text: String, rate: Double, f0: Double, rng: inout Rng) -> [UInt8] {
        var out: [UInt8] = Array(repeating: 128, count: Int(rate * 0.08))
        var phase = 0.0
        for word in text.split(separator: " ") {
            let syllables = max(1, word.count / 3)
            for _ in 0 ..< syllables {
                let n = Int(rate * (0.11 + rng.next() * 0.09)), amp = 0.35 + rng.next() * 0.6
                let pitch = f0 * (0.9 + rng.next() * 0.25)
                for k in 0 ..< n {
                    let env = pow(sin(.pi * Double(k) / Double(n)), 2)
                    phase += 2 * .pi * pitch / rate
                    let s = sin(phase) + 0.5 * sin(2 * phase) + 0.25 * sin(3 * phase) + 0.15 * (rng.next() - 0.5)
                    out.append(UInt8(clamping: Int(128 + 62 * amp * env * s)))
                }
            }
            out += Array(repeating: 128, count: Int(rate * (0.04 + rng.next() * 0.08)))
        }
        return out + Array(repeating: 128, count: Int(rate * 0.12))
    }

    private struct Rng {
        var state: UInt64
        init(seed: UInt64) { state = seed }
        mutating func next() -> Double { state = state &* 6364136223846793005 &+ 1442695040888963407; return Double(state >> 11) / Double(1 << 53) }
    }

    private static let linesFR = [
        "Bonsoir. Le phare est fermé depuis que la lampe a pris la mer.",
        "Pris la mer ? Une lampe ne nage pas.",
        "Celle-ci, si. Elle avait le mal du large.",
        "Je cherche le gardien du phare.",
        "C'est moi. Enfin, c'était moi avant la tempête.",
        "Qu'est-ce qui a changé ?",
        "J'ai perdu ma casquette. Sans elle, personne ne m'écoute.",
        "Et si je vous la rapportais ?",
        "Alors je vous dirais où dort la lampe.",
        "Une mouette m'a volé un sandwich. Ça compte comme indice ?",
        "Tout compte, à Brumeval.",
        "La clé du grenier est sous le paillasson. Comme toujours.",
        "Je n'ai jamais vu de paillasson aussi suspect.",
        "Ne touchez pas au cormoran empaillé. Il mord encore.",
        "Il y a une échelle, mais elle a le vertige.",
        "Je pourrais peut-être l'encourager.",
        "Allez, petite échelle. Un barreau après l'autre.",
        "La marée monte dans dix minutes. Dépêchez-vous.",
        "Ma grand-mère disait : un phare sans lumière, c'est une tour qui boude.",
        "Voilà votre casquette. Un peu salée, mais entière.",
        "Ma casquette ! Je me sens de nouveau écouté.",
        "La lampe dort dans la crique, sous le vieux canot.",
        "Prenez la lanterne. Elle connaît le chemin.",
        "Je ne parle pas aux lanternes. Pas avant le café.",
        "Le canot est retourné. Quelque chose ronfle dessous.",
        "Réveille-toi, la lampe. Le port t'attend.",
        "Encore cinq minutes. Il fait si doux dans l'eau.",
        "Les bateaux se perdent sans toi.",
        "Bon, d'accord. Mais je veux une ampoule neuve.",
        "Le phare de Brumeval brille de nouveau. Merci, voyageur.",
    ]

    private static let linesEN = [
        "Good evening. The lighthouse has been closed since the lamp ran off to sea.",
        "Ran off to sea? Lamps can't swim.",
        "This one can. It had a terrible case of wanderlust.",
        "I'm looking for the lighthouse keeper.",
        "That's me. Well, it was me before the storm.",
        "What changed?",
        "I lost my cap. Without it, nobody listens to me.",
        "What if I brought it back to you?",
        "Then I'd tell you where the lamp is sleeping.",
        "A seagull stole my sandwich. Does that count as a clue?",
        "Everything counts in Brumeval.",
        "The attic key is under the doormat. As always.",
        "I have never seen such a suspicious doormat.",
        "Don't touch the stuffed cormorant. It still bites.",
        "There's a ladder, but it's afraid of heights.",
        "Maybe I could cheer it on.",
        "Come on, little ladder. One rung at a time.",
        "The tide comes in ten minutes. Hurry up.",
        "My grandma used to say a dark lighthouse is just a sulking tower.",
        "Here's your cap. A bit salty, but in one piece.",
        "My cap! I feel listened to again.",
        "The lamp is sleeping in the cove, under the old rowboat.",
        "Take the lantern. It knows the way.",
        "I don't talk to lanterns. Not before coffee.",
        "The rowboat is upside down. Something is snoring under it.",
        "Wake up, lamp. The harbour is waiting for you.",
        "Five more minutes. The water is so warm.",
        "The boats get lost without you.",
        "Fine. But I want a new bulb.",
        "The Brumeval lighthouse shines again. Thank you, traveller.",
    ]
}
