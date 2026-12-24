# Génère index.html (FR) et en/index.html (EN) à partir d'un seul gabarit.
# Lancer : python build.py
import html, os

ROOT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "nicotissot5@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/nicolas-tissot33"
CV = "assets/CV_Nicolas_Tissot.pdf"

def drive_file(i): return f"https://drive.google.com/file/d/{i}/view"
def gdoc(i): return f"https://docs.google.com/document/d/{i}/preview"
def gsheet(i): return f"https://docs.google.com/spreadsheets/d/{i}/htmlview"

ICON_DL = '<svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M8 2v8M4.5 6.8 8 10.3l3.5-3.5M2.5 13.5h11"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="1.8" y="3.3" width="12.4" height="9.4"/><path d="m2 4 6 5 6-5"/></svg>'
ICON_EXT = '<svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M9.5 2.5h4v4M13.5 2.5 7 9M12 9.5v4H2.5V4h4"/></svg>'

# Blocs du schéma : clé, libellé FR, EN, « broches » (outils)
BLOCKS = [
    ("cdc",  "Cahier des charges",      "Requirements",           "analyse du besoin · contraintes · coût",        "needs analysis · constraints · cost"),
    ("sch",  "Schéma et simulation",    "Schematic & simulation", "KiCad · LTspice · choix des composants",        "KiCad · LTspice · part selection"),
    ("pcb",  "Routage PCB",             "PCB layout",             "KiCad · règles de fabrication · Gerber",        "KiCad · design rules · Gerber"),
    ("fab",  "Fabrication et soudage",  "Assembly & soldering",   "soudage CMS · station à air chaud",             "SMD soldering · hot-air rework"),
    ("prog", "Programmation embarquée", "Embedded firmware",      "C/C++ · GPIO · ADC · PWM · interruptions",      "C/C++ · GPIO · ADC · PWM · interrupts"),
    ("test", "Tests et mesures",        "Test & measurement",     "PicoScope · analyseur de spectre · LabJack U3", "PicoScope · spectrum analyser · LabJack U3"),
    ("doc",  "Documentation",           "Documentation",          "dossiers de conception, fabrication, vérification", "design, build and test reports"),
]
BLABEL = {k: (fr, en) for k, fr, en, *_ in BLOCKS}

