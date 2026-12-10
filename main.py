#5. Primeiro desafio — Estrutura e cadastro
#Comece criando:
#- Uma lista vazia chamada lista_de_produtos.
#- Uma função cadastrar_produto().
#- A função deve pedir nome, preço e quantidade.
#- Deve retornar um dicionário com os três dados.
#- Crie uma função apresentar_produto(produto) para exibir as informações.
import json

print('-' * 15)
print('ESTOQUE')
print('-'* 15)

#carregar json
with open ('produtos.json', 'r') as arquivo:
  lista_de_produtos = json.load(arquivo)

#1
def cadastrar_produto():
  nome = input('Nome do produto: ')
  preco = float(input('Preço do produto: '))
  qtd = int(input('Quantidade: '))
  return {'nome': nome, 'preco': preco, 'quantidade': qtd}

#apresentação
def apresentar_produto(produto):
  print(f"""NOME: {produto['nome']}
PREÇO: R${produto['preco']}
QUANTIDADE: {produto['quantidade']}""")

#2
def listar_produtos(lista):
  for produto in lista:
    apresentar_produto(produto)

#3
def buscar_produto(lista):
  buscar = input('Digite o nome do produto que você deseja: ')
  encontrado = False

  for produto in lista:
    if produto['nome'].lower() == buscar.lower():
      apresentar_produto(produto)
      encontrado = True

  if encontrado == False:
    print('Produto não encontrado!')

#4
def atualizar_produto(lista):
  buscar = input('Digite o nome do produto que você deseja atualizar: ')

  encontrado = False

  for produto in lista:
    if produto['nome'].lower() == buscar.lower():
      apresentar_produto(produto)
      encontrado = True

      atualizar = input('O que você deseja atualizar? (N(nome)/P(preço)/Q(quantidade): ')

      if atualizar.upper() == 'N':
        atualizar_nome = input('Digite o novo nome: ')
        produto['nome'] = atualizar_nome
        print('NOME ATUALIZADO!')
        break

      elif atualizar.upper() == 'P':
        atualizar_preco = float(input('Digite o novo preço: '))
        produto['preco'] = atualizar_preco
        print('PREÇO ATUALIZADO!')
        break

      elif atualizar.upper() == 'Q':
        atualizar_qtd = int(input('Digite a nova quantidade: '))
        produto['quantidade'] = atualizar_qtd
        print('QUANTIDADE ATUALIZADA!')
        break

      else:
        print('Opção inválida!')


  if encontrado == False:
    print('Produto não encontrado!')

#5
def remover_produto(lista):

  buscar = input('Qual produto você quer deletar: ')
  encontrado = False

  for produto in lista:
    if produto['nome'] == buscar:
      apresentar_produto(produto)
      encontrado = True

      deletar = input('Deseja deletar o produto? (S/N): ')
      if deletar.upper() == 'S':
        lista.remove(produto)
        print('Produto excluído!')
        break
      elif deletar.upper() == 'N':
        print('Saindo...')
      else:
        print('Opção inválida!')

  if encontrado == False:
    print('Produto não encontrado!')

def resumo_estoque(lista):

  quantidade_produtos = len(lista)
  total = 0
  for produto in lista:
    valor_total = produto['preco'] * produto['quantidade']
    total += valor_total
  print(f'''PRODUTOS CADASTRADOS: {quantidade_produtos}
  PREÇO TOTAL DO ESTOQUE: {total}''')

#salvar json
def salvar_produtos(lista_de_produtos):
  with open ('produtos.json', 'w') as arquivo:
    json.dump(lista_de_produtos, arquivo, indent=4)
  
while True:
  print("""
1 - Cadastrar produto
2 - Listar produtos
3 - Buscar produto
4 - Atualizar produto
5 - Excluir produto
6 - Resumo do estoque
0 - Sair
""")
  try:
    opcao = int(input('Digite a opção que você deseja: '))
  except ValueError:
    print('Digite apenas números!')
    continue
  if opcao == 0:
    print('Saindo!')
    break
  elif opcao == 1:
    novo_prod = cadastrar_produto()
    lista_de_produtos.append(novo_prod)
    salvar_produtos(lista_de_produtos) 
  elif opcao == 2:
    listar_produtos(lista_de_produtos)
  elif opcao == 3:
    buscar_produto(lista_de_produtos)
  elif opcao == 4:
    atualizar_produto(lista_de_produtos)
    salvar_produtos(lista_de_produtos) 
  elif opcao == 5:
    remover_produto(lista_de_produtos)
    salvar_produtos(lista_de_produtos)
  elif opcao == 6:
    resumo_estoque(lista_de_produtos)
  else:
    print('opcão inválida!')