# Génère la maquette : python build.py
import os
from urllib.parse import quote
R=os.path.dirname(os.path.abspath(__file__))
SITE='https://nicotissot5-byte.github.io/'
MAIL='nicotissot5@gmail.com'; LI='https://www.linkedin.com/in/nicolas-tissot33'
live=lambda p:SITE+quote(p)
def ic(d):return f'<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
DL=ic('M8 2v8M4.5 6.8 8 10.3l3.5-3.5M2.5 13.5h11'); EXT=ic('M9.5 2.5h4v4M13.5 2.5 7 9M12 9.5v4H2.5V4h4')

def page(titre,desc,corps,pre,accueil):
    return f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title><meta name="description" content="{desc}"><meta property="og:type" content="website"><meta property="og:title" content="{titre}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{SITE}assets/img/portrait-640.webp"><meta name="theme-color" content="#00113f">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%2300113f'/%3E%3Cpath d='M9 23V9l14 14V9' fill='none' stroke='%238ec5ff' stroke-width='3.5'/%3E%3C/svg%3E">
<link rel="preload" href="{pre}assets/fonts/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/site.css"><script>document.documentElement.classList.add('js')</script></head><body>
<a class="saut" href="#contenu">Aller au contenu</a>
<header class="tete"><div class="cadre"><a class="nom" href="{accueil}">Nicolas Tissot</a>
<button class="ouvrir" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
<nav class="menu" id="menu" aria-label="Menu principal"><a href="{accueil}#projets">Projets</a><a href="{accueil}#competences">Compétences</a><a href="{accueil}#parcours">Parcours</a><a href="{accueil}#passions">Passions</a><a href="#contact">Contact</a><a class="cv" href="{pre}assets/CV_Nicolas_Tissot.pdf" download>Télécharger le CV</a></nav></div></header>
<main id="contenu">
{corps}
</main>
<section class="contact" id="contact" aria-labelledby="h-contact"><div class="cadre"><div><h2 id="h-contact">Me contacter</h2><p>Par e-mail ou sur LinkedIn. Je suis à Pessac, près de Bordeaux.</p></div>
<div class="actions"><a class="bouton plein" href="mailto:{MAIL}">{MAIL}</a><a class="bouton" href="{LI}">Profil LinkedIn {EXT}</a></div></div></section>
<footer class="pied"><div class="cadre">Nicolas Tissot, 2026. Photo AMERIGO : Cordouan Technologies.</div></footer>
<script src="{pre}assets/site.js"></script></body></html>'''

# Pistes autour du portrait : (x, y) des bords de la puce, coude à 45°, via au bout
def puce():
    L,T,Rr,B=130,110,510,590; p=[];v=[];br=[];fl=[];n=0
    def piste(d,x,y):
        nonlocal n
        p.append(f'<path class="p" pathLength="1" style="--i:{n}" d="{d}"/>');fl.append(f'<path class="f" pathLength="1" style="--k:{n*5%7}" d="{d}"/>') if n%4 in(0,3) else None;v.append(f'<circle class="v" style="--i:{n}" cx="{x}" cy="{y}" r="6"/>');n+=1
    for k in range(8):
        y=T+44+k*56; s=-1 if k<4 else 1; e=[34,24,14,4,4,14,24,34][k]; lon=[70,96,62,104,84,58,100,72][k]
        for cote in(-1,1):
            x0=L if cote<0 else Rr; br.append(f'<rect class="b" x="{x0-14 if cote<0 else x0}" y="{y-5}" width="14" height="10" rx="2"/>')
            a=x0+cote*14; c=a+cote*18; d=c+cote*e; f=x0+cote*lon if abs(lon)>32+e else d+cote*8
            piste(f'M{a} {y}H{c}L{d} {y+s*e}H{f}',f+cote*6,y+s*e)
    for k in range(6):
        x=L+50+k*56; s=-1 if k<3 else 1; e=[26,16,6,6,16,26][k]; lon=[92,64,98,70,100,66][k]
        for cote in(-1,1):
            y0=T if cote<0 else B; br.append(f'<rect class="b" x="{x-5}" y="{y0-14 if cote<0 else y0}" width="10" height="14" rx="2"/>')
            a=y0+cote*14; c=a+cote*14; d=c+cote*e; f=max(lon,28+e+8); f=y0+cote*f
            piste(f'M{x} {a}V{c}L{x+s*e} {d}V{f}',x+s*e,f+cote*6)
    return '<svg viewBox="0 0 640 700" aria-hidden="true">'+''.join(p+fl+v+br)+f'<rect x="{L}" y="{T}" width="{Rr-L}" height="{B-T}" rx="12" fill="#e4edfb"/></svg>'

def projet(img,w,h,alt,titre,url,txt,avec):
    return f'''<article class="projet"><div class="planche" style="view-transition-name:p-{url.strip('/')}"><img src="assets/img/{img}-640.webp" srcset="assets/img/{img}-640.webp {min(w-1,640)}w, assets/img/{img}-1200.webp {w}w" sizes="(max-width:600px) 90vw, 520px" width="{w}" height="{h}" alt="{alt}" loading="lazy"></div>