# Projets (exemples d'application)
PROJECTS = [
    dict(id="amerigo", img="amerigo", w=744, h=618, blocks=["cdc", "sch", "pcb", "test"],
         title=("AMERIGO", "AMERIGO"),
         ctx=(("Alternance", "Cordouan Technologies, Pessac", "depuis sept. 2025"), ("Apprenticeship", "Cordouan Technologies, Pessac", "since Sept. 2025")),
         cap=("Granulomètre et zêtamètre AMERIGO", "AMERIGO particle size and zeta potential analyser"),
         desc=("Instrument de mesure scientifique qui caractérise des particules en suspension : leur taille par diffusion dynamique de la lumière (DLS) et leur stabilité par potentiel zêta. Il réunit plusieurs cartes électroniques reliées entre elles. Ma mission : simplifier cette architecture pour rendre l'appareil plus fiable et plus simple à fabriquer et à maintenir.",
               "A scientific instrument that characterises particles in suspension: their size by dynamic light scattering (DLS) and their stability by zeta potential. It combines several interconnected electronic boards. My task: simplify that architecture so the instrument is more reliable and easier to build and maintain."),
         spec=[(("Regroupement de fonctions", "Merge functions"), ("moins de cartes", "fewer boards")),
               (("Connexions entre cartes", "Board-to-board links"), ("réduites", "reduced")),
               (("Interface de communication", "Communication interface"), ("USB 3.0", "USB 3.0")),
               (("Avancement", "Status"), ("en cours", "in progress"))],
         docs=[]),
    dict(id="velo", img="velo-pearl-bike", w=1200, h=786, blocks=["cdc", "sch", "pcb", "prog", "test"],
         title=("Vélo à transmission 100 % électrique", "Chainless, fully electric bike drive"),
         ctx=(("Stage", "Pearl Bike, La Teste-de-Buch", "avr. – juin 2025"), ("Internship", "Pearl Bike, La Teste-de-Buch", "Apr. – June 2025")),
         cap=("Prototype de vélo sans chaîne", "Chainless bike prototype"),
         desc=("Un vélo sans chaîne : l'effort du cycliste est mesuré par des capteurs, puis transmis à la roue par un moteur électrique piloté par un microcontrôleur. J'ai conçu les schémas de recharge et d'éclairage, les PCB associés, intégré les capteurs de couple et de pédalage et programmé la gestion en temps réel en C++.",
               "A bike with no chain: sensors measure the rider's effort, and a microcontroller drives an electric motor that turns the wheel. I designed the charging and lighting schematics and their PCBs, integrated the torque and cadence sensors, and wrote the real-time control in C++."),
         spec=[(("Capteurs", "Sensors"), ("couple, pédalage", "torque, cadence")),
               (("Contrôle", "Control"), ("Arduino, C++", "Arduino, C++")),
               (("Énergie", "Power"), ("batterie, recharge par pédalage", "battery, pedal charging")),
               (("Éclairage", "Lighting"), ("avant et arrière", "front and rear"))],
         docs=[(("Rapport de stage", "Internship report"), drive_file("1zC7RPbkx-a9RN6AbrxPyRY96p-ttnPf_"))]),
    dict(id="radio", img="radiogoniometre", w=1200, h=484, blocks=["cdc", "sch", "fab", "test", "doc"],
         title=("Radiogoniomètre 144 MHz", "144 MHz radio direction finder"),
         ctx=(("Projet BUT GEII", "avec l'Association de Radiogoniométrie de Gironde", "9 semaines"), ("BUT GEII project", "with the Gironde radio direction finding club", "9 weeks")),
         cap=("Antenne directive tenue à une main", "Hand-held directional antenna"),
         desc=("Un appareil portable pour retrouver des balises radio cachées lors d'une « chasse au renard ». Antenne directive de type HB9CV, récepteur RTL-SDR et traitement du signal sous GNU Radio sur tablette. Le tout se tient à une main.",
               "A portable receiver for finding hidden radio beacons in a fox-hunt race. HB9CV-type directional antenna, RTL-SDR receiver and GNU Radio signal processing on a tablet, all held in one hand."),
         spec=[(("Fréquence", "Frequency"), ("144 MHz ± 2 MHz", "144 MHz ± 2 MHz")),
               (("Adaptation S11, 143 à 145 MHz", "S11 match, 143 to 145 MHz"), ("< −10 dB", "< −10 dB")),
               (("Rapport avant / arrière", "Front-to-back ratio"), ("≥ 3 dB", "≥ 3 dB")),
               (("Angle d'ouverture", "Beamwidth"), ("< 160°", "< 160°")),
               (("Masse totale", "Total mass"), ("< 1,4 kg", "< 1.4 kg")),
               (("Coût", "Cost"), ("< 50 € HT", "< €50 excl. VAT"))],
         docs=[(("Rapport", "Report"), drive_file("1XWLRDddFm82JKrGgngBHhvsSjNI4muie")),
               (("Cahier des charges", "Requirements"), gdoc("1dYxpYdale1bkAtIvWoX03aTuQ-V4YHf4-1h87_zHmvI")),
               (("Planning", "Schedule"), gsheet("1P89Mc-l0T_wfsEenXgBCI-F1YDfaNTLzUh5PU8rYG1o")),
               (("Conception", "Design"), gdoc("1x7MA1r0yxTHyuK34BU0ymJnyIWXEiXGZMkb-6MvzKgw")),
               (("Fabrication", "Build"), gdoc("1ymHpd6XvI16p2uZUZWMhetQQrbzFnu-FnA-7FiEH_qQ")),
               (("Vérification", "Verification"), gdoc("1d2-1XVYUfCLqslw7WGB6TVxYFa9FtFoSHTpmriif_C4"))]),
    dict(id="jeu", img="jeu-rapidite", w=1200, h=902, blocks=["cdc", "sch", "pcb", "fab", "prog", "test", "doc"],
         title=("Jeu de rapidité", "Reaction game module"),
         ctx=(("Projet BUT GEII", "carte conçue de A à Z", "80 h"), ("BUT GEII project", "board designed end to end", "80 h")),
         cap=("Module joueur : 4 boutons, 4 LED RGB, buzzer", "Player module: 4 buttons, 4 RGB LEDs, buzzer"),
         desc=("Un module de jeu de réflexes inspiré du jeu de la taupe : le joueur appuie au plus vite sur le bouton de la bonne couleur. La carte dialogue avec un ordinateur en USB, qui envoie les règles et récupère les temps et les erreurs.",
               "A reflex game module inspired by whack-a-mole: the player hits the button of the right colour as fast as possible. The board talks to a PC over USB, which sends the rules and collects times and errors."),
         spec=[(("Format de carte", "Board size"), ("80 × 80 mm", "80 × 80 mm")),
               (("Liaison USB", "USB link"), ("115 200 bauds", "115,200 baud")),
               (("Consommation, tout actif", "Current, all outputs on"), ("< 100 mA sur 5 V", "< 100 mA at 5 V")),
               (("Résolution du chronomètre", "Timer resolution"), ("1 ms", "1 ms")),
               (("Précision du chronomètre", "Timer accuracy"), ("< 0,1 %", "< 0.1%"))],
         docs=[(("Rapport", "Report"), drive_file("1w_8Qvuc2tpIRVuawKzmSK1UpcMvtEVSF")),
               (("Cahier des charges", "Requirements"), gdoc("1-1I7MOV4iFs3d4CKgwx-uiboD_XspmP0X30ITql8M0I")),
               (("Planning", "Schedule"), gsheet("100hz4JXfMss3wnrsZbn_PUeVHYSMUcGkeKRv2yGBuIs")),
               (("Conception", "Design"), gdoc("18TcUe4x7tvIYxrSaGOQ_tCucTLusuIvt8HeF048RaZ8")),
               (("Fabrication", "Build"), gdoc("1qErTT7D74PpIcfzOQ_gBrU8l2ZveOhyIR1dYNBMXtNI")),
               (("Vérification", "Verification"), gdoc("14rBxd2Rx-p-X48kAfzDrg-KhzAqGy_RC2k7JCEl_d7U"))]),
    dict(id="sumo", img="robot-sumo", w=1200, h=676, blocks=["cdc", "sch", "pcb", "fab", "prog", "test", "doc"],
         title=("Robot mini-sumo", "Mini-sumo robot"),
         ctx=(("Projet BUT GEII", "tournoi de combat robotique", "84 h"), ("BUT GEII project", "robot combat tournament", "84 h")),
         cap=("Robot autonome et son shield Arduino", "Autonomous robot and its Arduino shield"),
         desc=("Un robot autonome qui doit pousser son adversaire hors d'une arène circulaire. Il détecte l'autre robot, décide en temps réel et pilote ses moteurs par un pont en H. J'ai conçu un shield Arduino sur PCB FR4.",
               "An autonomous robot that must push its opponent out of a circular ring. It detects the other robot, decides in real time and drives its motors through an H-bridge. I designed an Arduino shield on an FR4 PCB."),
         spec=[(("Encombrement", "Footprint"), ("< 100 × 100 mm", "< 100 × 100 mm")),
               (("Masse", "Mass"), ("≤ 500 g", "≤ 500 g")),
               (("Détection de l'adversaire", "Opponent detection"), ("≥ 40 cm", "≥ 40 cm")),
               (("Autonomie, LiPo 2S", "Run time, 2S LiPo"), ("≥ 15 min", "≥ 15 min")),
               (("Coupure moteurs", "Motor cut-off"), ("sous 6,7 V", "below 6.7 V")),
               (("Coût", "Cost"), ("< 120 € HT", "< €120 excl. VAT"))],
         docs=[(("Rapport", "Report"), drive_file("1PVgq3Ck3dKUJlRzSJuVG5Dbg1AQsPO4w")),
               (("Cahier des charges", "Requirements"), gdoc("1Ew5rNWaMYQbkxsYPyu-tMxTrJYiZwBOblzzGD_dRDpU")),
               (("Planning", "Schedule"), gsheet("1NMqwa6pe1zJ0znBjSQ-x6UuI_C0Vk1-MngCx5wfRF8I")),
               (("Conception", "Design"), gdoc("1ZtGOfMbA-m0GfSv3ogLte-0DwVbPqRPn14ERV0zhczQ")),
               (("Fabrication", "Build"), gdoc("1EPgvTNo6oJTHV995hz6Kf0j-BfCy-BXh5bupjR40OaQ")),
               (("Vérification", "Verification"), gdoc("1LJ5zH5Qt5-JDRBqjd-_ZJVMrxQvs1WysS9sKQKaOjH4"))]),
    dict(id="kart", img="kart-helice", w=500, h=348, blocks=["cdc", "sch", "pcb", "fab", "prog", "test", "doc"],
         title=("Kart à hélice télécommandé", "Remote-controlled propeller kart"),
         ctx=(("Projet BUT GEII", "émetteur et récepteur infrarouges", "58 h"), ("BUT GEII project", "infrared transmitter and receiver", "58 h")),
         cap=("Kart propulsé par une hélice", "Propeller-driven kart"),
         desc=("Un kart d'intérieur poussé par une hélice et piloté par une télécommande infrarouge (vitesse, direction, klaxon). Le récepteur décode les trames, commande le moteur brushless et le servomoteur, et coupe le moteur si le signal est perdu.",
               "An indoor kart pushed by a propeller and driven by an infrared remote (speed, steering, horn). The receiver decodes the frames, drives the brushless motor and the steering servo, and cuts the motor if the signal is lost."),
         spec=[(("Protocole", "Protocol"), ("infrarouge NEC", "infrared NEC")),
               (("Codage", "Encoding"), ("3 bits puissance, 5 bits direction", "3-bit power, 5-bit steering")),
               (("Direction", "Steering"), ("servomoteur ± 30°", "servo ± 30°")),
               (("Longueur", "Length"), ("< 500 mm", "< 500 mm")),
               (("Coût", "Cost"), ("< 160 € TTC", "< €160 incl. VAT"))],
         docs=[(("Rapport", "Report"), drive_file("1b3Uu3-0FVlPMNcHt7TsgDeD0-yrxpT_8")),
               (("Cahier des charges", "Requirements"), gdoc("1S9Hp5GHjSgujCbEVEWTgHd5KXQ-tg8rf0xF3PaOWENA")),
               (("Conception", "Design"), gdoc("14X0TiuwXcN1uyj0T0DIZb_8C3gcMhiuz5XUAcHAIGNk")),
               (("Fabrication", "Build"), gdoc("1a0hZYFgzjyyM18VEvOHRIqUzHTL1bQeakn_-NPBcaHo")),
               (("Vérification", "Verification"), gdoc("1A3wYNdub_PE5HiqFKTuO4ZwXXmGDQK4STv4ZnZ5R868"))]),
    dict(id="ripair", img="ripair-logo", w=511, h=154, blocks=["fab", "test"],
         title=("RIPAIR, réparation électronique", "RIPAIR, electronics repair"),
         ctx=(("Projet personnel", "avec un ami de la formation GEII", "en cours"), ("Personal project", "with a friend from the GEII course", "ongoing")),
         cap=("Logo RIPAIR", "RIPAIR logo"),
         desc=("Réparer plutôt que racheter : smartphones, consoles, manettes et autres appareils du quotidien. Nous avons investi dans un poste de soudure et une station à air chaud, réalisé une dizaine de réparations et développé un site web avec une base de données pour gérer les pièces et les demandes.",
               "Repair instead of replace: smartphones, game consoles, controllers and other everyday devices. We invested in a soldering station and a hot-air station, completed about ten repairs and built a website with a database to manage parts and repair requests."),
         spec=[(("Réparations réalisées", "Repairs completed"), ("une dizaine", "about ten")),
               (("Équipement", "Equipment"), ("fer à souder, air chaud", "soldering iron, hot air")),
               (("Outil web", "Web tool"), ("site et base de données", "website and database"))],
         docs=[]),
]

