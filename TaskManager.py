# import json 

# tasks = []  # lista para armazenar as tarefas
# task_id_counter = 1  # para gerar IDs únicos
# TASK_FILE = 'tasks.json' # nome do arquivo para salvar as tarefas

# def create_task(title, description, priority):
#     # Usamos a variável global quando queremos modificar seu valor dentro da função.
#     global task_id_counter
#     task = {
#         "id": task_id_counter,
#         "title": title,
#         "description": description,
#         "priority": priority,
#         "done": False

#     }
#     tasks.append(task)
#     task_id_counter += 1
#     return task

# def list_tasks():
#     return tasks

# def update_task(task_id, new_title=None, new_description=None, new_status=None, new_priority=None):
#     for task in tasks:
#         if task["id"] == task_id:
#             if new_title:
#                 task["title"] = new_title
#             if new_description:
#                 task["description"] = new_description
#             if new_priority:
#                 task["priority"] = new_priority    
#             if new_status is not None:
#                 task["done"] = new_status
#             return task
#     return None

# def delete_task(task_id):
#     global tasks
#     # Cria uma nova lista sem a tarefa com o ID especificado
#     tasks = [task for task in tasks if task["id"] != task_id]
#     save_tasks_to_file()

# # Funções para salvar e carregar tarefas de um arquivo JSON
# def save_tasks_to_file():
#     #open serve para abrir o arquivo. 'w' indica que é para escrita
#     with open(TASK_FILE, 'w', encoding="utf-8") as f:
#         # json.dump serve para converter o objeto Python (nesse caso, uma lista de dicionários) em formato JSON e escrever no arquivo
#         json.dump(tasks, f, indent=2)

# def load_tasks_from_file():
#     global tasks, task_id_counter
#     try:
#         #open serve para abrir o arquivo. 'r' indica que é para leitura
#         with open(TASK_FILE, 'r', encoding="utf-8") as f:
#             # json.load serve para ler o conteúdo do arquivo JSON e convertê-lo de volta para um objeto Python
#             tasks = json.load(f)
#             if tasks:
#                 task_id_counter = max(task["id"] for task in tasks) + 1
#     except FileNotFoundError:
#         tasks = []
#         task_id_counter = 1
    
# load_tasks_from_file()
# # o bloco abaixo só será executado se o arquivo for executado diretamente, e não quando importado como módulo
# if __name__ == "__main__": 
#     while True:
#         print("\nTask Manager")
#         print("1. Criar tarefa")
#         print("2. Listar tarefas")
#         print("3. Atualizar tarefa")
#         print("4. Deletar tarefa")
#         print("5. Sair")
        
#         choice = input("Escolha uma opção: ")

#         if choice == "1":
#             title = input("Título: ")
#             desc = input("Descrição: ")
#             priority = input("Prioridade (Baixa, Média, Alta): ")
#             task = create_task(title, desc, priority)
#             save_tasks_to_file()
#             print("Tarefa criada:", task)

#         elif choice == "2":
#             print("Tarefas:")
#             for t in list_tasks():
#                 status = "✅" if t["done"] else "❌"
#                 print(f"{t['id']}. {t['title']} - {t['description']} - {t['priority']} [{status}]")

#         elif choice == "3":
#             task_id = int(input("ID da tarefa: "))
#             title = input("Novo título (ou Enter para manter): ")
#             desc = input("Nova descrição (ou Enter para manter): ")
#             priority = input("Nova prioridade (Baixa, Média, Alta ou Enter para manter): ")
#             status_input = input("Concluída? (s/n ou Enter para manter): ")

#             status = None
#             if status_input.lower() == "s":
#                 status = True
#             elif status_input.lower() == "n":
#                 status = False

#             updated = update_task(task_id, title or None, desc or None, status, priority or None)
#             save_tasks_to_file()
#             if updated:
#                 print("Tarefa atualizada:", updated)
#             else:
#                 print("Tarefa não encontrada.")

#         elif choice == "4":
#             task_id = int(input("ID da tarefa: "))
#             delete_task(task_id)
#             save_tasks_to_file()
#             print("Tarefa deletada.")

#         elif choice == "5":
#             break

#         else:
#             print("Opção inválida!")
