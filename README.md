# Web App + Db : Nathan Accart

## 1) Lancement et vérification de la persistance

La commande de lancement:

<pre> docker-compose up --build -d </pre>

En allant sur http://localhost:5000, on a la page avec l'incrémentation + -.
Si on arrête tout avec `docker-compose down` et qu'on relance, on peut voir que le compteur est persistant grâce au volume redis_data.

## 2) Pousser l'image sur un registre

J'ai commencé par me connecter avec `docker login`.

Je trouve l'ID de l'image (le nom est aussi possible) construite par compose avec `docker images`

Je peut mettre le tag avec cet ID et mon nom (nathanpastrop)

<pre>docker tag e0e1016d66fd nathanpastrop/compteur-flask:v1.0</pre>

Quand je refait un docker images, je peux vérifier que j'ai bien `nathanpastrop/compteur-flask` qui est présent.

Je peux maintenant envoyer :

<pre>docker push nathanpastrop/compteur-flask:v1.0</pre>

## 3) Scan + Report

Je peux faire un scan rapide avec quickview qui va me donner un résumé des vulnérabilités:

<pre>docker scout quickview nathanpastrop/compteur-flask:v1.0</pre>

Il m'indique qu'il y a `0` Critique, `0` Haute, `3` Moyennes et `16` Basses
C'est la même chose pour l'image python que j'ai récupéré, cela signifie que les vulnérabilités viennent de la.

Je peux avoir plus de détail sur chaque vulnérabilité avec Caves:

<pre>docker scout cves nathanpastrop/compteur-flask:v1.0<</pre>

## Best Practices:

- L'utilisateur n'est pas root, si quelqu'un le hack, il ne sera pas root sur la machine
- slim et alpine pour réduire la taille
- J'ai bien nommé mes volumes pour savoir les quels sont quoi
- .dockerignore pour que le contexte soit propre
- version spécifique (python:3.9) et pas (latest) car comme vu en cours, cela peut tout casser avec l'arrivée de nouvelles versions.
