from flask import Flask, render_template, request
import random
import webbrowser

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def inicio():

    resultado = None
    consejo = ""
    consejo_ecologico = ""

    consumo_tv = 0
    consumo_ventilador = 0
    consumo_aire = 0
    consumo_luces = 0
    consumo_nevera = 0

    consejos = [
        "Apaga las luces cuando salgas de una habitacion.",
        "Desconecta los cargadores que no estes utilizando.",
        "Aprovecha la luz natural durante el dia.",
        "Utiliza focos LED de bajo consumo.",
        "Mantén limpio el filtro del aire acondicionado.",
        "Evita dejar aparatos en modo de espera.",
        "Usa el ventilador antes que el aire acondicionado.",
        "Abre las ventanas para ventilar naturalmente.",
        "Lava la ropa con cargas completas.",
        "Mantén la nevera bien cerrada."
    ]

    if request.method == "POST":

        tv = float(request.form["tv"])
        ventilador = float(request.form["ventilador"])
        aire = float(request.form["aire"])
        luces = float(request.form["luces"])
        nevera = float(request.form["nevera"])

        consumo_tv = tv * 0.12
        consumo_ventilador = ventilador * 0.07
        consumo_aire = aire * 1.5
        consumo_luces = luces * 0.10
        consumo_nevera = nevera * 0.15

        resultado = round(
            consumo_tv +
            consumo_ventilador +
            consumo_aire +
            consumo_luces +
            consumo_nevera,
            2
        )

        if resultado < 5:
            consejo = "Excelente ahorro energetico."
        elif resultado < 10:
            consejo = "Consumo moderado. Puedes mejorar apagando aparatos innecesarios."
        else:
            consejo = "Consumo elevado. Intenta reducir el uso del aire acondicionado y las luces."

        consejo_ecologico = random.choice(consejos)

    return render_template(
        "index.html",
        resultado=resultado,
        consejo=consejo,
        consejo_ecologico=consejo_ecologico,
        consumo_tv=consumo_tv,
        consumo_ventilador=consumo_ventilador,
        consumo_aire=consumo_aire,
        consumo_luces=consumo_luces,
        consumo_nevera=consumo_nevera
    )

if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=True, use_reloader=False)