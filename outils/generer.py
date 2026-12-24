# -*- coding: utf-8 -*-
"""Génère labs.nolvor.com (index.html, 404.html) à partir du gabarit de nolvor.com.
Contenu repris uniquement de faits déjà publiés sur nolvor.com (pages Sécurité, Modèles, Déploiement)."""
import re, sys, html
SRC = '/home/claude/nolvor_site'; OUT = '/home/claude/nolvor_labs_site'
V = '20261223'
LG = ('fr', 'en', 'es', 'de')

def S(fr, en, es, de):
    return ''.join('<span data-%s>%s</span>' % (l, t) for l, t in zip(LG, (fr, en, es, de)))

def B(tag, fr, en, es, de, cls=''):
    c = ' class="%s"' % cls if cls else ''
    return ''.join('<%s%s data-%s>%s</%s>' % (tag, c, l, t, tag) for l, t in zip(LG, (fr, en, es, de)))

sec_src = open(SRC + '/securite/index.html', encoding='utf-8').read()
visual = re.search(r'<div class="head-visual reveal"[\s\S]*?</svg></div>', sec_src).group(0)

N = 'https://nolvor.com'
NAV = [('/#architecture', S('Architecture', 'Architecture', 'Arquitectura', 'Architektur')),
       ('/#mesure', S('Mesure', 'Measurement', 'Medición', 'Messung')),
       ('/#modeles', S('Modèles', 'Models', 'Modelos', 'Modelle')),
       ('/#methode', S('Méthode', 'Method', 'Método', 'Methode')),
       ('/notes/', 'Notes'),
       (N + '/', 'nolvor.com')]
nav = ''.join('<a href="%s">%s</a>' % x for x in NAV)

HEAD = '''<!doctype html>
<html lang="en" data-langs="en fr es de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#0A0E15">
<meta name="color-scheme" content="dark">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'">
<meta property="og:type" content="website">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<link rel="canonical" href="https://labs.nolvor.com%(path)s">
<meta property="og:url" content="https://labs.nolvor.com%(path)s">
<meta property="og:image" content="https://labs.nolvor.com/assets/og-image.jpg?v=%(v)s">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg?v=%(v)s">
<link rel="alternate icon" href="/favicon.ico?v=%(v)s" sizes="16x16 32x32 48x48">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=%(v)s">
<link rel="stylesheet" href="/assets/nv.css?v=%(v)s">
<style>.logo{display:flex;align-items:center;gap:10px;text-decoration:none}.logo .labs{font-family:var(--mono,monospace);font-size:11px;letter-spacing:.22em;color:var(--sky,#8CC0F2);border:1px solid rgba(140,192,242,.4);border-radius:999px;padding:3px 9px 3px 11px}</style>
</head>
<body>
<canvas id="dots" aria-hidden="true"></canvas>
<header>
  <div class="w bar">
    <a class="logo" href="/" aria-label="NOLVOR Labs"><img src="/assets/nolvor-logo-sombre.svg?v=%(v)s" width="146" height="28" alt="NOLVOR"><span class="labs">LABS</span></a>
    <nav class="main-nav" aria-label="Navigation">%(nav)s</nav>
    <div class="right">
      <div class="lang" role="group" aria-label="Language / Langue"><button type="button" data-lang="en" aria-pressed="true">EN</button><button type="button" data-lang="fr" aria-pressed="false">FR</button><button type="button" data-lang="es" aria-pressed="false">ES</button><button type="button" data-lang="de" aria-pressed="false">DE</button></div>
      <a class="pill light" href="https://nolvor.com/contact/">''' + S('Contact', 'Contact', 'Contacto', 'Kontakt') + '''</a>
      <button class="menu-btn" type="button" aria-expanded="false">Menu</button>
    </div>
  </div>
</header>
<main>
'''

FOOT = '''</main>
<footer class="pc">
  <div class="w">
    <div class="pc-haut">
      <div class="pc-marque"><a href="/"><img src="/assets/nolvor-logo-sombre.svg?v=%(v)s" width="136" height="26" alt="NOLVOR"></a><p>''' + S('NOLVOR Labs : architecture, mesures et méthode', 'NOLVOR Labs: architecture, measurements and method', 'NOLVOR Labs: arquitectura, mediciones y método', 'NOLVOR Labs: Architektur, Messungen und Methode') + '''<br>SOVEREIGN BY DESIGN</p></div>
      <nav class="pc-col"><h4>NOLVOR Labs</h4><a href="/#architecture">''' + S('Architecture', 'Architecture', 'Arquitectura', 'Architektur') + '''</a><a href="/#mesure">''' + S('Zéro réseau, mesuré', 'Zero network, measured', 'Cero red, medido', 'Null Netzwerk, gemessen') + '''</a><a href="/#confiance">''' + S('Chaîne de confiance', 'Chain of trust', 'Cadena de confianza', 'Vertrauenskette') + '''</a><a href="/#modeles">''' + S('Modèles', 'Models', 'Modelos', 'Modelle') + '''</a><a href="/#methode">''' + S('Méthode', 'Method', 'Método', 'Methode') + '''</a><a href="/notes/">''' + S('Notes techniques', 'Technical notes', 'Notas técnicas', 'Technische Notizen') + '''</a></nav>
      <nav class="pc-col"><h4>NOLVOR</h4><a href="https://nolvor.com/">''' + S('Le logiciel : nolvor.com', 'The software: nolvor.com', 'El software: nolvor.com', 'Die Software: nolvor.com') + '''</a><a href="https://nolvor.com/securite/">''' + S('Sécurité', 'Security', 'Seguridad', 'Sicherheit') + '''</a><a href="https://nolvor.com/deploiement/">''' + S('Déploiement', 'Deployment', 'Despliegue', 'Bereitstellung') + '''</a><a href="https://nolvor.com/modeles/">''' + S('Catalogue des modèles', 'Model catalogue', 'Catálogo de modelos', 'Modellkatalog') + '''</a><a href="https://caladrii.com/" rel="noopener">Vox Caladrii</a></nav>
      <nav class="pc-col"><h4>''' + S('Contact', 'Contact', 'Contacto', 'Kontakt') + '''</h4><a href="https://nolvor.com/contact/">''' + S('Contact', 'Contact', 'Contacto', 'Kontakt') + '''</a><a href="https://gokyo.lu/" rel="noopener">''' + S('Distribution : GOKYO', 'Distribution: GOKYO', 'Distribución: GOKYO', 'Vertrieb: GOKYO') + '''</a></nav>
    </div>
    <div class="pc-bas">
      <p><b>''' + S('Outil de saisie de texte par la voix', 'Voice text-entry tool', 'Herramienta de introducción de texto por voz', 'Werkzeug zur Texteingabe per Sprache') + '''</b> · ''' + S('Aucun cookie, aucun traceur', 'No cookies, no trackers', 'Sin cookies ni rastreadores', 'Keine Cookies, keine Tracker') + '''</p>
      <p class="pc-legal"><a href="https://nolvor.com/mentions-legales/">''' + S('Mentions légales', 'Legal notice', 'Aviso legal', 'Impressum') + '''</a> · <a href="https://nolvor.com/confidentialite/">''' + S('Confidentialité', 'Privacy', 'Privacidad', 'Datenschutz') + '''</a> · NOLVOR™ — © 2026 NOLVOR Labs. ''' + S('Distribué par', 'Distributed by', 'Distribuido por', 'Vertrieb durch') + ''' GOKYO&nbsp;S.à&nbsp;r.l.‑S.</p>
    </div>
  </div>
</footer>
<script src="/assets/nv.js?v=%(v)s"></script>
</body>
</html>
'''

