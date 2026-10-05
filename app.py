from flask import Flask

app_charleu = Flask(__name__)

@app_charleu.route('/')
@app_charleu.route('/ola')
def raiz():
    return 'Olá, Turma 2025!'

@app_charleu.route('/contato')
def contato():
    return 'e-mail:mariela@ifro.edu.br'

@app_charleu.route('/rota2')
def rota2():
    resposta = "<H3>Olá, Turma 2025! </H3>"
    resposta += "<H4> sou a rota 2 </H4>"
    return resposta

def saudacaoes(nome):
    return f"Boa noite, {nome}!. Tudo bem?"

@app_charleu.route('/saudacao/<nome>')
def saudacao(nome):
    return f'Olá, {nome}! Seja bem-vindo(a).'


if __name__ == '__main__':
    app_charleu.run(port=7000)

