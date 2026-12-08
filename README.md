# Sistema Inteligente de Organização de Tarefas Escolares

## Sobre o projeto
Aplicação desktop desenvolvida em Python com Tkinter para ajudar estudantes a cadastrar e organizar tarefas escolares, acompanhar prazos e identificar atividades pendentes ou concluídas.

## Funcionalidades
- Cadastro de tarefas com nome, disciplina e descrição.
- Registro e validação da data de entrega no formato `DD/MM/AAAA`.
- Definição de prioridade: baixa, média ou alta.
- Organização por data de entrega e, em caso de empate, por prioridade.
- Exibição das tarefas cadastradas.
- Opção para marcar uma tarefa como concluída.
- Validação de campos obrigatórios.

## Tecnologias
- Python 3
- Tkinter (biblioteca da interface gráfica)

## Estrutura do projeto
```text
Sistema-Tarefas/
├── main.py
├── README.md
└── .gitignore
```

## Como executar
1. Instale o Python 3.
2. Baixe ou clone este repositório.
3. Abra a pasta do projeto no Visual Studio Code.
4. Execute no terminal:

```bash
python main.py
```

No Windows, se necessário, use `py main.py`.

## Observação importante
As tarefas são mantidas somente na memória enquanto o programa está aberto. Ao fechar o aplicativo, os dados cadastrados não são salvos em um arquivo ou banco de dados.

## Desenvolvedor
**Elias José da Silva Junior**  
**Turma:** 1DS  
**Disciplina:** PTIC

## Finalidade
Projeto desenvolvido para fins educacionais, demonstrando o uso de Python, interface gráfica, validação de dados, listas, funções e organização de informações.
