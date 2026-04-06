from tkinter import *
from tkinter import ttk, messagebox
from crud import *

def adicionar():
    desc = entrada_desc.get()
    valor = entrada_valor.get()
    tipo = combo_tipo.get()
    data = entrada_data.get()

    if not desc or not valor:
        messagebox.showerror("Erro", "Preencha os campos")
        return

    inserir_transacao(desc, float(valor), tipo, data)
    listar()
    limpar()

def listar():
    for i in tabela.get_children():
        tabela.delete(i)

    dados = listar_transacoes()
    for d in dados:
        tabela.insert("", END, values=d)

def deletar():
    item = tabela.selection()
    if not item:
        return

    id = tabela.item(item)["values"][0]
    deletar_transacao(id)
    listar()

def limpar():
    entrada_desc.delete(0, END)
    entrada_valor.delete(0, END)
    entrada_data.delete(0, END)


def iniciar_interface():
    global entrada_desc, entrada_valor, entrada_data, tabela, combo_tipo

    janela = Tk()
    janela.title("Controle Financeiro")
    janela.geometry("600x400")

    Label(janela, text="Descrição").pack()
    entrada_desc = Entry(janela)
    entrada_desc.pack()

    Label(janela, text="Valor").pack()
    entrada_valor = Entry(janela)
    entrada_valor.pack()

    Label(janela, text="Tipo").pack()
    combo_tipo = ttk.Combobox(janela, values=["Receita", "Despesa"])
    combo_tipo.pack()

    Label(janela, text="Data").pack()
    entrada_data = Entry(janela)
    entrada_data.pack()

    Button(janela, text="Adicionar", command=adicionar).pack()

    tabela = ttk.Treeview(janela, columns=("ID","Desc","Valor","Tipo","Data"), show="headings")
    tabela.pack(fill="both", expand=True)

    for col in ("ID","Desc","Valor","Tipo","Data"):
        tabela.heading(col, text=col)

    Button(janela, text="Deletar", command=deletar).pack()

    listar()
    janela.mainloop()