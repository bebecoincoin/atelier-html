#!/usr/bin/env python3
"""Assemble index.html from app.html + lecons.txt + nouvelles.txt."""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(D, f), encoding='utf-8').read()

ORDER = [
 ('Avant de commencer', ['web', 'outils', 'premiere-balise']),
 ('Les bases', ['premiere-page', 'balises-attributs', 'arbre', 'document', 'espaces-blocs']),
 ('Le texte', ['titres', 'mise-en-valeur', 'citations', 'entites']),
 ('Liens et chemins', ['chemins', 'liens']),
 ('Images et médias', ['images', 'images-responsives', 'medias']),
 ('Listes et tableaux', ['listes', 'tableaux']),
 ('Formulaires', ['formulaires', 'champs', 'validation', 'envoi']),
 ('Sémantique', ['structure-semantique', 'div-span', 'interactifs']),
 ('Accessibilité', ['accessibilite', 'clavier-aria']),
 ('Métadonnées', ['head-seo']),
 ('Aller plus loin', ['css', 'javascript', 'bonnes-pratiques', 'mettre-en-ligne']),
 ('Projet final', ['projet-final']),
]
TITLES = {'premiere-page': 'Le squelette d\'une page'}
RETENIR = {
'premiere-page': ['`<!DOCTYPE html>` en toute première ligne.', '`<html lang="fr">` contient `<head>` (invisible) et `<body>` (affiché).', '`<title>` est le texte de l\'onglet.', 'Une page = un fichier texte qui finit par `.html`.'],
'balises-attributs': ['Élément = balise ouvrante + contenu + balise fermante.', 'Les attributs s\'écrivent `nom="valeur"` dans la balise ouvrante.', 'Les éléments vides (`<br>`, `<img>`, `<input>`) n\'ont pas de fermeture.', 'Les commentaires `<!-- -->` restent visibles dans le code source.'],
'document': ['`<meta charset="utf-8">` en premier dans le `<head>`.', 'La balise viewport est indispensable pour les mobiles.', 'Un `<title>` précis et unique par page.', '`lang` aide les lecteurs d\'écran et les traducteurs.'],
'titres': ['Un seul `<h1>` par page.', 'Les titres forment un plan : pas de niveau sauté.', 'On choisit le niveau pour le sens, la taille se règle en CSS.'],
'mise-en-valeur': ['`<strong>` pour l\'importance, `<em>` pour l\'insistance.', '`<sub>`, `<sup>`, `<code>`, `<kbd>`, `<mark>`, `<del>`, `<ins>` ont chacun un sens précis.', 'Jamais de balise choisie pour son seul style.'],
'citations': ['`<blockquote>` en bloc, `<q>` dans la phrase.', '`<cite>` = titre d\'une œuvre.', '`<abbr title="…">` pour les abréviations.', '`<pre>` conserve espaces et retours à la ligne.'],
'entites': ['`&lt;`, `&gt;` et `&amp;` pour afficher `<`, `>` et `&`.', '`&nbsp;` empêche une coupure de ligne.', 'Avec UTF-8, accents et symboles se tapent directement.'],
'liens': ['`<a href="…">` : absolu, relatif, ancre `#id`, `mailto:`, `tel:`.', '`target="_blank"` toujours avec `rel="noopener"`.', 'Un texte de lien qui dit où il mène, jamais « cliquez ici ».'],
'images': ['`alt` est obligatoire ; vide pour une image décorative.', '`width` et `height` évitent les sauts de mise en page.', '`<figure>` + `<figcaption>` pour une image légendée.', 'JPEG photos, PNG transparence, SVG logos, WebP/AVIF légers.'],
'medias': ['`controls` pour afficher les commandes.', 'Plusieurs `<source>` : le navigateur prend le premier format compatible.', '`<track>` pour les sous-titres.', 'Le SVG se dessine directement dans le HTML.'],
'listes': ['`<ul>` sans ordre, `<ol>` numérotée, `<dl>` de définitions.', 'Seuls des `<li>` dans `<ul>` et `<ol>`.', 'Une sous-liste se place dans un `<li>`.'],
'tableaux': ['Les tableaux sont pour les données, jamais pour la mise en page.', '`<caption>`, `<thead>`, `<tbody>`, `<th scope>`.', '`colspan` et `rowspan` fusionnent des cellules.'],
'formulaires': ['Chaque champ a un `<label>` relié par `for` et `id`.', 'Sans `name`, un champ n\'est pas envoyé.', 'Un `placeholder` ne remplace pas un label.'],
'champs': ['Le `type` d\'un input change son comportement et le clavier mobile.', 'Radios d\'un groupe : même `name`.', '`<fieldset>` + `<legend>` regroupent des champs.'],
'validation': ['`required`, `minlength`, `min`, `max`, `pattern`, `type`.', '`autocomplete` aide à remplir.', 'Le serveur doit toujours revérifier.'],
'structure-semantique': ['`header`, `nav`, `main`, `article`, `section`, `aside`, `footer`.', 'Un seul `<main>` par page.', 'La sémantique aide l\'accessibilité et le référencement.'],
'div-span': ['`<div>` (bloc) et `<span>` (en ligne) n\'ont pas de sens.', '`class` se réutilise, `id` est unique.', '`data-*` stocke tes propres informations.'],
'interactifs': ['`<details>`/`<summary>` : un bloc dépliable sans JavaScript.', '`<time datetime>` pour les dates.', '`<progress>` pour un avancement, `<meter>` pour une mesure.'],
'accessibilite': ['Le bon élément natif d\'abord : `<button>`, `<a>`, `<label>`.', 'Alt, labels, titres logiques, `lang`, contraste.', 'ARIA seulement quand le HTML ne suffit pas.'],
'head-seo': ['`description` : le résumé dans les résultats de recherche.', 'Open Graph (`og:`) : l\'aperçu sur les réseaux.', 'Favicon avec `<link rel="icon">`.', 'Le meilleur SEO : un contenu utile et un HTML propre.'],
'css': ['Une règle = sélecteur + déclarations.', '`.classe`, `#id`, `balise`.', 'Modèle de boîte : contenu, padding, border, margin.', '`display: flex` pour aligner.'],
'javascript': ['`<\\script>` avant `</body>` ou avec `defer`.', '`querySelector`, `addEventListener`, `textContent`.', '`console.log` pour comprendre ce qui se passe.'],
'bonnes-pratiques': ['Minuscules, guillemets doubles, indentation.', 'Plus de `<center>`, `<font>`, `<marquee>`.', 'F12 et le validateur pour déboguer.'],
'projet-final': ['Tu sais structurer une page complète.', 'Continue avec le CSS (flexbox, grid, responsive) puis le JavaScript.', 'MDN Web Docs reste ta référence.'],
}

def chunks(txt):
    out = {}
    for ch in re.split(r'^=== ', txt, flags=re.M)[1:]:
        head, body = ch.split('\n', 1)
        cid, mod, title = [s.strip() for s in head.split('|')]
        out[cid] = (title, body.rstrip('\n'))
    return out

allc = chunks(rd('lecons.txt')); allc.update(chunks(rd('nouvelles.txt')))
parts = []
for mod, ids in ORDER:
    for cid in ids:
        title, body = allc.pop(cid)
        title = TITLES.get(cid, title)
        if '--- retenir' not in body and cid in RETENIR:
            body += '\n--- retenir\n' + '\n'.join('- ' + x for x in RETENIR[cid])
        parts.append(f'=== {cid} | {mod} | {title}\n{body}\n')
assert not allc, allc
lessons = '\n'.join(parts)
assert not re.search(r'<script|</script', lessons, re.I), 'escape script tags as <\\script'
# make retenir code with <script> safe too
html = rd('app.html').replace('@@LECONS@@', lessons)
open(os.path.join(D, '..', 'index.html'), 'w', encoding='utf-8').write(html)
print('ok', len(parts), 'lecons', len(html), 'octets')