def section(sid, h, intro, body):
    return '<section class="reveal" id="%s">\n%s\n%s\n%s\n</section>\n' % (sid, B('h2', *h), B('p', *intro), body)

def table(head, rows):
    out = ''
    for i, l in enumerate(LG):
        out += '<div data-%s><div class="tbl-wrap"><table class="tbl"><tr>%s</tr>%s</table></div></div>' % (
            l, ''.join('<th>%s</th>' % c[i] for c in head),
            ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c[i] for c in r) for r in rows))
    return out

def ul(items):
    return ''.join('<ul data-%s>%s</ul>' % (l, ''.join('<li>%s</li>' % it[i] for it in items)) for i, l in enumerate(LG))

def more(href, t):
    return '<p><a class="more" href="%s">%s →</a></p>' % (href, S(*t))

body = '''<div class="w page-head">
<div class="head-grid"><div>
  <div class="crumbs"><a href="https://nolvor.com/">NOLVOR</a> / Labs</div>
  <h1 class="serif">''' + S("Ce que NOLVOR affirme, <em>et comment le vérifier.</em>", "What NOLVOR states, <em>and how to verify it.</em>", "Lo que NOLVOR afirma, <em>y cómo comprobarlo.</em>", "Was NOLVOR zusagt, <em>und wie es sich prüfen lässt.</em>") + '''</h1>
''' + B('p',
 "NOLVOR Labs réunit la partie technique de NOLVOR : l'architecture du logiciel de dictée, la mesure de ses flux réseau, la chaîne de confiance des modèles, les modèles Vox Caladrii et la méthode suivie pour chaque mesure publiée.",
 "NOLVOR Labs brings together the technical side of NOLVOR: the architecture of the dictation software, the measurement of its network flows, the chain of trust for models, the Vox Caladrii models and the method followed for every published measurement.",
 "NOLVOR Labs reúne la parte técnica de NOLVOR: la arquitectura del software de dictado, la medición de sus flujos de red, la cadena de confianza de los modelos, los modelos Vox Caladrii y el método seguido en cada medición publicada.",
 "NOLVOR Labs bündelt die technische Seite von NOLVOR: die Architektur der Diktiersoftware, die Messung ihrer Netzwerkflüsse, die Vertrauenskette der Modelle, die Vox-Caladrii-Modelle und die Methode hinter jeder veröffentlichten Messung.", 'lead') + '''
</div>
''' + visual + '''
</div>
</div>
<div class="layout">
  <nav class="toc" aria-label="Sommaire">
    <a href="#principes">''' + S('Exigences', 'Requirements', 'Exigencias', 'Anforderungen') + '''</a>
    <a href="#architecture">''' + S('Architecture', 'Architecture', 'Arquitectura', 'Architektur') + '''</a>
    <a href="#mesure">''' + S('Zéro réseau, mesuré', 'Zero network, measured', 'Cero red, medido', 'Null Netzwerk, gemessen') + '''</a>
    <a href="#confiance">''' + S('Chaîne de confiance', 'Chain of trust', 'Cadena de confianza', 'Vertrauenskette') + '''</a>
    <a href="#modeles">''' + S('Modèles', 'Models', 'Modelos', 'Modelle') + '''</a>
    <a href="#langues">''' + S('Langues', 'Languages', 'Idiomas', 'Sprachen') + '''</a>
    <a href="#donnees">''' + S('Données', 'Data', 'Datos', 'Daten') + '''</a>
    <a href="#methode">''' + S('Méthode', 'Method', 'Método', 'Methode') + '''</a>
    <a href="#notes">''' + S('Notes', 'Notes', 'Notas', 'Notizen') + '''</a>
  </nav>
  <div class="prose">
'''


def h3p(items):
    out = ''
    for h, p in items:
        out += B('h3', *h) + B('p', *p)
    return out

