import sqlite3

def criar_tabela():
    try:
        conexao = sqlite3.connect("biblioteca.db")
        cursor = conexao.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,        
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            ano INTEGER,
            disponivel TEXT
            )    
        """)
        conexao.commit()
    except Exception as erro:
        #Caso ocorra algum erro no banco
        print(f"erro ao tentar criar tabela {erro}")
    finally:
        #Sempre fechar a conexão
        if conexao:
            conexao.close()

def cadastrar_livro(titulo, autor, ano):
    # #Inserir um dado na tabela
    try:
        conexao = sqlite3.connect("biblioteca.db")
        cursor = conexao.cursor()
        cursor.execute("""
        INSERT INTO livros (titulo, autor, ano, disponivel)
        VALUES (?, ?, ?, ?)
        """,
        (titulo, autor, ano, "sim")
        )
        # #Confirmar as alterações no banco
        conexao.commit()
    except Exception as erro:
        print(f"Ocorreu um erro {erro}")
    finally:
        conexao.close()

def listar_livros():
    conexao = sqlite3.connect("biblioteca.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM livros")
    for linha in cursor.fetchall():
        print(f"ID: {linha[0]} | LIVRO: {linha[1]} | AUTOR: {linha[2]} | ANO: {linha[3]}")
print("-"*50)

def alterar_campo(id_livro):
    try:
        conexao = sqlite3.connect("biblioteca.db")
        cursor = conexao.cursor()
        cursor.execute("SELECT disponivel FROM livros WHERE id = ?", (id_livro,))
        resultado = cursor.fetchone()
        if resultado[0] == "sim":
            novo_status = "não"
        else:
            novo_status = "sim"
        cursor.execute("UPDATE LIVROS SET disponivel = ? WHERE = ?", (novo_status, id_livro))
        conexao.commit()
    except Exception as erro:
        print(f"Ocorreu um erro {erro}")
    finally:
        conexao.close()

def remover_livros(id):
    conexao = sqlite3.connect("biblioteca.db")
    cursor = conexao.cursor()
    try:
        conexao = sqlite3.connect("biblioteca.db")
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM livros WHERE id = ?", (id,))
        conexao.commit()
        if cursor.rowcount > 0:
            print("livro foi removido.")
        else:
            print("Nenhum livro encontrado com o ID fornecido.")
    except Exception as erro:
        print(f"erro ao tentar excluir livro {erro}")
    finally:
        if conexao:
            conexao.close()

# remover_livros(input("Digite o ID para deletar: "))

while True:
    print("\n1 - Cadastrar")
    print("2 - Listar")
    print("3 - Atualizar")
    print("4 - Remover")
    print("5 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        titulo = input("Titulo do livro: ")
        autor = input("Autor do Livro: ") 
        ano = input("Ano do livro: ")

        cadastrar_livro(titulo, autor, ano)
    elif opcao == "2":
        listar_livros()
        
    elif opcao == "3":
        id_livro = input("Digite o ID do livro: ")
        alterar_campo(id_livro)
        
    elif opcao == "4":
        id = input("Digite ID para remover: ")
        remover_livros(id)
    elif opcao == "5":
        print("Saindo do sistema.")
        break
    else:
        print("Opção inválida.")