from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/sobre')
def sobre():
    return render_template('sobre.html')


@app.route('/servicos')
def servicos():
    return render_template('servicos.html')


@app.route('/parceiros')
def parceiros():
    return render_template('parceiros.html')


@app.errorhandler(404)
def pagina_nao_encontrada(_erro):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True)