body += section('principes',
 ("Quatre exigences de conception", "Four design requirements", "Cuatro exigencias de diseño", "Vier Gestaltungsanforderungen"),
 ("Chaque principe se traduit par une décision technique vérifiable dans le logiciel livré.",
  "Each principle is reflected in a technical decision that can be verified in the software delivered.",
  "Cada principio se traduce en una decisión técnica verificable en el software entregado.",
  "Jeder Grundsatz schlägt sich in einer technischen Entscheidung nieder, die sich in der ausgelieferten Software überprüfen lässt."),
 h3p([
  (("Traitement local", "Local processing", "Procesamiento local", "Lokale Verarbeitung"),
   ("Le traitement est exécuté au plus près des données : poste de travail, navigateur, établissement. Le recours à un serveur distant n'est jamais retenu par défaut.",
    "Processing is executed as close as possible to the data: workstation, browser, institution. Recourse to a remote server is never the default.",
    "El procesamiento se ejecuta lo más cerca posible de los datos: puesto de trabajo, navegador, centro. El recurso a un servidor remoto nunca es la opción por defecto.",
    "Die Verarbeitung erfolgt so nah wie möglich an den Daten: Arbeitsplatz, Browser, Einrichtung. Ein entfernter Server ist nie die Standardlösung.")),
  (("Vérifiabilité", "Verifiability", "Verificabilidad", "Überprüfbarkeit"),
   ("Toute affirmation doit pouvoir être contrôlée par un tiers : flux réseau, signature des modèles, empreintes, méthode de mesure publiée.",
    "Every claim must be capable of being checked by a third party: network flows, model signatures, fingerprints, published measurement method.",
    "Toda afirmación debe poder ser comprobada por un tercero: flujos de red, firma de los modelos, huellas, método de medición publicado.",
    "Jede Aussage muss von Dritten überprüfbar sein: Netzwerkflüsse, Modellsignaturen, Fingerabdrücke, veröffentlichte Messmethode.")),
  (("Sobriété des données", "Data minimisation", "Minimización de datos", "Datensparsamkeit"),
   ("La protection la plus sûre d'une donnée consiste à ne pas la produire. Aucun historique par défaut, aucun profil, aucun compte lorsqu'il n'est pas nécessaire.",
    "The surest protection for data is not to generate it. No history by default, no profile, no account where none is necessary.",
    "La protección más segura de un dato consiste en no generarlo. Ningún historial por defecto, ningún perfil, ninguna cuenta cuando no es necesaria.",
    "Der sicherste Schutz von Daten besteht darin, sie nicht zu erzeugen. Standardmäßig kein Verlauf, kein Profil, kein Konto, wo keines nötig ist.")),
  (("Mesure", "Measurement", "Medición", "Messung"),
   ("Les performances annoncées sont accompagnées de leur méthode, établies sur des jeux de test gelés et reproductibles par un tiers.",
    "Stated performance is accompanied by its method, established on frozen test sets and reproducible by a third party.",
    "Las prestaciones anunciadas van acompañadas de su método, se establecen con conjuntos de prueba congelados y son reproducibles por un tercero.",
    "Angegebene Leistungswerte werden mit ihrer Methode veröffentlicht, an eingefrorenen Testsätzen ermittelt und sind von Dritten reproduzierbar.")),
 ]))

body += section('architecture',
 ("Une architecture sans serveur", "An architecture with no server", "Una arquitectura sin servidor", "Eine Architektur ohne Server"),
 ("Tout le traitement se déroule sur le poste de travail. Le modèle est un fichier installé sur l'ordinateur ; aucun service distant n'intervient dans la transformation de la voix en texte.",
  "All processing takes place on the workstation. The model is a file installed on the computer; no remote service is involved in turning voice into text.",
  "Todo el procesamiento tiene lugar en el puesto de trabajo. El modelo es un archivo instalado en el ordenador; ningún servicio remoto interviene en la conversión de la voz en texto.",
  "Die gesamte Verarbeitung findet auf dem Arbeitsplatzrechner statt. Das Modell ist eine auf dem Computer installierte Datei; kein entfernter Dienst ist an der Umwandlung von Sprache in Text beteiligt."),
 table([("Étape", "Step", "Etapa", "Schritt"), ("Ce qui se passe", "What happens", "Qué ocurre", "Was geschieht")], [
  [("Microphone", "Microphone", "Micrófono", "Mikrofon"), ("L'audio est traité en mémoire vive.", "Audio is processed in RAM.", "El audio se procesa en memoria RAM.", "Das Audio wird im Arbeitsspeicher verarbeitet.")],
  [("Modèle local", "Local model", "Modelo local", "Lokales Modell"), ("Exécuté par le processeur ou la carte graphique du poste, après vérification du fichier.", "Run by the workstation's CPU or GPU, after the file has been verified.", "Ejecutado por el procesador o la tarjeta gráfica del puesto, tras verificar el archivo.", "Ausgeführt von CPU oder GPU des Arbeitsplatzes, nach Prüfung der Datei.")],
  [("Texte", "Text", "Texto", "Text"), ("Inséré dans l'application où se trouve le curseur.", "Inserted into the application under the cursor.", "Insertado en la aplicación donde está el cursor.", "Eingefügt in die Anwendung, in der sich der Cursor befindet.")],
  [("Trois formes", "Three forms", "Tres formas", "Drei Formen"), ("Application MSI pour les parcs gérés, version portable sur clé USB, version web dans laquelle le modèle s'exécute dans le navigateur.", "MSI application for managed fleets, portable version on a USB key, web version in which the model runs in the browser.", "Aplicación MSI para parques gestionados, versión portátil en llave USB, versión web en la que el modelo se ejecuta en el navegador.", "MSI-Anwendung für verwaltete Umgebungen, portable Version auf USB-Stick, Webversion, bei der das Modell im Browser läuft.")],
 ]) + more(N + '/deploiement/', ("Comparer les trois formes sur nolvor.com", "Compare the three forms on nolvor.com", "Comparar las tres formas en nolvor.com", "Die drei Formen auf nolvor.com vergleichen")))