T = {
 "lang": ("fr", "en"),
 "title": ("Nicolas Tissot · Élève-ingénieur systèmes électroniques embarqués", "Nicolas Tissot · Embedded electronic systems engineering student"),
 "metadesc": ("Portfolio de Nicolas Tissot, élève-ingénieur en systèmes électroniques embarqués (ISTP, Mines Saint-Étienne), en alternance chez Cordouan Technologies : conception de cartes, du schéma KiCad à la validation.",
              "Portfolio of Nicolas Tissot, embedded electronic systems engineering student (ISTP, Mines Saint-Étienne), apprentice at Cordouan Technologies: circuit board design from KiCad schematic to validation."),
 "skip": ("Aller au contenu", "Skip to content"),
 "rev": ("Fiche rév. 12/2026", "Sheet rev. 12/2026"),
 "subtitle": ("Élève-ingénieur Systèmes Électroniques Embarqués : je conçois des cartes électroniques, du cahier des charges à la carte testée et documentée.",
              "Embedded electronic systems engineering student: I design circuit boards, from the requirements to a tested, documented board."),
 "nav": (["Description", "Applications", "Parcours", "Compétences", "Contact"], ["Overview", "Applications", "Experience", "Skills", "Contact"]),
 "cvbtn": ("Télécharger le CV", "Download CV (French)"),
 "mailbtn": ("Écrire un e-mail", "Send an email"),
 "s1": ("Description", "Overview"),
 "fig1": ("Fig. 1 · Pessac", "Fig. 1 · Pessac, FR"),
 "alt_portrait": ("Portrait de Nicolas Tissot", "Portrait of Nicolas Tissot"),
 "lede": ("Élève-ingénieur à l'ISTP (Mines Saint-Étienne), en alternance au bureau d'études de Cordouan Technologies, à Pessac. J'y conçois et fais évoluer les cartes électroniques d'instruments de mesure scientifique. Avant cela : un BUT GEII parcours Électronique et Systèmes Embarqués, six projets de prototypes et un stage chez Pearl Bike.",
          "Engineering student at ISTP (Mines Saint-Étienne), working as an apprentice in the design office of Cordouan Technologies in Pessac, France. There I design and improve the circuit boards of scientific measuring instruments. Before that: a BUT GEII degree in electronics and embedded systems, six prototype projects and an internship at Pearl Bike."),
 "feat_h": ("Caractéristiques", "Features"),
 "features": ([
    "<strong>Conception de cartes sous KiCad</strong> : schéma, routage, fichiers de fabrication",
    "<strong>Électronique analogique</strong> : filtrage, capteurs, alimentations DC/DC et régulateurs",
    "<strong>Programmation embarquée</strong> en C/C++ (Arduino) : GPIO, ADC/DAC, PWM, interruptions",
    "<strong>Mesure et validation</strong> : PicoScope, analyseur de spectre, LabJack U3",
    "<strong>Liaisons</strong> USB, I2C et série ; <strong>soudage CMS</strong>",
    "<strong>Anglais B2</strong> (Linguaskill)"],
   [
    "<strong>Circuit board design in KiCad</strong>: schematic, layout, manufacturing files",
    "<strong>Analog electronics</strong>: filtering, sensors, DC/DC converters and regulators",
    "<strong>Embedded programming</strong> in C/C++ (Arduino): GPIO, ADC/DAC, PWM, interrupts",
    "<strong>Measurement and validation</strong>: PicoScope, spectrum analyser, LabJack U3",
    "<strong>Interfaces</strong>: USB, I2C, serial; <strong>SMD soldering</strong>",
    "<strong>English B2</strong> (Linguaskill)"]),
 "apps_h": ("Applications", "Applications"),
 "apps": (["Instruments de mesure scientifique", "Capteurs et acquisition", "Prototypes embarqués", "Réparation électronique"],
          ["Scientific instruments", "Sensors and data acquisition", "Embedded prototypes", "Electronics repair"]),
 "s3": ("Schéma bloc", "Block diagram"),
 "s3note": ("Ma chaîne de travail sur une carte. Choisis un bloc pour voir les projets qui le démontrent.",
            "How I take a board from idea to proof. Pick a block to see the projects that show it."),
 "shown_empty": ("Aucun bloc choisi.", "No block selected."),
 "shown_lbl": ("Démontré dans :", "Shown in:"),
 "s4": ("Exemples d'application", "Application examples"),
 "s4small": ("7 projets", "7 projects"),
 "spec_cap": ("Caractéristiques principales", "Key characteristics"),
 "spec_p": ("Paramètre", "Parameter"),
 "spec_v": ("Valeur visée", "Target"),
 "spec_v_pro": ("Valeur", "Value"),
 "docs": ("Documents du projet :", "Project documents (French):"),
 "fig": ("Fig.", "Fig."),
 "blocks_lbl": ("Blocs :", "Blocks:"),
 "s5": ("Historique des révisions", "Revision history"),
 "rev_h": (("Période", "Étape"), ("Period", "Step")),
 "revs": ([
    ("2026 – en cours", "Cycle ingénieur Systèmes Électroniques Embarqués", "ISTP, Mines Saint-Étienne · en alternance"),
    ("sept. 2025 – auj.", "Alternance au bureau d'études, Cordouan Technologies", "Pessac · conception et amélioration de cartes pour instruments de mesure scientifique, routage PCB, tests en environnement industriel"),
    ("avr. – juin 2025", "Stage en électronique embarquée, Pearl Bike", "La Teste-de-Buch · prototype de vélo à transmission électrique"),
    ("2023 – 2026", "BUT GEII, parcours Électronique et Systèmes Embarqués", "projets : jeu de rapidité, radiogoniomètre, robot mini-sumo, kart à hélice, maquette de Rafale, main robotisée"),
    ("2023", "Baccalauréat général, mention Bien", "spécialités mathématiques et physique-chimie · Lycée Pape Clément, Pessac")],
   [
    ("2026 – now", "Engineering degree, Embedded Electronic Systems", "ISTP, Mines Saint-Étienne · work-study"),
    ("Sept. 2025 – now", "Apprentice, design office, Cordouan Technologies", "Pessac · designing and improving boards for scientific instruments, PCB layout, testing in an industrial setting"),
    ("Apr. – June 2025", "Embedded electronics intern, Pearl Bike", "La Teste-de-Buch · electric-drive bike prototype"),
    ("2023 – 2026", "BUT GEII (3-year technology degree), electronics and embedded systems", "projects: reaction game, direction finder, mini-sumo robot, propeller kart, Rafale model, robotic hand"),
    ("2023", "French baccalauréat, with honours (mention Bien)", "maths and physics-chemistry · Lycée Pape Clément, Pessac")]),
 "other": ("Autres expériences : technicien cycle chez Decathlon (été 2025), magasinier chez Intermarché (été 2023), bénévole chez The SeaCleaners (2022), ateliers de sensibilisation au milieu marin pour enfants.",
           "Other experience: bike technician at Decathlon (summer 2025), warehouse worker at Intermarché (summer 2023), volunteer at The SeaCleaners (2022), running ocean-awareness workshops for children."),
 "s6": ("Conditions de fonctionnement", "Operating conditions"),
 "tools_cap": ("Outils", "Tools"),
 "tools": ([("Conception", "KiCad, LTspice, Onshape"), ("Mesure", "PicoScope, multimètre, analyseur de spectre, LabJack U3"), ("Radio", "RTL-SDR, GNU Radio"), ("Code", "C/C++, Arduino")],
           [("Design", "KiCad, LTspice, Onshape"), ("Measurement", "PicoScope, multimeter, spectrum analyser, LabJack U3"), ("Radio", "RTL-SDR, GNU Radio"), ("Code", "C/C++, Arduino")]),
 "work_cap": ("Méthode", "Method"),
 "work": ([("Cycle", "cycle en V : conception, fabrication, vérification"), ("Livrables", "cahier des charges, planning, dossiers, rapport"), ("Environnement", "PME d'instrumentation scientifique, bureau d'études"), ("Langues", "français, anglais B2")],
          [("Process", "V-model: design, build, verification"), ("Deliverables", "requirements, schedule, reports"), ("Setting", "scientific instrument SME, design office"), ("Languages", "French, English B2")]),
 "s7": ("Hors spécifications", "Outside the spec"),
 "run_h": ("Course à pied", "Running"),
 "run_p": ("Depuis l'âge de 10 ans, surtout en autonomie. Plus de huit courses, dont le semi-marathon de Bordeaux 2024, les 15 km du Bourgailh 2023 et Octobre Rose 2025.",
           "Since I was 10, mostly on my own. More than eight races, including the Bordeaux half marathon 2024, the 15 km du Bourgailh 2023 and Octobre Rose 2025."),
 "run_alt": ("Nicolas lors d'une course sur route", "Nicolas during a road race"),
 "manga_h": ("Mangas", "Manga"),
 "manga_p": ("Une collection de 178 mangas, du shōnen au seinen : Akira, Kingdom, L'Attaque des Titans, One Punch Man.",
             "A collection of 178 volumes, from shōnen to seinen: Akira, Kingdom, Attack on Titan, One Punch Man."),
 "manga_alt": ("Étagère de mangas", "Manga shelf"),
 "s8": ("Informations de commande", "Ordering information"),
 "order_cap": ("Me contacter", "Get in touch"),
 "o_mail": ("E-mail", "Email"),
 "o_li": ("LinkedIn", "LinkedIn"),
 "o_cv": ("CV", "CV"),
 "o_cv_v": ("PDF, 1 page", "PDF, 1 page, French"),
 "o_loc": ("Localisation", "Location"),
 "o_loc_v": ("Pessac (Gironde), France", "Pessac, near Bordeaux, France"),
 "foot_l": ("Nicolas Tissot · Fiche NT-SEE · Rév. 12/2026", "Nicolas Tissot · Sheet NT-SEE · Rev. 12/2026"),
 "foot_r": ("Photo AMERIGO : Cordouan Technologies", "AMERIGO photo: Cordouan Technologies"),
}

