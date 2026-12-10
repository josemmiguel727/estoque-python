# 📦 Gerenciador de Estoque

Um sistema de gerenciamento de estoque desenvolvido em **Python**, com persistência de dados em JSON. O projeto foi criado para praticar conceitos de programação e aplicar conhecimentos de **Quality Assurance (QA)** por meio de testes funcionais.

## 🚀 Funcionalidades

- [x] Cadastro de produtos
- [x] Listagem de produtos
- [x] Busca de produtos
- [x] Atualização de informações
- [x] Exclusão de produtos
- [x] Resumo financeiro do estoque
- [x] Persistência de dados com JSON
- [x] Tratamento de entradas inválidas no menu

## 🛠️ Tecnologias utilizadas

- **Python:** lógica de programação, funções, listas e dicionários.
- **JSON:** armazenamento e persistência dos dados.
- **Git e GitHub:** versionamento e publicação do projeto.

## 🧪 Testes e Quality Assurance

Além do desenvolvimento, o sistema passou por uma rodada de testes funcionais manuais, com o objetivo de verificar se suas funcionalidades apresentam os resultados esperados.

Foram validados cenários como:

- Cadastro com dados válidos e entradas inválidas.
- Busca de produtos existentes e inexistentes.
- Atualização e exclusão de registros.
- Validação dos cálculos do resumo do estoque.
- Persistência das informações após reiniciar o programa.
- Comportamento do menu diante de opções inválidas.

**Resultado:** todos os cenários da checklist de testes foram executados com sucesso.

## 📚 Aprendizados

Durante o desenvolvimento, foram praticados conceitos importantes:

- Estruturas de dados: listas e dicionários.
- Funções com parâmetros e retornos.
- Estruturas condicionais e de repetição.
- Tratamento de exceções (`try/except`).
- Manipulação de arquivos.
- Serialização e desserialização com JSON.
- Operações CRUD (Create, Read, Update e Delete).
- Testes funcionais e identificação de possíveis falhas.

## ▶️ Como executar

**1.** Clone o repositório:

```bash
git clone (https://github.com/josemmiguel727/estoque-python)
```

**2.** Entre na pasta do projeto:

```bash
cd estoque-python
```

**3.** Execute o programa:

```bash
py main.py
```

Certifique-se de que o arquivo `produtos.json` esteja presente na pasta do projeto e contenha inicialmente `[]`.

---

**Projeto desenvolvido para fins de aprendizado e prática em Python e Quality Assurance.**