body += section('mesure',
 ("Zéro réseau, prouvé par la mesure", "Zero network, proven by measurement", "Cero red, demostrado por la medición", "Null Netzwerk, durch Messung belegt"),
 ("Dans l'édition sans réseau, les fonctions qui pourraient se connecter sont bloquées dans le code, pas seulement masquées dans l'interface. Cette affirmation est mesurée, et la mesure peut être refaite par l'organisation.",
  "In the offline edition, the functions that could connect are blocked in the code, not merely hidden in the interface. This statement is measured, and the organisation can repeat the measurement.",
  "En la edición sin red, las funciones que podrían conectarse están bloqueadas en el código, no solo ocultas en la interfaz. Esta afirmación se mide, y la organización puede repetir la medición.",
  "In der Offline-Edition sind die Funktionen, die eine Verbindung aufbauen könnten, im Code gesperrt und nicht nur in der Oberfläche ausgeblendet. Diese Aussage wird gemessen, und die Organisation kann die Messung wiederholen."),
 table([("Élément", "Item", "Elemento", "Punkt"), ("Valeur", "Value", "Valor", "Wert")], [
  [("Édition mesurée", "Edition measured", "Edición medida", "Gemessene Edition"), ("Édition sans réseau, Windows 11, profil neuf", "Offline edition, Windows 11, fresh profile", "Edición sin red, Windows 11, perfil nuevo", "Offline-Edition, Windows 11, neues Profil")],
  [("Ce qui est relevé", "What is recorded", "Qué se registra", "Was erfasst wird"), ("Toutes les connexions du programme et de ses sous-processus, et les nouvelles résolutions DNS, pendant un premier lancement puis pendant des transcriptions", "All connections made by the program and its sub-processes, and any new DNS resolutions, during a first launch and then during transcriptions", "Todas las conexiones del programa y de sus subprocesos, y las nuevas resoluciones DNS, durante un primer arranque y después durante transcripciones", "Alle Verbindungen des Programms und seiner Unterprozesse sowie neue DNS-Auflösungen, beim ersten Start und anschließend während Transkriptionen")],
  [("Dernière mesure", "Latest measurement", "Última medición", "Letzte Messung"), ("23 décembre 2026, version 0.9.10", "23 December 2026, version 0.9.10", "23 de diciembre de 2026, versión 0.9.10", "23. Dezember 2026, Version 0.9.10")],
  [("Résultat", "Result", "Resultado", "Ergebnis"), ("0 connexion TCP, 0 point UDP, 0 requête DNS", "0 TCP connections, 0 UDP endpoints, 0 DNS queries", "0 conexiones TCP, 0 puntos UDP, 0 consultas DNS", "0 TCP-Verbindungen, 0 UDP-Endpunkte, 0 DNS-Anfragen")],
 ]) + B('p',
  "Le kit informatique fournit la commande permettant de refaire cette mesure sur les postes de l'organisation, ainsi que la matrice réseau du logiciel.",
  "The IT kit provides the command for repeating this measurement on the organisation's workstations, together with the software's network matrix.",
  "El kit de informática facilita el comando para repetir esta medición en los puestos de la organización, así como la matriz de red del software.",
  "Das IT-Kit enthält den Befehl, mit dem sich diese Messung auf den Arbeitsplätzen der Organisation wiederholen lässt, sowie die Netzwerkmatrix der Software.")
 + more(N + '/securite/informatique/', ("Kit informatique", "IT kit", "Kit de informática", "IT-Kit")))

body += section('confiance',
 ("Chaîne de confiance des modèles", "Chain of trust for models", "Cadena de confianza de los modelos", "Vertrauenskette der Modelle"),
 ("Un modèle d'IA est un fichier : il peut être remplacé ou modifié. NOLVOR contrôle chaque modèle avant de le charger.",
  "An AI model is a file: it can be replaced or altered. NOLVOR checks every model before loading it.",
  "Un modelo de IA es un archivo: puede sustituirse o modificarse. NOLVOR comprueba cada modelo antes de cargarlo.",
  "Ein KI-Modell ist eine Datei: Sie kann ersetzt oder verändert werden. NOLVOR prüft jedes Modell vor dem Laden."),
 ul([
  ("Les modèles NOLVOR sont signés en Ed25519.", "NOLVOR models are signed with Ed25519.", "Los modelos de NOLVOR están firmados con Ed25519.", "NOLVOR-Modelle sind mit Ed25519 signiert."),
  ("Les modèles publics tels que Whisper sont vérifiés au moyen d'une liste fermée d'empreintes SHA-256.", "Public models such as Whisper are verified against a closed list of SHA-256 fingerprints.", "Los modelos públicos como Whisper se verifican con una lista cerrada de huellas SHA-256.", "Öffentliche Modelle wie Whisper werden anhand einer geschlossenen Liste von SHA-256-Fingerabdrücken geprüft."),
  ("Tout autre fichier est refusé ; un fichier modifié d'un seul octet l'est aussi.", "Any other file is refused, as is a file altered by a single byte.", "Cualquier otro archivo se rechaza, igual que un archivo modificado en un solo byte.", "Jede andere Datei wird abgelehnt, ebenso eine um ein einziges Byte veränderte Datei."),
  ("La contre-signature par l'organisation, avec une clé qui ne quitte pas ses locaux, est en développement.", "Counter-signature by the organisation, with a key that never leaves its premises, is in development.", "La contrafirma por parte de la organización, con una clave que no sale de sus instalaciones, está en desarrollo.", "Die Gegensignatur durch die Organisation, mit einem Schlüssel, der ihre Räume nie verlässt, ist in Entwicklung."),
 ]) + more(N + '/modeles/', ("Validation par l'organisation, étape par étape", "Validation by the organisation, step by step", "Validación por la organización, paso a paso", "Validierung durch die Organisation, Schritt für Schritt")))

