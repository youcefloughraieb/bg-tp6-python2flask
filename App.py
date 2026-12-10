# importer depuis un module : slide 46
# importer Flask : slide 98
from flask import Flask, render_template, request, redirect
import json  # module existant qu'on réutilise (slide 50), pour transformer la liste de dict en JSON (slide 33)

# On instancie l'application Flask (slide 99)
app = Flask(__name__)

# persons : liste de dictionnaires (slides 31 et 32)
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]
# Le décorateur @app.route mappe la route "/" sur la fonction index (slides 105 à 108)
@app.route("/")
def index():
    # len() et sum() sur une liste (slides 26-27) ; [... for ... in ...] = liste compréhension (slide 40)
    lignes = len(persons)
    points = sum([p["points"] for p in persons])
    # On retourne le template index.html en lui passant les variables (slide 126),
    # elles seront affichées dans le HTML avec les doubles accolades (slide 128)
    return render_template("index.html", persons=persons, lignes=lignes, points=points)


# Route qui affiche la page du formulaire d'ajout
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")


# Route qui reçoit le formulaire d'ajout en POST (décorateur avec methods : slide 132)
@app.route("/addPerson", methods=["POST"])
def addPerson():
    # request.form contient les champs envoyés dans le corps de la requête POST (slide 132)
    nom = request.form["nom"].strip()
    prenom = request.form["prenom"].strip()
    points = request.form["points"].strip()

    # Condition if (slides 35-36) : si un champ est vide, on réaffiche le formulaire avec un message
    if nom == "" or prenom == "" or points == "":
        return render_template("formAdd.html", erreur="Formulaire incomplet !")

    # Conversion en entier (types primitifs, slide 24). Le champ HTML est type="number" step="1",
    # donc on est sûr de recevoir un entier ici.
    points = int(points)

    # On ajoute un nouveau dictionnaire dans la liste (ajout dans une liste : slides 26-27)
    persons.append({"nom": nom, "prenom": prenom, "points": points})

    # Traitement fini : on redirige vers l'index pour revoir le tableau à jour
    return redirect("/")


# Route qui affiche la page du formulaire de suppression (bouton Supprimer)
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")


# Route qui reçoit le formulaire de suppression en POST (slide 132)
@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    # On récupère l'ID saisi = numéro de la ligne (de 1 à len(persons))
    id = request.form["id"].strip()

    # Conditions (slides 35-36)
    if id == "":
        return render_template("formDelete.html", erreur="Formulaire incomplet !")
    if len(persons) == 0:
        return render_template("formDelete.html", erreur="Le tableau est vide !")

    id = int(id)  # conversion en entier (slide 24)
    if id < 1 or id > len(persons):
        return render_template("formDelete.html", erreur="ID invalide !")

    # L'ID commence à 1 mais les index de la liste commencent à 0 (slides 26-27).
    # pop() supprime l'élément à l'index donné (modification d'une liste : slide 27)
    persons.pop(id - 1)

    return redirect("/")
# Route "Console Tableau"affiche le contenu du tableau au format JSON
@app.route("/dataJson")
def dataJson():
    lignes = len(persons)
    points = sum([p["points"] for p in persons])  # liste compréhension (slide 40)

    # Dictionnaire (slide 31)
    data = {"data": persons, "lignes": lignes, "points": points}
    # json.dumps transforme la liste de dictionnaires en JSON (slide 33)
    data_json = json.dumps(data, indent=4)

    return render_template("dataJson.html", data_json=data_json)


# On lance le serveur Web (slides 88 à 92) sur 127.0.0.1:5000 (slide 96).
# debug=True : pratique en phase de développement (organisation en dev, slide 82)
app.run(debug=True)