<h3><a href="{url}">{titre}</a></h3><p>{txt}</p><p class="avec">{avec}</p></article>'''
PU='projets/projets-universitaires/';PP='projets/projets-professionnels/'
pro=projet('amerigo',744,618,'Instrument AMERIGO, boîtier gris et bleu','AMERIGO, chez Cordouan Technologies','amerigo/','Un instrument qui mesure la taille et la stabilité de particules. Je simplifie son électronique pour le rendre plus fiable et plus simple à fabriquer.','Alternance : architecture, schéma, routage, tests')+projet('velo-pearl-bike',1200,786,'Prototype de vélo pliant sans chaîne','Vélo sans chaîne, chez Pearl Bike','velo-sans-chaine/','Des capteurs mesurent l’effort du cycliste et un moteur électrique entraîne la roue. J’ai conçu des schémas et des cartes, et programmé la recharge, les phares et les capteurs.','Stage : PCB, capteurs, Arduino, C++')
uni=projet('sumo-photo',551,384,'Deux robots mini-sumo câblés','Robot mini-sumo','robot-mini-sumo/','Un robot autonome qui repère son adversaire et le pousse hors de l’arène.','KiCad, Arduino, capteurs, LiPo')+projet('jeu-rapidite',1200,902,'Carte verte avec quatre boutons de couleur','Jeu de rapidité','jeu-de-rapidite/','Une carte de 80 × 80 mm qui chronomètre les réflexes et parle à un ordinateur en USB.','PCB, soudage, programmation, USB')+projet('radiogoniometre',1200,484,'Antenne directive tenue à une main','Radiogoniomètre 144 MHz','radiogoniometre/','Une antenne portable pour retrouver des balises radio cachées. 1,3 kg avec sa tablette.','Antenne HB9CV, RTL-SDR, GNU Radio')+projet('kart-helice',500,348,'Kart en bois propulsé par une hélice','Kart à hélice télécommandé','kart-a-helice/','Une hélice le pousse, une télécommande infrarouge le dirige. Le moteur se coupe si le signal est perdu.','Moteur brushless, servomoteur, infrarouge NEC')

LIENS={'AMERIGO':'amerigo/','Vélo sans chaîne':'velo-sans-chaine/','Robot mini-sumo':'robot-mini-sumo/','Jeu de rapidité':'jeu-de-rapidite/','Radiogoniomètre':'radiogoniometre/','Kart à hélice':'kart-a-helice/','RIPAIR':'ripair/'}
def vers(*n):return '<span class="vers">'+''.join(f'<a href="{LIENS[x]}">{x}</a>' for x in n)+'</span>'
home=f'''<section class="accueil"><div class="cadre"><div><h1>Nicolas Tissot</h1>
<p class="role">Élève-ingénieur en systèmes embarqués. Je conçois des cartes électroniques, du schéma à la carte testée.</p>
<p class="ou">En 1<sup>re</sup> année à l’ISTP (Mines Saint-Étienne), en alternance chez Cordouan Technologies.</p>
<div class="actions"><a class="bouton plein" href="#projets">Voir mes projets</a><a class="bouton" href="assets/CV_Nicolas_Tissot.pdf" download>{DL}Télécharger le CV</a></div></div>
<div class="puce">{puce()}<img src="assets/img/portrait-640.webp" srcset="assets/img/portrait-640.webp 640w, assets/img/portrait-1200.webp 1024w" sizes="(max-width:860px) 60vw, 320px" width="640" height="759" alt="Portrait de Nicolas Tissot" fetchpriority="high"></div></div></section>
<section class="bloc cadre" id="projets"><h2>Projets</h2><p class="intro">Des cartes et des prototypes conçus en entreprise, en BUT GEII et sur mon temps libre.</p>
<h3 class="groupe">En entreprise</h3><div class="grille">{pro}</div>
<h3 class="groupe">En BUT GEII</h3><div class="grille">{uni}</div>
<h3 class="groupe">Projet personnel</h3><article class="projet large"><div class="planche" style="view-transition-name:p-ripair"><img src="assets/img/ripair-logo-640.webp" width="511" height="154" alt="Logo RIPAIR, réparation électronique" loading="lazy"></div><div><h3><a href="ripair/">RIPAIR</a></h3><p>Depuis l’été 2025, je répare des consoles, des manettes, des téléphones et des ordinateurs avec un ami du BUT GEII. Notre spécialité est devenue la manette PS5.</p><p class="avec">Diagnostic, microsoudure, joysticks TMR</p></div></article></section>
<section class="bloc cadre" id="competences"><h2>Compétences</h2><p class="intro">Chaque compétence renvoie aux projets où je l’ai utilisée.</p><dl class="lignes">
<div><dt>Conception de cartes</dt><dd><strong>KiCad, LTspice : schéma, routage, fichiers de fabrication</strong>{vers('AMERIGO','Vélo sans chaîne','Robot mini-sumo','Jeu de rapidité')}</dd></div>
<div><dt>Programmation embarquée</dt><dd><strong>C/C++ sur Arduino : entrées et sorties, PWM, interruptions</strong>{vers('Vélo sans chaîne','Robot mini-sumo','Kart à hélice')}</dd></div>
<div><dt>Tests et mesures</dt><dd><strong>PicoScope, multimètre, analyseur de spectre, LabJack U3</strong>{vers('AMERIGO','Radiogoniomètre','Robot mini-sumo')}</dd></div>
<div><dt>Fabrication</dt><dd><strong>Soudage CMS, station à air chaud</strong>{vers('Jeu de rapidité','RIPAIR')}</dd></div>
<div><dt>Langues</dt><dd><strong>Anglais B2 (Linguaskill)</strong></dd></div></dl></section>
<section class="bloc cadre" id="parcours"><h2>Parcours</h2><dl class="lignes">
<div><dt>Depuis sept. 2025</dt><dd><strong>Alternance chez Cordouan Technologies, Pessac</strong>Cartes électroniques pour instruments de mesure scientifique</dd></div>
<div><dt>En cours</dt><dd><strong>Élève-ingénieur Systèmes Électroniques Embarqués, 1<sup>re</sup> année</strong>ISTP, Mines Saint-Étienne</dd></div>
<div><dt>Avr. à juin 2025</dt><dd><strong>Stage chez Pearl Bike, La Teste-de-Buch</strong>Prototype de vélo à transmission électrique</dd></div>
<div><dt>2023 à 2026</dt><dd><strong>BUT GEII, Électronique et Systèmes Embarqués</strong>IUT de Bordeaux</dd></div></dl></section>
<section class="bloc cadre" id="passions"><h2>Passions</h2><div class="passions" style="margin-top:2rem"><div><img src="assets/img/course-1200.webp" alt="Nicolas pendant une course sur route" loading="lazy"><h3>Course à pied</h3><p>Depuis mes 10 ans, surtout en autonomie. Semi-marathon de Bordeaux en 2024.</p></div><div><img src="assets/img/mangas-etagere-640.webp" alt="Étagère remplie de mangas" loading="lazy"><h3>Mangas</h3><p>Une collection de 178 volumes, du shōnen au seinen.</p></div></div><p style="margin-top:1.6rem"><a href="passions/">En savoir plus sur mes passions</a></p></section>'''

D='https://docs.google.com/document/d/'
docs=[('Rapport de projet','https://drive.google.com/file/d/1PVgq3Ck3dKUJlRzSJuVG5Dbg1AQsPO4w/view'),('Cahier des charges',D+'1Ew5rNWaMYQbkxsYPyu-tMxTrJYiZwBOblzzGD_dRDpU/preview'),('Planning','https://docs.google.com/spreadsheets/d/1NMqwa6pe1zJ0znBjSQ-x6UuI_C0Vk1-MngCx5wfRF8I/htmlview'),('Dossier de conception',D+'1ZtGOfMbA-m0GfSv3ogLte-0DwVbPqRPn14ERV0zhczQ/preview'),('Dossier de fabrication',D+'1EPgvTNo6oJTHV995hz6Kf0j-BfCy-BXh5bupjR40OaQ/preview'),('Dossier de vérification',D+'1LJ5zH5Qt5-JDRBqjd-_ZJVMrxQvs1WysS9sKQKaOjH4/preview')]
sumo=f'''<div class="cadre"><a class="retour" href="../index.html#projets">Tous les projets</a><div class="ouverture"><div><h1>Robot mini-sumo</h1>
<p class="role">Un robot autonome qui repère son adversaire et le pousse hors de l’arène.</p><p class="avec">BUT GEII, équipe de 6, 84 heures. KiCad, Arduino Uno, PCB FR4.</p>
<div class="actions"><a class="bouton plein" href="{docs[0][1]}">Lire le rapport {EXT}</a><a class="bouton" href="#documents">Tous les documents</a></div></div>
<div class="planche" style="view-transition-name:p-robot-mini-sumo"><img src="../assets/img/robot-sumo-1200.webp" width="1200" height="676" alt="Modèle 3D du robot : châssis en bois, carte verte et deux grandes roues" fetchpriority="high"></div></div></div>
<section class="bloc cadre"><div class="deux"><div><h2>Le défi</h2><p>Deux robots s’affrontent sur une arène ronde. Le premier poussé dehors a perdu.</p><p>Le robot attend un signal infrarouge pour démarrer. Ensuite, il est seul : il lit ses capteurs, cherche l’autre robot, corrige sa trajectoire et pilote ses moteurs.</p></div>
<img src="../assets/img/sumo-arene.webp" width="677" height="380" alt="Les robots sur l’arène noire du tournoi" loading="lazy"></div></section>
<section class="bloc cadre"><h2>Comment il marche</h2><ol class="synoptique">
<li class="fleche"><h3>Acquisition</h3><p>4 capteurs de distance, 4 capteurs de sol, 1&nbsp;récepteur infrarouge</p></li>
<li class="fleche moi"><h3>Traitement</h3><p>Une carte Arduino Uno lit les capteurs et décide</p></li>
<li><h3>Action</h3><p>4 servomoteurs, 1 LED d’alerte batterie, 1 buzzer</p></li>
<li class="energie moi"><h3>Énergie</h3><p>Batterie LiPo 2S, régulateur de tension, condensateurs de découplage</p></li></ol>
<p class="legende"><span></span>Les blocs que j’ai conçus avec mon binôme</p></section>
<section class="bloc cadre"><h2 style="margin-bottom:1.8rem">Ma part, en binôme</h2><ul class="part">
<li><b>Protection de la batterie</b><span>Un pont diviseur (2 × 100 kΩ) mesure la tension. Sous 6,7 V, le programme coupe les moteurs.</span></li>
<li><b>Suivi de l’adversaire</b><span>Une fonction calcule sa vitesse, une autre trouve dans quelle zone il est.</span></li>
<li><b>Fabrication</b><span>Routage de la carte sous KiCad, liste des composants, réalisation.</span></li>
<li><b>Vérification</b><span>Mesure du courant pour calculer l’autonomie, essai de coupure sur alimentation réglable.</span></li></ul></section>
<section class="bloc cadre"><div class="deux"><div><h2>Le cahier des charges</h2><p class="intro">Les valeurs à respecter pour le tournoi.</p></div><table class="chiffres"><tbody>
<tr><th scope="row">Taille</th><td>&lt; 100 × 100 mm</td></tr><tr><th scope="row">Masse</th><td>500 g max</td></tr><tr><th scope="row">Détection de l’adversaire</th><td>40 cm ou plus</td></tr><tr><th scope="row">Combat sur batterie</th><td>15 min ou plus</td></tr><tr><th scope="row">Coupure des moteurs</th><td>sous 6,7 V</td></tr><tr><th scope="row">Coût</th><td>&lt; 120 € HT</td></tr></tbody></table></div></section>
<section class="bloc cadre" id="documents"><h2 style="margin-bottom:1.6rem">Documents</h2><ul class="docs">{''.join(f'<li><a class="bouton" href="{u}">{n} {EXT}</a></li>' for n,u in docs)}</ul>
<div class="suivant"><a href="../index.html#projets">Tous les projets</a><a href="../jeu-de-rapidite/">Projet suivant : jeu de rapidité</a></div></section>'''
def ecrire(f,s):
    s=s.replace('1 000 mAh','1&nbsp;000&nbsp;mAh').replace('144 MHz','144&nbsp;MHz').replace('1 à 2 ms','1&nbsp;à&nbsp;2&nbsp;ms').replace(' :','&nbsp;:').replace('« ','«&nbsp;').replace(' »','&nbsp;»')
    os.makedirs(os.path.dirname(os.path.join(R,f)),exist_ok=True)
    open(os.path.join(R,f),'w',encoding='utf-8',newline='\n').write(s)
ecrire('index.html',page('Nicolas Tissot, élève-ingénieur en systèmes embarqués','Portfolio de Nicolas Tissot : conception de cartes électroniques, du schéma à la carte testée.',home,'','index.html'))
ecrire('robot-mini-sumo/index.html',page('Robot mini-sumo, Nicolas Tissot','Un robot autonome de combat : carte Arduino, capteurs et protection de batterie.',sumo,'../','../index.html'))

def G(i):return D+i+'/preview'
def F(i):return 'https://drive.google.com/file/d/'+i+'/view'
def T(i):return 'https://docs.google.com/spreadsheets/d/'+i+'/htmlview'
NOMS=['Rapport de projet','Cahier des charges','Planning','Dossier de conception','Dossier de fabrication','Dossier de vérification']
def fiche(slug,titre,role,infos,img,w,h,alt,defi,fig,part_titre,part,suivant,chiffres=None,ch_intro='',docs=(),blocs='',extra=''):
    act=''
    if docs:act=f'<a class="bouton plein" href="{docs[0][1]}">Lire le rapport {EXT}</a>'+('<a class="bouton" href="#documents">Tous les documents</a>' if len(docs)>1 else '')
    c=f'''<div class="cadre"><a class="retour" href="../index.html#projets">Tous les projets</a><div class="ouverture"><div><h1>{titre}</h1>