body += section('modeles',
 ("Modèles : Whisper et Vox Caladrii", "Models: Whisper and Vox Caladrii", "Modelos: Whisper y Vox Caladrii", "Modelle: Whisper und Vox Caladrii"),
 ("NOLVOR exécute des modèles ouverts reconnus et ses propres modèles spécialisés, Vox Caladrii, entraînés sur un vocabulaire métier.",
  "NOLVOR runs recognised open models and its own specialised models, Vox Caladrii, trained on a professional vocabulary.",
  "NOLVOR ejecuta modelos abiertos reconocidos y sus propios modelos especializados, Vox Caladrii, entrenados con un vocabulario profesional.",
  "NOLVOR führt anerkannte offene Modelle und eigene spezialisierte Modelle aus, Vox Caladrii, die auf einem Fachvokabular trainiert sind."),
 table([("Modèle", "Model", "Modelo", "Modell"), ("Origine et licence", "Origin and licence", "Origen y licencia", "Herkunft und Lizenz"), ("Langues", "Languages", "Idiomas", "Sprachen"), ("Contrôle", "Check", "Control", "Prüfung")], [
  [("Whisper (plusieurs tailles)", "Whisper (several sizes)", "Whisper (varios tamaños)", "Whisper (mehrere Größen)"), ("OpenAI, licence MIT", "OpenAI, MIT licence", "OpenAI, licencia MIT", "OpenAI, MIT-Lizenz"), ("Près de 100 langues, qualité variable selon la langue", "Nearly 100 languages, quality varies by language", "Cerca de 100 idiomas, calidad variable según el idioma", "Fast 100 Sprachen, Qualität je nach Sprache unterschiedlich"), ("Empreinte SHA-256, liste fermée", "SHA-256 fingerprint, closed list", "Huella SHA-256, lista cerrada", "SHA-256-Fingerabdruck, geschlossene Liste")],
  [("Vox Caladrii FR", "Vox Caladrii FR", "Vox Caladrii FR", "Vox Caladrii FR"), ("NOLVOR, issu de Parakeet (NVIDIA, licence CC BY 4.0)", "NOLVOR, derived from Parakeet (NVIDIA, CC BY 4.0 licence)", "NOLVOR, derivado de Parakeet (NVIDIA, licencia CC BY 4.0)", "NOLVOR, abgeleitet von Parakeet (NVIDIA, Lizenz CC BY 4.0)"), ("Français, vocabulaire de la radiologie", "French, radiology vocabulary", "Francés, vocabulario de radiología", "Französisch, Vokabular der Radiologie"), ("Signature Ed25519", "Ed25519 signature", "Firma Ed25519", "Ed25519-Signatur")],
  [("Vox Caladrii DE, EN", "Vox Caladrii DE, EN", "Vox Caladrii DE, EN", "Vox Caladrii DE, EN"), ("NOLVOR", "NOLVOR", "NOLVOR", "NOLVOR"), ("Allemand, anglais", "German, English", "Alemán, inglés", "Deutsch, Englisch"), ("En développement", "In development", "En desarrollo", "In Entwicklung")],
 ]) + B('p',
  "Les modèles Vox Caladrii sont élaborés sans aucune donnée de patient et évalués sur des phrases absentes de leur entraînement. Ils transcrivent un vocabulaire ; ils n'interprètent pas le contenu dicté.",
  "Vox Caladrii models are developed without any patient data and evaluated on sentences absent from their training. They transcribe a vocabulary; they do not interpret the dictated content.",
  "Los modelos Vox Caladrii se elaboran sin ningún dato de pacientes y se evalúan con frases ausentes de su entrenamiento. Transcriben un vocabulario; no interpretan el contenido dictado.",
  "Vox-Caladrii-Modelle werden ohne jegliche Patientendaten entwickelt und anhand von Sätzen bewertet, die nicht in ihrem Training vorkommen. Sie transkribieren ein Vokabular; den diktierten Inhalt interpretieren sie nicht.")
 + B('p',
  "NOLVOR est compatible avec les modèles Whisper ; il n'est ni édité ni approuvé par OpenAI. Whisper est une marque d'OpenAI.",
  "NOLVOR is compatible with Whisper models; it is neither published nor endorsed by OpenAI. Whisper is a trademark of OpenAI.",
  "NOLVOR es compatible con los modelos Whisper; no está publicado ni avalado por OpenAI. Whisper es una marca de OpenAI.",
  "NOLVOR ist kompatibel mit Whisper-Modellen; es wird weder von OpenAI herausgegeben noch unterstützt. Whisper ist eine Marke von OpenAI.", 'note')
 + B('h3', "Vox Caladrii", "Vox Caladrii", "Vox Caladrii", "Vox Caladrii")
 + B('p',
  "Vox Caladrii est le modèle de reconnaissance vocale de NOLVOR entraîné sur le vocabulaire de la radiologie : il transforme la voix en texte. Ses fiches, l'origine de ses données, sa méthode d'évaluation et ses résultats sont publiés sur son propre site.",
  "Vox Caladrii is NOLVOR's speech recognition model trained on the vocabulary of radiology: it turns voice into text. Its model cards, the provenance of its data, its evaluation method and its results are published on its own site.",
  "Vox Caladrii es el modelo de reconocimiento de voz de NOLVOR entrenado con el vocabulario de la radiología: convierte la voz en texto. Sus fichas, el origen de sus datos, su método de evaluación y sus resultados se publican en su propio sitio.",
  "Vox Caladrii ist das auf das Vokabular der Radiologie trainierte Spracherkennungsmodell von NOLVOR: Es wandelt Sprache in Text um. Seine Modellkarten, die Herkunft seiner Daten, seine Bewertungsmethode und seine Ergebnisse sind auf seiner eigenen Website veröffentlicht.")
 + more('https://caladrii.com/', ("Vox Caladrii : fiches, données, évaluation sur caladrii.com", "Vox Caladrii: model cards, data and evaluation on caladrii.com", "Vox Caladrii: fichas, datos y evaluación en caladrii.com", "Vox Caladrii: Modellkarten, Daten und Bewertung auf caladrii.com")))

body += section('langues',
 ("Langues", "Languages", "Idiomas", "Sprachen"),
 ("Le logiciel et ses sites sont proposés en quatre langues : français, anglais, espagnol et allemand. La langue de dictée dépend du modèle chargé.",
  "The software and its sites are available in four languages: French, English, Spanish and German. The dictation language depends on the model loaded.",
  "El software y sus sitios están disponibles en cuatro idiomas: francés, inglés, español y alemán. El idioma de dictado depende del modelo cargado.",
  "Die Software und ihre Websites sind in vier Sprachen verfügbar: Französisch, Englisch, Spanisch und Deutsch. Die Diktiersprache hängt vom geladenen Modell ab."),
 ul([
  ("Whisper couvre près de 100 langues, avec une qualité variable selon la langue.", "Whisper covers nearly 100 languages, with quality that varies by language.", "Whisper cubre cerca de 100 idiomas, con una calidad variable según el idioma.", "Whisper deckt fast 100 Sprachen ab, mit je nach Sprache unterschiedlicher Qualität."),
  ("En français, la ponctuation dictée est transcrite : « point », « virgule », « à la ligne ».", "In French, dictated punctuation is transcribed: “point”, “virgule”, “à la ligne”.", "En francés, la puntuación dictada se transcribe: «point», «virgule», «à la ligne».", "Im Französischen wird diktierte Interpunktion transkribiert: „point“, „virgule“, „à la ligne“."),
  ("Vox Caladrii existe en français ; les versions allemande et anglaise sont en développement.", "Vox Caladrii exists in French; the German and English versions are in development.", "Vox Caladrii existe en francés; las versiones alemana e inglesa están en desarrollo.", "Vox Caladrii gibt es auf Französisch; die deutsche und die englische Version sind in Entwicklung."),
 ]))

