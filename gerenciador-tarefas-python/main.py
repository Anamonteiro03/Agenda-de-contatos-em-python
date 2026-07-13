import json
import os

ARQUIVO = "tarefas.json"

# Carrega as tarefas
if os.path.exists(ARQUIVO):
    with open(ARQUIVO, "r") as arquivo:
        tarefas = json.load(arquivo)
else:
    tarefas = []

while True:
    print("\n===== GERENCIADOR DE TAREFAS =====")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        titulo = input("Digite a tarefa: ")
        tarefas.append({
            "titulo": titulo,
            "status": "Pendente"
        })

        with open(ARQUIVO, "w") as arquivo:
            json.dump(tarefas, arquivo, indent=4)

        print("Tarefa adicionada com sucesso!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            for i, tarefa in enumerate(tarefas):
                print(f"{i+1}. {tarefa['titulo']} - {tarefa['status']}")

    elif opcao == "3":
        numero = int(input("Número da tarefa: ")) - 1

        if 0 <= numero < len(tarefas):
            tarefas[numero]["status"] = "Concluída"

            with open(ARQUIVO, "w") as arquivo:
                json.dump(tarefas, arquivo, indent=4)

            print("Tarefa concluída!")
        else:
            print("Tarefa não encontrada.")

    elif opcao == "4":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")