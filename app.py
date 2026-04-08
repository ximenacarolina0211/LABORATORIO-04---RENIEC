from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h2>Consulta Miembro de Mesa</h2>
    <form action="/consulta">
        DNI: <input type="text" name="dni"><br><br>
        <input type="submit" value="Consultar">
    </form>
    '''

@app.route('/consulta')
def consulta():
    dni = request.args.get('dni')

    # Simulación de resultado
    if dni == "12345678":
        return f"""
        <h3>Resultado:</h3>
        <p><b>DNI:</b> {dni}</p>
        <p><b>Miembro de mesa:</b> SI</p>
        <p><b>Ubicación:</b> Lima / Lima / Cercado</p>
        <p><b>Local de votación:</b> Colegio Nacional</p>
        """
    else:
        return f"""
        <h3>Resultado:</h3>
        <p><b>DNI:</b> {dni}</p>
        <p><b>Miembro de mesa:</b> NO</p>
        """

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)