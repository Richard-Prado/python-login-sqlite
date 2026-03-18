# Sistema de Login em Python (SQLite)

Um sistema simples de login e autenticação desenvolvido com **Python** e **SQLite**.

Este projeto foi criado como exercício de aprendizado enquanto estudo fundamentos de backend e interação com banco de dados.
O objetivo é demonstrar como funciona um fluxo básico de autenticação sem o uso de frameworks externos.

---

# Funcionalidades

* Criação automática do banco de dados SQLite
* Registro de novos usuários
* Validação de login
* Armazenamento simples de usuário e senha
* Código organizado em módulos separados

---

# Estrutura do Projeto

```
login-system/
│
├── main.py
├── auth.py
├── database.py
└── database.db
```

### main.py

Responsável pelo fluxo principal do programa e interação com o usuário no terminal.

### auth.py

Contém a lógica de autenticação, como validação de usuário e senha.

### database.py

Responsável pela criação do banco de dados e operações relacionadas aos dados.

### database.db

Arquivo do banco SQLite que é gerado automaticamente quando o programa é executado.

---

# Tecnologias Utilizadas

* Python 3
* SQLite3 (biblioteca nativa do Python)

Nenhuma dependência externa é necessária.

---

# Como o Sistema Funciona

O sistema segue um fluxo simples de autenticação:

```
Iniciar programa
      ↓
Criar banco de dados caso não exista
      ↓
Usuário escolhe:
    1 - Fazer login
    2 - Criar conta
      ↓
Criação de conta salva os dados no banco SQLite
      ↓
Login verifica as credenciais no banco
```

---

# Instalação

Clone o repositório:

```
git clone https://github.com/Richard-Prado/python-login-sqlite.git
```

Entre na pasta do projeto:

```
cd python-login-sqlite
```

Execute o programa:

```
python main.py
```

O banco de dados será criado automaticamente na primeira execução.

---

# Exemplo de Uso

```
fazer login ou criar conta?

Login (1)
Criar conta (2)

> 2

nome de usuario: richard
senha de usuario: 1234

success
richard entrou
```

---

# Objetivos de Aprendizado

Este projeto foi criado para praticar:

* Organização de código em Python
* Operações básicas com banco de dados
* Escrita de consultas SQL
* Lógica de autenticação
* Separação de responsabilidades entre módulos

---

# Possíveis Melhorias Futuras

Algumas melhorias que podem ser adicionadas futuramente:

* Hash de senha
* Validação de entrada de dados
* Tratamento de erros mais detalhado
* Sistema de sessão de usuário
* Interface de linha de comando mais robusta

---

# Licença

Este projeto é open source e pode ser utilizado livremente para fins de estudo.

---

# Autor

Projeto criado como parte do aprendizado em desenvolvimento backend.
