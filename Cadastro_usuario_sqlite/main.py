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

conexao.commit()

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

    conexao.commit()

    print("Usuário cadastrado com sucesso!")

cursor.execute("SELECT * FROM usuarios")
usuarios = cursor.fetchall()

for usuario in usuarios:
    id, nome, idade, email = usuario

    print(f"""
ID: {id}
Nome: {nome}
Idade: {idade}
Email: {email}
-------------------------
""")

conexao.close()

print("Cadastro encerrado!")
