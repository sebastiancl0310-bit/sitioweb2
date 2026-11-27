from flask import Flask, render_template

app = Flask(__name__)

# --- PÁGINAS PRINCIPALES ---
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/formulario")
def formulario():
    return render_template("formulario.html")

@app.route("/mamiferos")
def mamiferos():
    return render_template("mamiferos.html")

@app.route("/aves")
def aves():
    return render_template("aves.html")

@app.route("/peces")
def peces():
    return render_template("peces.html")

@app.route("/reptiles")
def reptiles():
    return render_template("reptiles.html")

@app.route("/anfibios")
def anfibios():
    return render_template("anfibios.html")

# --- FICHAS DE MAMÍFEROS ---
# (Verifica que el nombre dentro de render_template sea idéntico al archivo en tu carpeta templates/)
@app.route("/jaguar")
def jaguar():
    return render_template("jaguar.html")

@app.route("/vaquita")
def vaquita():
    return render_template("vaquita-marina.html")

@app.route("/venado")
def venado():
    return render_template("venado-cola-blanca.html")

@app.route("/perrito")
def perrito():
    return render_template("perrito.html")

@app.route("/manati")
def manati():
    return render_template("manati.html")

@app.route("/oso-negro")
def oso_negro():
    return render_template("oso_negro.html")

@app.route("/teporingo")
def teporingo():
    return render_template("teporingo.html")

@app.route("/ballena-gris")
def ballena_gris():
    return render_template("ballena.html")

# --- FICHAS DE PECES ---
@app.route("/charal")
def charal():
    return render_template("charal-toluca.html")

@app.route("/tetra")
def tetra():
    return render_template("tetra.html")

@app.route("/pez-ameca")
def pez_ameca():
    return render_template("ameca.html")

@app.route("/pez-angel")
def pez_angel():
    return render_template("pez-angel.html")

@app.route("/espada")
def espada():
    return render_template("espada.html")

@app.route("/totoaba")
def totoaba():
    return render_template("totoaba.html")

@app.route("/topote")
def topote():
    return render_template("topote-mexicano.html")

@app.route("/pargo")
def pargo():
    return render_template("pargo.html")

# --- FICHAS DE AVES ---
@app.route("/aguila-real")
def aguila_real():
    return render_template("aguila.html")

@app.route("/quetzal")
def quetzal():
    return render_template("Quetzal.html")

@app.route("/urraca")
def urraca():
    return render_template("copete.html")

@app.route("/chipe")
def chipe():
    return render_template("chipe.html")

@app.route("/colorin")
def colorin():
    return render_template("colorin.html")

@app.route("/zanate")
def zanate():
    return render_template("zanate.html")

@app.route("/colibri")
def colibri():
    return render_template("colibri.html")

@app.route("/momoto")
def momoto():
    return render_template("momoto.html")

# --- FICHAS DE ANFIBIOS ---
@app.route("/ajolote")
def ajolote():
    return render_template("ajolote.html")

@app.route("/achoque")
def achoque():
    return render_template("achoque.html")

@app.route("/salamandra")
def salamandra():
    return render_template("salamandra.html")

@app.route("/rana")
def rana():
    return render_template("rana.html")

@app.route("/ranita")
def ranita():
    return render_template("ranita.html")

@app.route("/sapo-cana")
def sapo_cana():
    return render_template("sapo.html")

@app.route("/crestas")
def crestas():
    return render_template("crestas.html")

@app.route("/cecilia")
def cecilia():
    return render_template("cecilla.html")

# --- FICHAS DE REPTILES ---
@app.route("/guila")
def guila():
    return render_template("guila.html")

@app.route("/iguana")
def iguana():
    return render_template("iguana.html")

@app.route("/cocodrilo")
def cocodrilo():
    return render_template("cocodrilo.html")

@app.route("/cascabel")
def cascabel():
    return render_template("serpiente.html")

@app.route("/tortuga-bolson")
def tortuga_bolson():
    return render_template("tortuga.html")

@app.route("/boa")
def boa():
    return render_template("boa.html")

@app.route("/basilisco")
def basilisco():
    return render_template("basilisco.html")

@app.route("/tortuga-carey")
def tortuga_carey():
    return render_template("carey.html")

if __name__ == "__main__":
    app.run(debug=True)
