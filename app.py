from flask import Flask, render_template, request

app_charleu = Flask(__name__, template_folder='t_templates')

@app_charleu.route('/ola')
def raiz():
    return render_template('homepage.html')

@app_charleu.route('/ola/<id>') 
def saudacao(id):
    return render_template('homepage_nome.html', campoNome=id)

@app_charleu.route('/')
@app_charleu.route('/index')
def index():
    return render_template('t_index.html', nome="Turma 2025") 

@app_charleu.route('/contato')
def contato():
    return render_template('t_contato.html')  

@app_charleu.route('/usuario')
def dados_usuario():
    dados_usu = {"nome": "Mariela", "profissao": "Professora EBTT", "disciplina": "Desenvolvimento Web III"}
    return render_template("t_usuario.html", dados=dados_usu)

@app_charleu.route('/usuario/<p_nome>/<p_profissao>/<p_disciplina>')
def dados_usuario2(p_nome, p_profissao, p_disciplina):
    dados_usu = {"nome": p_nome, "profissao": p_profissao, "disciplina": p_disciplina}
    return render_template("usuario.html", dados=dados_usu)

@app_charleu.route('/login')
def login():
    return render_template("t_login.html")

def saudacaoes(nome): 
    return f"Boa noite, {nome}!. Tudo bem?"

if __name__ == '__main__':
    app_charleu.run(port=7000)