body += section('donnees',
 ("Sécurité des données", "Data security", "Seguridad de los datos", "Datensicherheit"),
 ("La protection la plus sûre d'une donnée consiste à ne pas la produire. Rien n'est conservé par défaut.",
  "The surest protection for data is not to generate it. Nothing is retained by default.",
  "La protección más segura de un dato consiste en no generarlo. Nada se conserva por defecto.",
  "Der sicherste Schutz von Daten besteht darin, sie gar nicht erst zu erzeugen. Standardmäßig wird nichts aufbewahrt."),
 ul([
  ("L'audio est traité en mémoire.", "Audio is processed in memory.", "El audio se procesa en memoria.", "Das Audio wird im Arbeitsspeicher verarbeitet."),
  ("L'historique des dictées est désactivé et verrouillé dans l'édition sans réseau.", "Dictation history is disabled and locked in the offline edition.", "El historial de dictados está desactivado y bloqueado en la edición sin red.", "Der Diktatverlauf ist in der Offline-Edition deaktiviert und gesperrt."),
  ("Le journal technique local ne contient jamais le texte dicté : seulement des durées, le nom du modèle et le nombre de caractères.", "The local technical log never contains the dictated text: only durations, the model name and the number of characters.", "El registro técnico local nunca contiene el texto dictado: solo duraciones, el nombre del modelo y el número de caracteres.", "Das lokale technische Protokoll enthält niemals den diktierten Text: nur Dauern, den Modellnamen und die Zeichenzahl."),
  ("Le texte passe par le presse-papiers de Windows avec les marqueurs qui l'excluent de l'historique, de la synchronisation cloud et des logiciels de surveillance du presse-papiers ; il est effacé une seconde après le dernier collage. Un mode de saisie par frappe directe, sans presse-papiers, est aussi disponible.", "The text goes through the Windows clipboard with the markers that exclude it from clipboard history, cloud sync and clipboard-monitoring software; it is cleared one second after the last paste. A direct typing mode, without the clipboard, is also available.", "El texto pasa por el portapapeles de Windows con los marcadores que lo excluyen del historial, de la sincronización en la nube y de los programas que vigilan el portapapeles; se borra un segundo después del último pegado. También existe un modo de escritura directa, sin portapapeles.", "Der Text läuft über die Windows-Zwischenablage, mit den Markierungen, die ihn vom Verlauf, von der Cloud-Synchronisierung und von Überwachungsprogrammen ausschließen; er wird eine Sekunde nach dem letzten Einfügen gelöscht. Ein direkter Tippmodus ohne Zwischenablage ist ebenfalls verfügbar."),
  ("Le contenu n'est pas interprété : NOLVOR écrit ce qui est dicté. Il ne résume pas, ne classe pas, ne suggère rien et ne prend aucune décision.", "The content is not interpreted: NOLVOR writes what is dictated. It does not summarise, classify, suggest anything or take any decision.", "El contenido no se interpreta: NOLVOR escribe lo que se dicta. No resume, no clasifica, no sugiere nada ni toma ninguna decisión.", "Der Inhalt wird nicht interpretiert: NOLVOR schreibt, was diktiert wird. Es fasst nicht zusammen, klassifiziert nicht, schlägt nichts vor und trifft keine Entscheidung."),
 ]) + more(N + '/securite/', ("Sécurité et conformité sur nolvor.com", "Security and compliance on nolvor.com", "Seguridad y cumplimiento en nolvor.com", "Sicherheit und Compliance auf nolvor.com")))

