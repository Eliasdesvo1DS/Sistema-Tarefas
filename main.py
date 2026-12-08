import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

tarefas = []

def atualizar_lista():
    lista.delete(0, tk.END)
    for tarefa in tarefas:
        texto = (
            f'{tarefa["nome"]} | {tarefa["disciplina"]} | '
            f'Entrega: {tarefa["data"]} | '
            f'Prioridade: {tarefa["prioridade"]} | {tarefa["situacao"]}'
        )
        lista.insert(tk.END, texto)

def cadastrar_tarefa():
    nome_tarefa = campo_nome.get().strip()
    materia = campo_disciplina.get().strip()
    detalhes = campo_descricao.get().strip()
    prazo = campo_data.get().strip()
    nivel = campo_prioridade.get()

    if not all([nome_tarefa, materia, detalhes, prazo, nivel]):
        messagebox.showwarning("Atenção", "Preencha todos os campos.")
        return

    try:
        data_entrega = datetime.strptime(prazo, "%d/%m/%Y").date()
    except ValueError:
        messagebox.showerror(
            "Data inválida",
            "Digite a data no formato DD/MM/AAAA."
        )
        return

    tarefa = {
        "nome": nome_tarefa,
        "disciplina": materia,
        "descricao": detalhes,
        "data": prazo,
        "data_obj": data_entrega,
        "prioridade": nivel,
        "situacao": "Pendente"
    }

    tarefas.append(tarefa)
    ordem_prioridade = {"Alta": 0, "Média": 1, "Baixa": 2}
    tarefas.sort(
        key=lambda item: (
            item["data_obj"],
            ordem_prioridade[item["prioridade"]]
        )
    )

    atualizar_lista()
    messagebox.showinfo("Sucesso", "Tarefa cadastrada com sucesso!")

    campo_nome.delete(0, tk.END)
    campo_disciplina.delete(0, tk.END)
    campo_descricao.delete(0, tk.END)
    campo_data.delete(0, tk.END)
    campo_prioridade.set("Média")
    campo_nome.focus()

def marcar_concluida():
    selecao = lista.curselection()
    if not selecao:
        messagebox.showwarning(
            "Atenção", "Selecione uma tarefa na lista."
        )
        return

    indice = selecao[0]
    tarefas[indice]["situacao"] = "Concluída"
    atualizar_lista()
    lista.selection_set(indice)

# Janela principal
janela = tk.Tk()
janela.title("Sistema Inteligente de Organização de Tarefas")
janela.geometry("760x570")
janela.minsize(650, 520)

titulo = tk.Label(
    janela,
    text="ORGANIZADOR DE TAREFAS ESCOLARES",
    font=("Arial", 16, "bold")
)
titulo.pack(pady=15)

formulario = tk.Frame(janela)
formulario.pack(padx=20, fill="x")

def adicionar_campo(rotulo, linha):
    tk.Label(
        formulario, text=rotulo, font=("Arial", 10)
    ).grid(row=linha, column=0, sticky="w", pady=6)

adicionar_campo("Nome da tarefa:", 0)
campo_nome = tk.Entry(formulario, width=42)
campo_nome.grid(row=0, column=1, sticky="w")

adicionar_campo("Disciplina:", 1)
campo_disciplina = tk.Entry(formulario, width=42)
campo_disciplina.grid(row=1, column=1, sticky="w")

adicionar_campo("Descrição:", 2)
campo_descricao = tk.Entry(formulario, width=42)
campo_descricao.grid(row=2, column=1, sticky="w")

adicionar_campo("Data de entrega (DD/MM/AAAA):", 3)
campo_data = tk.Entry(formulario, width=42)
campo_data.grid(row=3, column=1, sticky="w")

adicionar_campo("Prioridade:", 4)
campo_prioridade = ttk.Combobox(
    formulario,
    values=["Baixa", "Média", "Alta"],
    state="readonly",
    width=39
)
campo_prioridade.grid(row=4, column=1, sticky="w")
campo_prioridade.set("Média")

botoes = tk.Frame(janela)
botoes.pack(pady=12)

tk.Button(
    botoes,
    text="Cadastrar tarefa",
    command=cadastrar_tarefa,
    bg="#1976D2",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=12
).pack(side="left", padx=5)

tk.Button(
    botoes,
    text="Marcar como concluída",
    command=marcar_concluida,
    font=("Arial", 10),
    padx=12
).pack(side="left", padx=5)

tk.Label(
    janela,
    text="LISTA DE TAREFAS",
    font=("Arial", 12, "bold")
).pack(pady=(8, 5))

quadro_lista = tk.Frame(janela)
quadro_lista.pack(padx=20, pady=5, fill="both", expand=True)

barra = tk.Scrollbar(quadro_lista)
barra.pack(side="right", fill="y")

lista = tk.Listbox(
    quadro_lista,
    width=100,
    height=12,
    yscrollcommand=barra.set
)
lista.pack(side="left", fill="both", expand=True)
barra.config(command=lista.yview)

tk.Label(
    janela,
    text="As tarefas ficam armazenadas apenas enquanto o programa estiver aberto.",
    font=("Arial", 8),
    fg="gray"
).pack(pady=8)

campo_nome.focus()
janela.mainloop()
