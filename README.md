# Atelier HTML

Une formation complète pour apprendre le HTML de zéro, avec un éditeur et un aperçu en direct dans la page.

**Ouvrir le cours : https://bebecoincoin.github.io/atelier-html/**

- 34 leçons en 12 modules, du fonctionnement du web jusqu'à la mise en ligne d'un site
- un exercice corrigé automatiquement dans chaque leçon, un encadré « À retenir » et une question éclair
- un éditeur de code avec coloration, fermeture automatique des balises et abréviations (`ul` puis Tab, `!` puis Tab)
- un aperçu en direct, une console et un onglet Problèmes qui signale les erreurs
- une référence de 101 balises, un glossaire, un mémo, un bac à sable et un examen final

La progression est enregistrée dans le navigateur de chaque personne.

## Utiliser hors ligne

Télécharge le dépôt (bouton **Code**, puis **Download ZIP**) et ouvre `index.html` dans ton navigateur.

## Modifier le cours

`index.html` est généré à partir du dossier `src/` :

- `src/app.html` : l'interface et le code JavaScript
- `src/lecons.txt` et `src/nouvelles.txt` : le texte des leçons
- `src/build.py` : l'ordre des leçons et les encadrés « À retenir »

Après une modification, lance `python3 src/build.py` pour régénérer `index.html`.