body += section('methode',
 ("Méthode : chaque affirmation avec son moyen de contrôle", "Method: every statement with its means of verification", "Método: cada afirmación con su medio de comprobación", "Methode: jede Aussage mit ihrem Prüfweg"),
 ("Une valeur isolée de ses conditions de mesure n'a plus la même signification. Les mesures sont donc publiées avec leur méthode et leurs conditions, pour être refaites par un tiers.",
  "A value separated from its measurement conditions no longer means the same thing. Measurements are therefore published with their method and conditions, so that a third party can repeat them.",
  "Un valor aislado de sus condiciones de medición ya no significa lo mismo. Por eso las mediciones se publican con su método y sus condiciones, para que un tercero pueda repetirlas.",
  "Ein Wert ohne seine Messbedingungen hat nicht mehr dieselbe Bedeutung. Messungen werden deshalb mit Methode und Bedingungen veröffentlicht, damit Dritte sie wiederholen können."),
 ul([
  ("Flux réseau : relevé de toutes les connexions et résolutions DNS du programme, avec la commande fournie pour le refaire.", "Network flows: a record of all the program's connections and DNS resolutions, with the command supplied to repeat it.", "Flujos de red: registro de todas las conexiones y resoluciones DNS del programa, con el comando para repetirlo.", "Netzwerkflüsse: Erfassung aller Verbindungen und DNS-Auflösungen des Programms, mit dem Befehl zur Wiederholung."),
  ("Modèles : empreinte et signature contrôlables par le service informatique avant tout chargement.", "Models: fingerprint and signature that IT can check before any loading.", "Modelos: huella y firma comprobables por el departamento de informática antes de cualquier carga.", "Modelle: Fingerabdruck und Signatur, die die IT vor jedem Laden prüfen kann."),
  ("Taux de reconnaissance : mesuré sur des jeux de test gelés, avec des phrases absentes de l'entraînement ; les erreurs sont classées par type.", "Recognition rate: measured on frozen test sets, with sentences absent from training; errors are classified by type.", "Tasa de reconocimiento: medida con conjuntos de prueba congelados, con frases ausentes del entrenamiento; los errores se clasifican por tipo.", "Erkennungsrate: gemessen an eingefrorenen Testsätzen, mit Sätzen, die nicht im Training vorkommen; Fehler werden nach Typ klassifiziert."),
  ("Silences : les modèles de type Whisper peuvent produire du texte inventé à partir d'un silence ou d'un bruit. NOLVOR détecte la parole et ne transmet au modèle que les passages parlés, ce qui réduit fortement ce risque sans le supprimer.", "Silences: Whisper-type models can produce invented text from silence or noise. NOLVOR detects speech and passes only the spoken passages to the model, which greatly reduces this risk without eliminating it.", "Silencios: los modelos de tipo Whisper pueden producir texto inventado a partir de un silencio o de un ruido. NOLVOR detecta el habla y solo transmite al modelo los pasajes hablados, lo que reduce mucho este riesgo sin eliminarlo.", "Stille: Modelle vom Typ Whisper können aus Stille oder Geräuschen erfundenen Text erzeugen. NOLVOR erkennt Sprache und übergibt dem Modell nur die gesprochenen Passagen, was dieses Risiko stark verringert, ohne es zu beseitigen."),
  ("Relecture : aucun modèle n'est parfait. Le texte doit toujours être relu et validé par l'utilisateur avant usage.", "Review: no model is perfect. The text must always be reviewed and validated by the user before use.", "Revisión: ningún modelo es perfecto. El usuario debe siempre revisar y validar el texto antes de usarlo.", "Durchsicht: Kein Modell ist perfekt. Der Text muss vor der Verwendung stets vom Nutzer gelesen und bestätigt werden."),
 ]) + B('p',
  "NOLVOR est un outil de saisie de texte par la voix. Il ne fournit aucune information à visée diagnostique ou thérapeutique.",
  "NOLVOR is a voice text-entry tool. It provides no information for diagnostic or therapeutic purposes.",
  "NOLVOR es una herramienta de introducción de texto por voz. No proporciona ninguna información con fines diagnósticos o terapéuticos.",
  "NOLVOR ist ein Werkzeug zur Texteingabe per Sprache. Es liefert keine Informationen zu diagnostischen oder therapeutischen Zwecken.", 'note'))


NOTES = [
 ('verifier-dictee-hors-ligne', ("Sécurité", "Security", "Seguridad", "Sicherheit"),
  ("Vérification de l'absence de flux sortants d'un logiciel de dictée", "Verifying the absence of outbound flows in dictation software", "Verificación de la ausencia de flujos salientes en un software de dictado", "Nachweis fehlender ausgehender Verbindungen bei einer Diktiersoftware"),
  ("Cinq contrôles : réseau, pare-feu, DNS, presse-papiers et traces sur le disque.", "Five checks: network, firewall, DNS, clipboard and traces on disk.", "Cinco controles: red, cortafuegos, DNS, portapapeles y rastros en disco.", "Fünf Prüfungen: Netzwerk, Firewall, DNS, Zwischenablage und Spuren auf der Festplatte.")),
 ('signer-modele-ia', ("Chaîne de confiance", "Chain of trust", "Cadena de confianza", "Vertrauenskette"),
  ("Signature des modèles d'IA : principes et mise en œuvre", "Signing AI models: principles and implementation", "Firma de modelos de IA: principios y aplicación", "Signieren von KI-Modellen: Grundsätze und Umsetzung"),
  ("Empreinte, signature et vérification préalable au chargement.", "Fingerprint, signature and verification prior to loading.", "Huella, firma y verificación previa a la carga.", "Fingerabdruck, Signatur und Prüfung vor dem Laden.")),
 ('mesurer-taux-erreur', ("Mesure", "Measurement", "Medición", "Messung"),
  ("Mesure du taux d'erreur d'une dictée sur la voix de l'utilisateur", "Measuring the error rate of dictation on the user's own voice", "Medición de la tasa de error de un dictado con la voz del usuario", "Messung der Fehlerrate eines Diktats mit der Stimme des Nutzers"),
  ("Une méthode rigoureuse, applicable en quelques heures sur un corpus propre à l'utilisateur.", "A rigorous method, applicable in a few hours on the user's own corpus.", "Un método riguroso, aplicable en unas horas con un corpus propio del usuario.", "Eine strenge Methode, in wenigen Stunden auf ein eigenes Korpus des Nutzers anwendbar.")),
 ('whisper-silence', ("Modèles", "Models", "Modelos", "Modelle"),
  ("Hallucinations de Whisper en l'absence de parole : mécanisme et mesures de réduction du risque", "Whisper hallucinations in the absence of speech: mechanism and risk-reduction measures", "Alucinaciones de Whisper en ausencia de habla: mecanismo y medidas de reducción del riesgo", "Whisper-Halluzinationen ohne Sprache: Mechanismus und Maßnahmen zur Risikominderung"),
  ("État des connaissances et mesures de protection.", "State of knowledge and protective measures.", "Estado de los conocimientos y medidas de protección.", "Wissensstand und Schutzmaßnahmen.")),
]

def notes_list():
    out = ''
    for slug, cat, t, d in NOTES:
        out += '<h3><a href="/notes/%s/">%s</a></h3>' % (slug, S(*t)) + B('p', *d)
    return out

FRENOTE = ("Les notes sont publiées en français et en anglais.", "The notes are published in English and French.", "Las notas se publican en inglés y en francés.", "Die Notizen erscheinen auf Englisch und Französisch.")

body += section('notes',
 ("Notes techniques", "Technical notes", "Notas técnicas", "Technische Notizen"),
 ("Retours d'expérience et méthodes, publiés à l'usage de tous.", "Lessons learned and methods, published for general use.", "Experiencias y métodos, publicados para uso de todos.", "Erfahrungen und Methoden, zur allgemeinen Verwendung veröffentlicht."),
 notes_list() + B('p', *FRENOTE, cls='note'))

body += '''  </div>
</div>
'''

