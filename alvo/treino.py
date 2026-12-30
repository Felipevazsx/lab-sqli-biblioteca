# Banco de mentira para treinar SQL. Vive só na memória: some ao fechar.
import sqlite3

banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id, titulo, autor, estante)")
banco.executemany("INSERT INTO livros VALUES (?, ?, ?, ?)", [
    (1, "Dom Casmurro", "Machado", "A"),
    (2, "Quincas Borba", "Machado", "B"),
    (3, "Iracema", "Alencar", "A"),
    (4, "O Cortico", "Azevedo", "C"),
])
print("Tabela: livros. Colunas: id, titulo, autor, estante.")
print("Escreva a consulta e aperte Enter. Para sair, escreva: sair")
while True:
    try:
        texto = input("sql> ").strip()
    except (EOFError, KeyboardInterrupt):
        break
    if texto.lower() == "sair":
        break
    if not texto:
        continue
    try:
        linhas = banco.execute(texto).fetchall()
        for linha in linhas:
            print("  ", linha)
        print("  ", len(linhas), "linha(s)")
    except sqlite3.Error as erro:
        print("   ERRO DO BANCO:", erro)
