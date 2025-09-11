# 🔐 Sistema de Registro e Login (Flask + CSV)

Este projeto é um **sistema de registro e login usando Flask e Pandas**.  
Os dados dos usuários são armazenados em um arquivo **CSV (`database.csv`)**, simulando um banco de dados simples.

## 🚀 Funcionalidades

- Registro de novos usuários  
- Login com validação de credenciais  
- Bloqueio de login com senha incorreta  
- Validação básica de formulários  
- Interface web simples com HTML + Flask  

## 📂 Estrutura do Projeto

```
Sistema-de-Registro-e-Loggin-master/
│── app.py              # Arquivo principal (Flask)
│── database.csv        # "Banco de dados" em CSV
│── templates/          # Páginas HTML
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── tarefa.html
│   └── user.html
│── README.md           # Documentação
```

## 📌 Rotas disponíveis

- `/` → Página inicial  
- `/register`  
  - **GET** → mostra formulário de registro  
  - **POST** → registra usuário (salva no `database.csv`)  
- `/login`  
  - **GET** → mostra formulário de login  
  - **POST** → valida usuário e senha  

## ⚙️ Como rodar o projeto

1. Clone o repositório:  
   ```bash
   git clone https://github.com/SEU_USUARIO/Sistema-de-Registro-e-Loggin.git
   ```
2. Entre na pasta:  
   ```bash
   cd Sistema-de-Registro-e-Loggin
   ```
3. Crie e ative um ambiente virtual:  
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```
4. Instale as dependências:  
   ```bash
   pip install flask pandas
   ```
5. Execute o servidor:  
   ```bash
   python app.py
   ```
6. Abra no navegador:  
   ```
   http://127.0.0.1:5000
   ```

## 🖼️ Demonstrações

Adicione prints do sistema na pasta `images/` com os nomes abaixo:

### 🔹 Se registrando:
![Se registrando](<img width="503" height="239" alt="image" src="https://github.com/user-attachments/assets/e020bed0-a1d6-4fca-8c3b-179a9c306629" />
)

### 🔹 Registrado com sucesso:
![Registrado com sucesso](./images/registrado_com_sucesso.png)

### 🔹 Tentativa de registrar, sem sucesso:
![Tentativa de registrar, sem sucesso](./images/registro_falhou.png)

### 🔹 Login com senha correta:
![Login com senha correta](./images/login_sucesso.png)

### 🔹 Login com senha incorreta:
![Login com senha incorreta](./images/login_falhou.png)

## 📌 Observações

- Este sistema é **didático** e não deve ser usado em produção.  
- Melhorias recomendadas:  
  - Hash de senhas (ex.: `bcrypt`)  
  - Banco de dados real (PostgreSQL, MySQL, SQLite)  
  - Tratamento de sessões com `Flask-Login`  

---

👨‍💻 Desenvolvido por [Antonio](https://github.com/SEU_USUARIO)
