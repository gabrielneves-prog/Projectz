import sqlite3


conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER NOT NULL,
    email TEXT NOT NULL
)
""")


while True:

    nome = input("Digite o nome do usuário: ")

    
    if nome == "":
        break

    idade = int(input("Digite a idade: "))
    email = input("Digite o email: ")

   
    cursor.execute("""
        INSERT INTO usuarios (nome, idade, email)
        VALUES (?, ?, ?)
    """, (nome, idade, email))

    print("Usuário cadastrado com sucesso!")


conexao.commit()

conexao.close()

print("Cadastro encerrado!")