ctx = dict(v=V, nav=nav, path='/', title='NOLVOR Labs — architecture, measurements and method',
           desc='NOLVOR Labs: the technical side of NOLVOR. Architecture with no server, zero network proven by measurement, chain of trust for models, Vox Caladrii, method.')
open(OUT + '/index.html', 'w', encoding='utf-8').write(HEAD % ctx + body + FOOT % ctx)

ctx404 = dict(ctx, path='/404.html', title='Page not found — NOLVOR Labs')
b404 = '<div class="w page-head"><div class="crumbs"><a href="/">NOLVOR Labs</a> / 404</div><h1 class="serif">' + S('Page introuvable.', 'Page not found.', 'Página no encontrada.', 'Seite nicht gefunden.') + '</h1><p style="margin-top:28px"><a class="pill light" href="/">' + S("Retour à l'accueil", 'Back to home', 'Volver al inicio', 'Zurück zur Startseite') + '</a></p></div>\n'
open(OUT + '/404.html', 'w', encoding='utf-8').write(HEAD % ctx404 + b404 + FOOT % ctx404)
print('ok', len(HEAD % ctx + body + FOOT % ctx))


# ---------- Notes techniques (français et anglais), reprises de l'ancien emplacement et signées NOLVOR Labs ----------
import os
NSRC = '/home/claude/notes_src/notes'
HEAD2 = HEAD.replace('data-langs="en fr es de"', 'data-langs="en fr"').replace(
    '</style>', '.prose section h2{margin-top:46px}.prose section h2:first-child{margin-top:0}.prose pre{font-family:var(--mono,monospace);font-size:13px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);color:#E6EDF3;padding:16px 18px;border-radius:10px;overflow-x:auto;margin:14px 0}.prose .formula{font-family:var(--disp,serif);font-size:24px;text-align:center;padding:20px;border:1px solid rgba(255,255,255,.14);border-radius:12px;margin:18px 0}.prose .src{margin-top:34px;padding-top:16px;border-top:1px solid rgba(255,255,255,.14);font-size:14.5px;color:#9AA6B6}.prose h3 a{color:inherit}.liens{position:sticky;top:96px;align-self:start;display:flex;flex-direction:column;gap:2px;font-size:13.5px}.liens a{text-decoration:none;color:var(--dim);padding:6px 0 6px 14px;border-left:2px solid var(--line)}.liens a:hover{color:var(--tx);border-left-color:var(--sky)}@media (max-width:900px){.liens{position:static;margin-bottom:24px}}</style>')
REWRITE = [
 ("Cette configuration est celle que NiderLabs recommande", "Cette configuration est celle que NOLVOR Labs recommande"),
 ("This is the configuration NiderLabs recommends", "This is the configuration NOLVOR Labs recommends"),
 ("les modèles de NiderLabs sont signés", "les modèles NOLVOR sont signés"),
 ("NiderLabs models are signed", "NOLVOR models are signed"),
]
def note_page(slug, cat, t, d):
    s = open('%s/%s/index.html' % (NSRC, slug), encoding='utf-8').read()
    head = s[s.index('<div class="w page-head">'):s.index('<div class="w article-wrap"')]
    art = s[s.index('<article'):s.index('</article>')]
    art = art[art.index('>') + 1:]
    for a, b in REWRITE:
        art = art.replace(a, b); head = head.replace(a, b)
    assert 'NiderLabs' not in art and 'NiderLabs' not in head and 'niderlabs' not in art, slug
    head = re.sub(r'<div class="crumbs">[\s\S]*?</div>', '<div class="crumbs"><a href="/">NOLVOR Labs</a> / <a href="/notes/">Notes</a> / ' + S(*cat)[:0] + '<span data-fr>%s</span><span data-en>%s</span></div>' % (cat[0], cat[1]), head, count=1)
    head = head.replace('<h1>', '<h1 class="serif">', 1)
    desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    others = ''.join('<a href="/notes/%s/"><span data-fr>%s</span><span data-en>%s</span></a>' % (x[0], x[2][0], x[2][1]) for x in NOTES if x[0] != slug)
    page = HEAD2 % dict(ctx, path='/notes/%s/' % slug, title=t[1] + ' — NOLVOR Labs', desc=desc) + head + \
        '<div class="layout">\n  <nav class="liens" aria-label="Notes">' + others + '</nav>\n  <div class="prose"><section class="reveal">\n' + art + '\n</section></div>\n</div>\n' + FOOT % ctx
    os.makedirs('%s/notes/%s' % (OUT, slug), exist_ok=True)
    open('%s/notes/%s/index.html' % (OUT, slug), 'w', encoding='utf-8').write(page)

for n in NOTES:
    note_page(*n)

idx = '<div class="w page-head"><div class="crumbs"><a href="/">NOLVOR Labs</a> / Notes</div><h1 class="serif"><span data-fr>Notes techniques</span><span data-en>Technical notes</span></h1><p class="lead" data-fr>Retours d\'expérience et méthodes, publiés à l\'usage de tous.</p><p class="lead" data-en>Lessons learned and methods, published for general use.</p></div>\n<div class="layout"><nav class="liens" aria-label="Notes"><a href="/">NOLVOR Labs</a></nav><div class="prose"><section class="reveal">' + \
    ''.join('<h3><a href="/notes/%s/"><span data-fr>%s</span><span data-en>%s</span></a></h3><p data-fr>%s</p><p data-en>%s</p>' % (x[0], x[2][0], x[2][1], x[3][0], x[3][1]) for x in NOTES) + '</section></div></div>\n'
os.makedirs(OUT + '/notes', exist_ok=True)
open(OUT + '/notes/index.html', 'w', encoding='utf-8').write(HEAD2 % dict(ctx, path='/notes/', title='Technical notes — NOLVOR Labs', desc='Technical notes from NOLVOR Labs: verifying outbound flows, signing AI models, measuring an error rate, Whisper and silence.') + idx + FOOT % ctx)
urls = ['/', '/notes/'] + ['/notes/%s/' % x[0] for x in NOTES]
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('  <url><loc>https://labs.nolvor.com%s</loc><lastmod>2026-12-23</lastmod></url>\n' % u for u in urls) + '</urlset>\n')
print('notes ok')
