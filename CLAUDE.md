# Encyclopédie des mouvements de montres historiques

Site personnel d'Arnaud. But : la liste des mouvements année par année avec les montres équipées, puis pour chaque mouvement le schéma d'assemblage, la liste des pièces et leurs dimensions. Priorité à la France et à la Savoie, avant les grands calibres mondiaux. Répondre en français, sur un ton factuel.

## Commandes
- Site : `python serveur.py` (Windows : `py serveur.py`), puis http://localhost:8000. Python 3.8+, aucune dépendance. Autre port : `python serveur.py 8001`.
- Régénérer les données après une modification de `source/` : `python source/donnees.py`. Le script s'arrête sur une erreur si un identifiant est en double ou si un numéro de pièce est inconnu.

## Structure
- `source/donnees.py` : premiers calibres, repères historiques (`EV`), nomenclature des pièces (`N`, format `numéro|nom|rôle`). Lance aussi les modules suivants et écrit `site/*.json`.
- `source/lot2.py` : France et Savoie (Lorsa, Femga, Jeambrun, Parrenin...). `NOMS2` complète la nomenclature, `TODO2` liste les calibres repérés sans fiche.
- `source/montres.py` : `MONTRES`, montres équipées par calibre, et leurs calibres ajoutés. `S` contient les sources.
- `source/lot4.py` : fabricants français depuis 1945 (Parrenin, Cattin, Montres Esperanto, Montrelec, Isa...), dates et repères `EV4`.
- `source/cotes.py` : `Q`, cotes des pièces par calibre.
- `site/index.html` : toute l'interface (HTML, CSS, JavaScript sans bibliothèque). `site/*.json` est généré : ne pas le modifier à la main.
- `ajouts/ajouts.json`, `ajouts/images/` : ce qu'Arnaud saisit dans les formulaires, fusionné à l'affichage par `fusion()` dans `index.html`. Ses valeurs l'emportent sur celles de `source/`.
- `serveur.py` : sert le site en local et remplace la base et l'envoi d'images de claude.ai (`window.claude.use('db')` et `('assets')`).

## Modèle de données
- Calibre : `id, nom, fab, pays, lieu, y0, y1, an` (dates en toutes lettres), `cert` (a : années sourcées, b : période ou date approchée, c : inconnue), `typ, src, lig, d, dim, h` (mm), `f` (alternances/h), `hz, r` (rubis), `pr` (h), `fn, ech, choc, hist, note`.
- `m` : montres, `[nom, année ou période, source, lien]`. `p` : numéros de pièces.
- `q` : cotes par numéro de pièce. `D` diamètre, `T` diamètre du trou, `H` hauteur, `E` épaisseur, `L` longueur, `F` filetage (mm), `Z` nombre de dents, `B` code de pierre tel qu'imprimé, `M` matière, `note`.
- Ajouts : `calibres/{id}` (champs remplacés, `img`), `montres/{id}` (`cal, nom, an, src, url`), `pieces/{calibre}~{numéro, / remplacé par _}` (`cal, n`, cotes, `src, url, note, img`).
- Adresses : `#lip-r184` (mouvement), `#piece-705` (pièce), `#lip-r184--piece-4-929` (pièce dans un mouvement).

## Règles
- Aucune valeur sans source. Une valeur inconnue reste absente et s'affiche « à trouver ». Ne jamais la compléter de mémoire.
- Deux sources qui se contredisent : signaler les deux dans `note`.
- Un même numéro de pièce indique la même fonction, pas une pièce interchangeable.
- Les scans de fiches techniques sont souvent décalés : ne reprendre une cote que si le chiffre et son libellé vont ensemble sans doute possible.
- Ne pas renommer un `id` de calibre ni un numéro de pièce : les ajouts d'Arnaud y sont rattachés.
- Ne pas modifier ni effacer `ajouts/` sans son accord.
- Site en ligne depuis le 27/12/2026, avec l'accord d'Arnaud : https://aranedfrance.github.io/encyclopedie-montre/ (consultation seule). Dépôt public `AranedFrance/encyclopedie-montre` ; chaque push qui touche `site/` publie. Garder la balise `noindex` : pas de référencement.
- `ajouts/` est exclu de git : ne pas l'envoyer sur GitHub sans son accord. Rien de privé dans le dépôt.
- Ne pas recopier la base Ranfft. Les images de l'Inventaire du patrimoine sont soumises à autorisation : mettre un lien, ne pas les reprendre.

## Sources utiles
- Inventaire du patrimoine de Bourgogne-Franche-Comté (la plus fiable) : dossiers de mouvements `https://pop.culture.gouv.fr/notice/palissy/IM250053xx`, dossiers d'usines `https://pop.culture.gouv.fr/notice/merimee/IA2500xxxx`, fiches des fabricants dans `https://patrimoine.bourgognefranchecomte.fr/documents/`. Les anciennes adresses `/dossier/pdf/` ne marchent plus (constaté le 27/12/2026).
- Lorsa : 17jewels.info et watch-movements-archive.com, tenus par des passionnés. Aucune fiche d'origine trouvée en ligne.

## Reste à faire
Compter l'état actuel dans `site/calibres.json` avant d'annoncer un chiffre.
1. Montres et dates manquantes, Lorsa d'abord. Calibres Lorsa sans fiche : 200, 237, 237 A, 237 B, 238 C, 238 G, 238 ADI, 514, 651 à 653, P 62 A, P 72 A.
2. Mouvements Crettiez (Cluses) : rien trouvé en ligne. Pistes : archives départementales de Haute-Savoie, musée de l'Horlogerie de Cluses.
3. Listes de pièces absentes, dont Lip R 148 et FE 3600 à 3612 (fiches existantes, scans décalés, à saisir à la main) et FE 233-68.
4. Schémas d'assemblage : aucun pour le moment.
5. Dimensions et matières des pièces.
