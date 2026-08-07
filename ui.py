import tkinter as tk
from tkinter import ttk
from database import *


def atualizar_lista():
    for item in tree.get_children():
        tree.delete(item)

    produtos = listar_produto()

    for p in produtos:
        tree.insert("", "end", values=p)



def cadastrar():
    nome = entry_nome.get()
    preco = float(entry_preco.get())
    quantidade = int(entry_quantidade.get())

    inserir_produto(nome, preco, quantidade)
    print("Produto cadastrado!")

    atualizar_lista()

janela = tk.Tk()
janela.title("Sistema de Estoque")

tree = ttk.Treeview(janela, columns=("ID", "Nome", "Preço", "Qtd"), show="headings")

tree.heading("ID", text="ID")
tree.heading("Nome", text="Nome")
tree.heading("Preço", text="Preço")
tree.heading("Qtd", text="quantidade")

tree.pack()

tk.Label(janela, text="Nome").pack()
entry_nome = tk.Entry(janela)
entry_nome.pack()

tk.Label(janela, text="Preço").pack()
entry_preco = tk.Entry(janela)
entry_preco.pack()

tk.Label(janela, text="Quantidade").pack()
entry_quantidade = tk.Entry(janela)
entry_quantidade.pack()

tk.Button(janela, text="Cadastrar", command=cadastrar).pack()
tk.Button(janela, text="Listar Produtos", command=atualizar_lista).pack()

janela.mainloop()