<p class="role">{role}</p><p class="avec">{infos}</p><div class="actions">{act}</div></div>
<div class="planche" style="view-transition-name:p-{slug}"><img src="../assets/img/{img}-1200.webp" width="{w}" height="{h}" alt="{alt}" fetchpriority="high"></div></div></div>
<section class="bloc cadre"><div class="deux">{defi}{fig}</div></section>{blocs}
<section class="bloc cadre"><h2 style="margin-bottom:1.8rem">{part_titre}</h2><ul class="part">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in part)}</ul></section>{extra}'''
    if chiffres:c+=f'''<section class="bloc cadre"><div class="deux"><div><h2>Le cahier des charges</h2><p class="intro">{ch_intro}</p></div><table class="chiffres"><tbody>{''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in chiffres)}</tbody></table></div></section>'''
    c+='<section class="bloc cadre" id="documents">'
    if len(docs)>1:c+=f'''<h2 style="margin-bottom:1.6rem">Documents</h2><ul class="docs">{''.join(f'<li><a class="bouton" href="{u}">{n} {EXT}</a></li>' for n,u in docs)}</ul>'''
    c+=f'<div class="suivant"><a href="../index.html#projets">Tous les projets</a><a href="../{suivant[0]}/">Projet suivant : {suivant[1]}</a></div></section>'
    ecrire(slug+'/index.html',page(titre+', Nicolas Tissot',role,c,'../','../index.html'))
def fig(n,w,h,alt,leg):return f'<figure class="fig"><img src="../assets/img/{n}.webp" width="{w}" height="{h}" alt="{alt}" loading="lazy"><figcaption>{leg}</figcaption></figure>'
def txt(t,*ps):return f'<div><h2>{t}</h2>'+''.join(f'<p>{x}</p>' for x in ps)+'</div>'

fiche('amerigo','AMERIGO','Un instrument qui mesure la taille et la stabilité de particules dans un liquide.','Alternance chez Cordouan Technologies, Pessac, depuis septembre 2025.','amerigo',744,618,'Instrument AMERIGO, boîtier gris et bleu',
 txt('Le projet','L’appareil réunit plusieurs cartes électroniques. Chacune a son rôle, et ensemble elles envoient les mesures à un ordinateur.','Mon travail : simplifier cette architecture.'),
 txt('Pourquoi','Moins de cartes et moins de connexions, c’est un appareil plus fiable, plus rapide à fabriquer et plus simple à réparer.'),
 'Les objectifs',[('Regrouper','Réunir des fonctions aujourd’hui réparties sur plusieurs cartes.'),('Réduire','Diminuer le nombre de cartes et de câbles entre elles.'),('Moderniser','Faire passer la communication avec l’ordinateur en USB 2.0.')],('velo-sans-chaine','vélo sans chaîne'),
 extra='<section class="bloc cadre"><h2 style="margin-bottom:1.8rem">Les deux mesures</h2><dl class="lignes"><div><dt>Taille des particules</dt><dd>Un laser éclaire l’échantillon. La lumière renvoyée varie avec le mouvement des particules, et ces variations donnent leur taille. C’est la diffusion dynamique de la lumière (DLS).</dd></div><div><dt>Stabilité du mélange</dt><dd>Le potentiel zêta indique si les particules restent séparées ou se collent entre elles. Plus il est élevé, plus l’échantillon est stable.</dd></div></dl></section><section class="bloc cadre"><h2>La carte AMERIGO</h2><p class="intro" style="margin-bottom:1.8rem">Le projet principal de mon alternance : réunir deux cartes en une seule. Elle rassemble la communication USB, la commande du laser et les signaux analogiques des deux mesures.</p><img src="../assets/img/cordouan-amerigo.webp" width="1200" height="674" alt="Vue 3D de la carte AMERIGO, avec ses connecteurs sur trois côtés" loading="lazy" style="width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:14px"></section><section class="bloc cadre"><h2 style="margin-bottom:1.8rem">Mes autres cartes chez Cordouan</h2><div class="grille"><article class="projet"><img src="../assets/img/cordouan-face-avant.webp" width="900" height="506" alt="Vue 3D de la carte du VASCO KIN" loading="lazy" style="width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:14px"><h3>Carte VASCO KIN</h3><p>Au départ, elle ne servait qu’à l’alimentation. Cette nouvelle version pilote aussi une bande de LED d’état, des commandes optiques et la diode laser d’alignement.</p><p class="avec">ATmega328P, LED adressables, driver laser</p></article><article class="projet"><img src="../assets/img/cordouan-alim.webp" width="900" height="506" alt="Vue 3D de la carte d’alimentation" loading="lazy" style="width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:14px"><h3>Carte d’alimentation</h3><p>Un convertisseur n’était plus fabriqué. J’ai choisi son remplaçant, calculé son réglage et vérifié la tension de sortie sur banc d’essai.</p><p class="avec">Convertisseur DC/DC, obsolescence, essais</p></article><article class="projet"><img src="../assets/img/cordouan-pont-h.webp" width="900" height="506" alt="Vue 3D de la petite carte pont en H" loading="lazy" style="width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:14px"><h3>Pont en H</h3><p>Elle inverse la tension envoyée à un commutateur optique pour orienter le laser vers l’une de ses deux sorties. Je l’ai passée en composants CMS après le retour d’un opérateur de production.</p><p class="avec">Transistors, protection, CMS</p></article><article class="projet"><img src="../assets/img/cordouan-relais.webp" width="900" height="506" alt="Vue 3D de la carte relais avec trois connecteurs" loading="lazy" style="width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:14px"><h3>Relais RF</h3><p>Elle dirige un signal rapide vers deux appareils de mesure. Un relais plus petit et bien moins cher suffisait pour ce signal.</p><p class="avec">Choix de composant, connecteurs SMB</p></article><article class="projet"><img src="../assets/img/cordouan-test.webp" width="900" height="506" alt="Vue 3D de la carte de test à transistors" loading="lazy" style="width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:14px"><h3>Carte de test</h3><p>Elle sert à vérifier la table de vérité d’une commande logique, avec une LED par sortie.</p><p class="avec">Logique à transistors, essais</p></article></div></section><section class="bloc cadre"><h2 style="margin-bottom:1.8rem">Et aussi</h2><ul class="part"><li><b>Mesure de lumière</b><span>Carte pour photodiode, avec microcontrôleur, conversion 16 bits et liaison USB. J’ai modifié son alimentation, et elle chauffe nettement moins.</span></li><li><b>Température</b><span>Carte de régulation d’un module Peltier : des résistances fixes remplacent plusieurs potentiomètres, donc moins de réglages en production.</span></li><li><b>Outil KiCad</b><span>Un plugin, développé avec l’aide de l’IA, qui prépare en un clic le dossier PDF, la liste des composants et les fichiers de fabrication d’une carte.</span></li></ul></section>')

fiche('velo-sans-chaine','Vélo sans chaîne','Les capteurs mesurent l’effort du cycliste, un moteur électrique entraîne la roue.','Stage de 10 semaines chez Pearl Bike, avril à juin 2025. KiCad, Arduino Pro Micro, C++.','velo-pearl-bike',1200,786,'Prototype de vélo pliant sans chaîne',
 txt('Le défi','Retirer la chaîne d’un vélo pliant, et garder un pédalage fluide et progressif.','Tout passe par des signaux électriques : un capteur de couple, un capteur de pédalage, un moteur et des cartes Arduino. Un téléphone sert d’écran de bord.'),
 fig('velo-pcb',1400,422,'Routage KiCad d’une carte d’isolation pour Arduino Pro Micro','Une de mes cartes sous KiCad : elle isole l’Arduino du reste du vélo.'),
 'Ce que j’ai fait',[('Recharge en pédalant','Schéma complet sous KiCad : redressement, protections, convertisseur buck-boost. Puis le programme qui règle tension et courant.'),('Phares','Alimentation avant et arrière à tension réglée par programme, coupée si la batterie est trop faible.'),('Capteur de couple','Lecture de ses messages sur bus CAN avec un module MCP2515.'),('Capteur de pédalage','Calcul de la cadence et du sens de rotation, pour deux types de capteurs.'),('Cartes','Trois PCB sous KiCad pour gagner de la place et limiter les perturbations des moteurs.')],('robot-mini-sumo','robot mini-sumo'),
 docs=[('Rapport de stage',F('1zC7RPbkx-a9RN6AbrxPyRY96p-ttnPf_'))],
 extra='<section class="bloc cadre"><h2>Le choix final</h2><p>Pour la recharge, le prototype utilise finalement un contrôleur VESC du commerce. Il a fait gagner beaucoup de place et de poids sur le vélo.</p></section>')

fiche('jeu-de-rapidite','Jeu de rapidité','Une carte électronique qui teste les réflexes : appuie vite sur la bonne couleur.','BUT GEII, équipe de 3, 80 heures. KiCad, C++, liaison USB.','jeu-rapidite',1200,902,'Carte verte avec quatre boutons de couleur',
 txt('Le défi','Une carte de 80 × 80 mm avec 4 boutons, 4 LED de couleur et un buzzer, alimentée par le port USB.','L’ordinateur envoie les règles. La carte lance la partie, chronomètre, compte les erreurs et renvoie les résultats.'),
 fig('jeu-usb',1078,568,'Schéma électrique de la liaison USB sous KiCad','Le schéma de la liaison USB.'),
 'Ma part, en binôme',[('Liaison USB','Choix du circuit FT230XS, des résistances de protection et des condensateurs, d’après la documentation du fabricant.'),('Programme','Lecture des messages de l’ordinateur, contrôle de leur format, puis lancement du bon mode de jeu.'),('Fabrication','Fichiers Gerber envoyés au fabricant, puis pose de la pâte à braser et soudage des composants.'),('Vérification','Tests du premier mode de jeu et mesure de la consommation.')],('radiogoniometre','radiogoniomètre'),
 [('Format de la carte','80 × 80 mm'),('Consommation demandée','&lt; 100 mA'),('Consommation mesurée','35,9 mA'),('Liaison USB','115 200 bauds'),('Résolution du chronomètre','1 ms'),('Précision du chronomètre','&lt; 0,1 %')],'La carte consomme presque trois fois moins que la limite, tout allumé.',
 list(zip(NOMS,[F('1w_8Qvuc2tpIRVuawKzmSK1UpcMvtEVSF'),G('1-1I7MOV4iFs3d4CKgwx-uiboD_XspmP0X30ITql8M0I'),T('100hz4JXfMss3wnrsZbn_PUeVHYSMUcGkeKRv2yGBuIs'),G('18TcUe4x7tvIYxrSaGOQ_tCucTLusuIvt8HeF048RaZ8'),G('1qErTT7D74PpIcfzOQ_gBrU8l2ZveOhyIR1dYNBMXtNI'),G('14rBxd2Rx-p-X48kAfzDrg-KhzAqGy_RC2k7JCEl_d7U')])))

fiche('radiogoniometre','Radiogoniomètre 144 MHz','Une antenne portable pour retrouver des balises radio cachées.','BUT GEII, en binôme, 9 semaines, avec l’Association de Radiogoniométrie de Gironde.','radiogoniometre',1200,484,'Antenne directive tenue à une main',
 txt('Le défi','La « chasse au renard » : des balises radio sont cachées, il faut les trouver à pied.','L’antenne capte mieux dans une direction. On tourne, on suit le signal le plus fort. Le tout doit tenir à une main, tablette comprise.'),
 fig('radio-photo',1200,900,'Le radiogoniomètre terminé, avec ses brins jaunes en mètre ruban','Les brins sont en mètre ruban : ils plient et reprennent leur forme.'),
 'Notre travail, en binôme',[('Calcul et simulation','Dimensions d’une antenne HB9CV pour 144 MHz, puis modèle 3D sous MMANA-GAL.'),('Adaptation d’impédance','Calcul du condensateur et de la bobine sur abaque de Smith, pour perdre le moins de signal possible.'),('Fabrication','Découpe, perçage, soudage, support de tablette en pièces imprimées en 3D.'),('Mesure','Contrôle de l’antenne à l’analyseur de réseau (VNA).'),('Correction','Le premier circuit était hors limite. Un deuxième condensateur en série l’a ramené dans la cible.')],('kart-a-helice','kart à hélice'),
 [('Masse demandée','&lt; 1,4 kg'),('Masse obtenue','1,322 kg'),('Fréquence demandée','144 ± 2 MHz'),('Résonance mesurée','146 MHz'),('Adaptation S11, 143 à 145 MHz','&lt; −10 dB'),('Coût','&lt; 50 € HT')],'Ce qui était demandé, et ce que nous avons mesuré.',
 list(zip(NOMS,[F('1XWLRDddFm82JKrGgngBHhvsSjNI4muie'),G('1dYxpYdale1bkAtIvWoX03aTuQ-V4YHf4-1h87_zHmvI'),T('1P89Mc-l0T_wfsEenXgBCI-F1YDfaNTLzUh5PU8rYG1o'),G('1x7MA1r0yxTHyuK34BU0ymJnyIWXEiXGZMkb-6MvzKgw'),G('1ymHpd6XvI16p2uZUZWMhetQQrbzFnu-FnA-7FiEH_qQ'),G('1d2-1XVYUfCLqslw7WGB6TVxYFa9FtFoSHTpmriif_C4')])))

kd=['1b3Uu3-0FVlPMNcHt7TsgDeD0-yrxpT_8','1S9Hp5GHjSgujCbEVEWTgHd5KXQ-tg8rf0xF3PaOWENA','14X0TiuwXcN1uyj0T0DIZb_8C3gcMhiuz5XUAcHAIGNk','1a0hZYFgzjyyM18VEvOHRIqUzHTL1bQeakn_-NPBcaHo','1A3wYNdub_PE5HiqFKTuO4ZwXXmGDQK4STv4ZnZ5R868']
fiche('kart-a-helice','Kart à hélice','Une hélice le pousse, une télécommande infrarouge le dirige.','BUT GEII, équipe de 8, 58 heures. Proteus, ATmega328P, protocole NEC.','kart-helice',500,348,'Kart en bois propulsé par une hélice',
 txt('Le défi','Deux cartes à concevoir : une télécommande, avec deux curseurs et un klaxon, et un récepteur embarqué sur le kart.','Si le signal se perd, le moteur doit s’arrêter tout seul.'),
 fig('kart-emetteur',1200,780,'Carte de la télécommande avec ses deux curseurs','La carte de la télécommande, que nous avons soudée.'),
 'Ma part, en binôme',[('Électronique du récepteur','Circuit de démarrage du microcontrôleur et choix de la batterie : 759 mAh nécessaires, 1 000 mAh retenus.'),('Programme de la télécommande','Vitesse et direction réunies dans un seul octet, klaxon et numéro d’équipe dans un autre.'),('Fabrication','Routage sous ARES, soudage, contrôle des soudures à la binoculaire.'),('Vérification','Signal coupé à la main : le moteur s’arrête. Commandes contrôlées à l’oscilloscope, de 1 à 2 ms.')],('ripair','RIPAIR'),
 [('Longueur','&lt; 500 mm'),('Direction','± 30°'),('Autonomie demandée','15 min'),('Autonomie calculée','28 min'),('Coût','&lt; 160 € TTC')],'Autonomie à mi-puissance, avec la batterie choisie.',
 list(zip([NOMS[0],NOMS[1],NOMS[3],NOMS[4],NOMS[5]],[F(kd[0])]+[G(x) for x in kd[1:]])),
 blocs='''<section class="bloc cadre"><h2>Le récepteur</h2><ol class="synoptique"><li class="fleche"><h3>Acquisition</h3><p>Récepteur infrarouge</p></li><li class="fleche moi"><h3>Traitement</h3><p>Un ATmega328P décode les messages</p></li><li><h3>Action</h3><p>Moteur brushless, servomoteur, klaxon, 2 LED</p></li><li class="energie moi"><h3>Énergie</h3><p>Batterie LiPo 2S de 1 000 mAh</p></li></ol><p class="legende"><span></span>Les blocs que j’ai conçus avec mon binôme</p></section>''')

fiche('ripair','RIPAIR','Réparation de consoles, manettes, téléphones et ordinateurs. Notre spécialité : la manette PS5.','Projet personnel, avec un ami du BUT GEII, depuis l’été 2025.','ripair-logo',511,154,'Logo RIPAIR, réparation électronique',
 txt('Le projet','Nous avons commencé à l’été 2025 avec un seul poste de travail et un fer à souder d’entrée de gamme. Nous avons aujourd’hui chacun un poste de soudure complet.','Un client nous apportait régulièrement des manettes PS5. C’est comme ça que nous nous sommes spécialisés. À l’été 2026, je faisais la plupart des réparations, à Bordeaux.'),
 '<div class="outils">'+fig('ripair-fer',399,349,'Station de soudage','Station de soudage')+fig('ripair-air',337,421,'Station à air chaud','Station à air chaud')+'</div>',
 'Ce que nous réparons',[('Manettes PS5','Remplacement des joysticks usés, qui font bouger le personnage tout seul. Nous posons aussi des joysticks TMR, à mesure magnétique, sans contact qui frotte.'),('Consoles','Beaucoup de ports HDMI de PS5, à dessouder puis à remplacer.'),('Téléphones et ordinateurs','Diagnostic, puis réparation. L’un des premiers cas était un PC portable qui avait pris du café.')],('amerigo','AMERIGO'),
 extra='<section class="bloc cadre"><h2>En préparation</h2><p>RIPAIR Labs, un site pour personnaliser une manette PS5 reconditionnée et la voir en 3D avant de la commander. Il est développé avec l’aide de l’IA, en TypeScript avec Next.js et Three.js. Il n’est pas encore en ligne.</p><p style="margin-top:1rem">Nous préparons aussi des guides de réparation illustrés. Le premier porte sur les Joy-Con de la Switch.</p></section>')

passions='''<div class="cadre"><a class="retour" href="../index.html#passions">Accueil</a><h1>Passions</h1></div>
<section class="bloc cadre"><div class="deux"><div><h2>Course à pied</h2><p>Je cours depuis mes 10 ans, surtout en autonomie ou avec une amie. Pendant le BUT, j’ai aussi fait deux semestres d’athlétisme universitaire.</p><p>J’ai couru plus de huit courses : cross, route et longue distance. Elles m’ont appris à tenir un objectif dans la durée.</p></div><img src="../assets/img/course-1200.webp" alt="Nicolas pendant le semi-marathon" loading="lazy"></div>
<dl class="lignes" style="margin-top:2.4rem"><div><dt>2025</dt><dd><strong>Octobre Rose, Bordeaux</strong>5,5 km</dd></div><div><dt>2024</dt><dd><strong>Semi-marathon de Bordeaux</strong>21,1 km</dd></div><div><dt>2023</dt><dd><strong>15 km du Bourgailh, Pessac</strong>15 km</dd></div></dl></section>
<section class="bloc cadre"><div class="deux"><img src="../assets/img/mangas-kingdom.webp" alt="Étagère avec Kingdom, L’Attaque des Titans et Planètes" loading="lazy"><div><h2>Mangas</h2><p>J’en lis depuis le collège. Ma collection compte 178 volumes, de l’action à la science-fiction.</p><p>Parmi mes séries marquantes : Akira, Kingdom, L’Attaque des Titans, Tokyo Ghoul, One Punch Man et Dragon Quest.</p></div></div></section>'''
ecrire('passions/index.html',page('Passions, Nicolas Tissot','Course à pied et mangas.',passions,'../','../index.html'))

# Anciennes adresses du site : elles mènent aux nouvelles pages
PE='projets/projets-personnels/'
ANCIENS={'accueil':'','mon-profil':'','projets':'#projets','projets/projets-universitaires':'#projets','projets/projets-professionnels':'#projets','projets/projets-personnels':'#projets','compétences':'#competences','compétences/compétences-techniques':'#competences','compétences/compétences-transversales':'#competences','cv':'assets/CV_Nicolas_Tissot.pdf','contact':'#contact','mes-passions':'passions/','mes-passions/course-à-pied':'passions/','mes-passions/mangas':'passions/',
PU+'jeu-de-rapidité':'jeu-de-rapidite/',PU+'challenge-de-radiogoniométrie':'radiogoniometre/',PU+'robot-mini-sumo':'robot-mini-sumo/',PU+'kart-à-hélice':'kart-a-helice/',PP+'alternance-amerigo':'amerigo/',PP+'stage-vélo-à-transmission-électrique':'velo-sans-chaine/',PE+'ripair-entreprise-de-réparation-électronique':'ripair/'}
for a,b in ANCIENS.items():
    u='../'*(a.count('/')+1)+(b if b and not b.startswith('#') else 'index.html'+b)
    ecrire(a+'/index.html',f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>Nicolas Tissot</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={u}"><a href="{u}">Cette page a changé d’adresse</a></html>')
