from flask import Flask, request, render_template
import pandas as pd
import os

#Cria a aplicação Flask
app = Flask(__name__)
name_database = 'database.csv'
@app.route('/')
def home():
    return render_template('home.html', nome='Antonio')

simulated_database = {}

#define uma rota URL para a página inicial
@app.route('/register', methods=['POST', 'GET'])
def register():
    if request.method == 'POST':
        #Pega os dados do formulário
        username = (request.form.get('username'))
        email = request.form.get('email')
        password = request.form.get('password')
        #Validação basica: todos os valores devem ser preenchidos
        if not username or not email or not password:
            return 'ERROR: all fields are required!', 400

        #verifica se o arquivo existe
        if os.path.exists(name_database):
            df = pd.read_csv(name_database)
        else:
            df = pd.DataFrame({'name': [], 'email': [], 'password': []})

        #Cria um Datafame com o novo usuário e adiciona ao existente
        new_user = pd.DataFrame({'name':[username] ,'email':[email] ,'password':[password]})
        df = pd.concat([df, new_user], ignore_index=True)

        #Salva o arquivo CSV(simulando Banco de dados)
        df.to_csv(name_database, index=False)

        #informa que o usuário novo foi registrado
        return f'<p1>Registered user: {username}, with email: {email}</p1>'
    else:
        return render_template('register.html')

@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        #Pega os dados do formulário
        email = request.form.get('email')
        password = request.form.get('password')
        #Verificação simples: todos os valores devem ser preenchidos
        if not email or not password:
            return 'ERROR: all fields are required!', 400

        #carrega o dataframe
        df = pd.read_csv(name_database)

        #Verifica se o email existe
        if email not in df['email'].values:
            return 'ERROR: Email not found!', 400

        #Acha a linha do DataFrame para verificação
        user_row = df[df['email'] == email]
        stored_password = user_row['password'].iloc[0]

        #Verifica se a senha armazenada é igual a recebida pelo formulário
        if str(password) == str(stored_password):
            stored_name = user_row['name'].iloc[0]
            return f'LOGGED IN! {stored_name}'

        return 'Incorret password!'

    #retorna um formulario. Quando o método é o "GET"
    return render_template('login.html')


if __name__ == '__main__':
    app.run(debug=True)
