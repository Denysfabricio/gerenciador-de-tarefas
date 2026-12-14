print("=== GERENCIADOR DE TAREFAS ===")
print ("")
print("1 - Adicionar tarefas")
print("2 - Ver tarefas")
print("3 - Sair")
print("4 - remover tarefas")
print("")
tarefas = []
while True:
   op = input("Escolha uma opção (ou 'outro' para continuar): ")
   if op == "1":
      tarefa =input("Digite uma tarefa: ")
      if tarefa == "outro":
         continue
      tarefas.append(tarefa)
   elif op == "outro":
      continue
   if op == "2":
      if len(tarefas) == 0:
         print("Nenhuma tarefa cadastrada.")
         continue
      print("\nSuas tarefas: ")
      for numero, tarefa in enumerate(tarefas, start=1):
        print(numero, tarefa)
   elif op == "outro":
      continue  
   if op == "3":
      break
   if op not in ["1","2","3","4"]:
      print("você precisa digitar o que foi sugerido! ")
      continue
   if op == "4":
      if len(tarefas) == 0:
         print("Nenhuma tarefa para ser removida.")
         continue
      remo = input("Digite o número da tarefa que você deseja remover (se esqueceu, digite 'outro' para voltar ao inicio): ")
      if remo == "outro":  
         continue
      if not remo.isdigit():
               print("Digite um número válido ou 'outro'.")
               continue
      if int(remo) < 1 or int(remo) > len(tarefas):
          print("Número de tarefa inválido!.")
          continue
      tarefas.pop(int(remo) - 1)
      