def e(s): return html.escape(s, quote=True)

def page(L):
    i = 0 if L == "fr" else 1
    t = lambda k: T[k][i]
    pre = "" if i == 0 else "../"
    nav_ids = ["description", "applications", "parcours", "competences", "contact"]
    out = []
    w = out.append
    w(f'''<!doctype html>
<html lang="{t("lang")}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t("title"))}</title>
<meta name="description" content="{e(t("metadesc"))}">
<meta name="theme-color" content="#c8102e">
<link rel="alternate" hreflang="fr" href="https://nicotissot5-byte.github.io/">
<link rel="alternate" hreflang="en" href="https://nicotissot5-byte.github.io/en/">
<meta property="og:type" content="profile">
<meta property="og:title" content="{e(t("title"))}">
<meta property="og:description" content="{e(t("metadesc"))}">
<meta property="og:image" content="https://nicotissot5-byte.github.io/assets/img/portrait-640.webp">
<meta property="og:url" content="https://nicotissot5-byte.github.io/{"" if i == 0 else "en/"}">
<link rel="canonical" href="https://nicotissot5-byte.github.io/{"" if i == 0 else "en/"}">
<link rel="icon" href="{pre}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{pre}assets/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/site.css">
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
<a class="skip" href="#main">{e(t("skip"))}</a>
<header class="masthead">
  <div class="wrap">
    <h1 class="name">Nicolas Tissot</h1>
    <div class="ref">
      <span class="code">NT-SEE-2026</span>
      <span class="rev">{e(t("rev"))}</span>
      <nav class="lang" aria-label="Langue / Language">{'<span aria-current="true">FR</span><a href="en/" hreflang="en" lang="en">EN</a>' if i == 0 else '<a href="../" hreflang="fr" lang="fr">FR</a><span aria-current="true">EN</span>'}</nav>
    </div>
  </div>
</header>
<div class="subtitle"><div class="wrap"><p>{e(t("subtitle"))}</p></div></div>
<nav class="toc" aria-label="Sections">
  <div class="wrap">''')
    nums = ["1", "4", "5", "6", "8"]
    for n, label, nid in zip(nums, t("nav"), nav_ids):
        w(f'    <a href="#{nid}"><b>{n}</b>{e(label)}</a>')
    w(f'''    <a class="btn btn-primary cv" href="{pre}{CV}" download>{ICON_DL}{e(t("cvbtn"))}</a>
  </div>
</nav>
<main id="main">
<div class="wrap front" id="description">
  <section aria-labelledby="h-desc">
    <h2 class="h2" id="h-desc"><b>1</b>{e(t("s1"))}</h2>
    <div class="lede">
      <figure class="portrait"><img src="{pre}assets/img/portrait-640.webp" width="640" height="759" alt="{e(t("alt_portrait"))}" fetchpriority="high"><figcaption>{e(t("fig1"))}</figcaption></figure>
      <p>{e(t("lede"))}</p>
    </div>
    <h3 class="h2" style="font-size:.95rem"><b>1.1</b>{e(t("feat_h"))}</h3>
    <ul class="features">''')
    for f in t("features"):
        w(f"      <li>{f}</li>")
    w(f'''    </ul>
    <h3 class="h2" style="font-size:.95rem;margin-top:1.4rem"><b>2</b>{e(t("apps_h"))}</h3>
    <ul class="apps">''')
    for a in t("apps"):
        w(f"      <li>{e(a)}</li>")
    w(f'''    </ul>
    <div class="actions">
      <a class="btn btn-primary" href="{pre}{CV}" download>{ICON_DL}{e(t("cvbtn"))}</a>
      <a class="btn btn-ghost" href="mailto:{EMAIL}">{ICON_MAIL}{e(t("mailbtn"))}</a>
    </div>
  </section>
  <section aria-labelledby="h-diag">
    <h2 class="h2" id="h-diag"><b>3</b>{e(t("s3"))}</h2>
    <div class="diagram">
      <p class="note">{e(t("s3note"))}</p>
      <ol class="chain pre">''')
    for n, (k, fr, en, pfr, pen) in enumerate(BLOCKS):
        label = fr if i == 0 else en
        pins = pfr if i == 0 else pen
        w(f'        <li style="--d:{0.08*n:.2f}s"><button type="button" class="blk" data-k="{k}" aria-pressed="false" aria-controls="shown">{e(label)}</button><span class="pins">{e(pins)}</span></li>')
    w(f'''      </ol>
      <div class="shown" id="shown" aria-live="polite" data-empty="{e(t("shown_empty"))}" data-label="{e(t("shown_lbl"))}"><p>{e(t("shown_empty"))}</p></div>
    </div>
  </section>
</div>

<section class="sec wrap" id="applications" aria-labelledby="h-apps">
  <h2 class="h2" id="h-apps"><b>4</b>{e(t("s4"))}<small>{e(t("s4small"))}</small></h2>''')
    for n, p in enumerate(PROJECTS, start=2):
        title = p["title"][i]
        ctx = p["ctx"][i]
        blk = " ".join(p["blocks"])
        src640 = f'{pre}assets/img/{p["img"]}-640.webp'
        src1200 = f'{pre}assets/img/{p["img"]}-1200.webp'
        srcset = f'{src640} 640w, {src1200} {min(p["w"],1200)}w' if p["w"] > 640 else f'{src640} {p["w"]}w'
        ww, hh = (min(p["w"], 1200), round(p["h"] * min(p["w"], 1200) / p["w"]))
        professional = p["id"] in ("amerigo", "velo", "ripair")
        w(f'''  <article class="app" id="{p["id"]}" data-blocks="{blk}" aria-labelledby="t-{p["id"]}">
    <figure class="fig">
      <div class="frame"><img src="{src1200 if p["w"] <= 640 else src640}" srcset="{srcset}" sizes="(max-width:960px) 92vw, 38vw" width="{ww}" height="{hh}" alt="{e(p["cap"][i])}" loading="lazy" decoding="async"></div>
      <figcaption><b>{t("fig")} {n}</b>{e(p["cap"][i])}</figcaption>
    </figure>
    <div>
      <h3 id="t-{p["id"]}">{e(title)}</h3>
      <p class="ctx"><b>{e(ctx[0])}</b> · {e(ctx[1])} · {e(ctx[2])}</p>
      <p class="desc">{e(p["desc"][i])}</p>
      <table class="spec">
        <caption>{e(t("spec_cap"))}</caption>
        <thead><tr><th scope="col">{e(t("spec_p"))}</th><th scope="col">{e(t("spec_v_pro") if professional else t("spec_v"))}</th></tr></thead>
        <tbody>''')
        for (pk, pv) in p["spec"]:
            w(f'          <tr><th scope="row">{e(pk[i])}</th><td class="v">{e(pv[i])}</td></tr>')
        w("        </tbody>\n      </table>")
        if p["docs"]:
            w(f'      <p class="docs"><span>{e(t("docs"))}</span>')
            for (dl, url) in p["docs"]:
                w(f'        <a href="{url}" target="_blank" rel="noopener">{e(dl[i])}{ICON_EXT}</a>')
            w("      </p>")
        w(f'      <ul class="blocks-used" aria-label="{e(t("blocks_lbl"))}">' + "".join(f"<li>{e(BLABEL[k][i])}</li>" for k in p["blocks"]) + "</ul>")
        w("    </div>\n  </article>")
    w(f'''</section>

<section class="sec wrap" id="parcours" aria-labelledby="h-rev">
  <h2 class="h2" id="h-rev"><b>5</b>{e(t("s5"))}</h2>
  <table class="revs">
    <thead><tr><th scope="col">{e(t("rev_h")[0])}</th><th scope="col">{e(t("rev_h")[1])}</th></tr></thead>
    <tbody>''')
    for d, h, s in t("revs"):
        w(f"      <tr><td>{e(d)}</td><td><strong>{e(h)}</strong><span>{e(s)}</span></td></tr>")
    w(f'''    </tbody>
  </table>
  <p class="other">{e(t("other"))}</p>
</section>

<section class="sec wrap" id="competences" aria-labelledby="h-op">
  <h2 class="h2" id="h-op"><b>6</b>{e(t("s6"))}</h2>
  <div class="grid2">''')
    for cap, rows in ((t("tools_cap"), t("tools")), (t("work_cap"), t("work"))):
        w(f'    <table class="spec"><caption>{e(cap)}</caption><tbody>')
        for a, b in rows:
            w(f'      <tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>')
        w("    </tbody></table>")
    w(f'''  </div>
</section>

<section class="sec wrap" aria-labelledby="h-extra">
  <h2 class="h2" id="h-extra"><b>7</b>{e(t("s7"))}</h2>
  <div class="extra">
    <article>
      <figure class="fig"><div class="frame"><img src="{pre}assets/img/semi-bordeaux-640.webp" width="640" height="480" alt="{e(t("run_alt"))}" loading="lazy" decoding="async"></div></figure>
      <div><h3>{e(t("run_h"))}</h3><p>{e(t("run_p"))}</p></div>
    </article>
    <article>
      <figure class="fig"><div class="frame"><img src="{pre}assets/img/mangas-etagere-640.webp" width="640" height="480" alt="{e(t("manga_alt"))}" loading="lazy" decoding="async"></div></figure>
      <div><h3>{e(t("manga_h"))}</h3><p>{e(t("manga_p"))}</p></div>
    </article>
  </div>
</section>

<section class="sec wrap" id="contact" aria-labelledby="h-order">
  <h2 class="h2" id="h-order"><b>8</b>{e(t("s8"))}</h2>
  <div class="order">
    <table class="spec">
      <caption>{e(t("order_cap"))}</caption>
      <tbody>
        <tr><th scope="row">{e(t("o_mail"))}</th><td><a href="mailto:{EMAIL}">{EMAIL}</a></td></tr>
        <tr><th scope="row">{e(t("o_li"))}</th><td><a href="{LINKEDIN}" target="_blank" rel="noopener">linkedin.com/in/nicolas-tissot33</a></td></tr>
        <tr><th scope="row">{e(t("o_cv"))}</th><td><a href="{pre}{CV}" download>{e(t("o_cv_v"))}</a></td></tr>
        <tr><th scope="row">{e(t("o_loc"))}</th><td>{e(t("o_loc_v"))}</td></tr>
      </tbody>
    </table>
    <div class="actions" style="margin:0">
      <a class="btn btn-primary" href="mailto:{EMAIL}">{ICON_MAIL}{e(t("mailbtn"))}</a>
      <a class="btn btn-ghost" href="{pre}{CV}" download>{ICON_DL}{e(t("cvbtn"))}</a>
    </div>
  </div>
</section>
</main>
<footer class="foot"><div class="wrap"><span>{e(t("foot_l"))}</span><span>{e(t("foot_r"))}</span></div></footer>
<script src="{pre}assets/site.js" defer></script>
</body>
</html>
''')
    return "\n".join(out)

for L, path in (("fr", "index.html"), ("en", os.path.join("en", "index.html"))):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(page(L))
    print("écrit", path)
