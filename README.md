# Sistema Bancário V2 - Python

Este projeto é a implementação de um sistema bancário simples em Python, desenvolvido com foco nos princípios da Programação Orientada a Objetos (POO).

O sistema foi modelado a partir de um diagrama de classes UML para garantir uma estrutura coesa e escalável, representando entidades como Clientes, Contas e Transações através de objetos.

## 🚀 Funcionalidades

- [x] **Gestão de Clientes:** Cadastrar novos clientes (Pessoa Física).
- [x] **Criação de Contas:** Criar contas correntes vinculadas a um cliente existente.
- [x] **Operações Bancárias:**
    - Realizar **Depósitos** em uma conta.
    - Efetuar **Saques** com regras de negócio (limite de valor e quantidade de saques diários).
- [x] **Histórico:** Consultar o **Extrato** detalhado de transações de uma conta.
- [x] **Listagem:** Visualizar todas as contas criadas no sistema.

## 🛠️ Tecnologias e Conceitos Aplicados

* **Linguagem:** Python 3
* **Programação Orientada a Objetos (POO):**
    * **Encapsulamento:** Agrupamento de dados e comportamentos em classes.
    * **Herança:** Utilização de classes base e derivadas (`PessoaFisica` -> `Cliente`, `Conta` -> `ContaCorrente`).
    * **Polimorfismo:** Implementação de um método `registrar` comum para diferentes tipos de `Transacao`.
    * **Abstração:** Uso de classes abstratas (`Transacao`) para definir contratos.
* **Versionamento:** Controle de versão realizado com **Git** e **GitHub**.

## ⚙️ Como Executar

1.  Clone este repositório:
    ```bash
    git clone <URL_DO_SEU_REPOSITORIO_AQUI>
    ```
2.  Navegue até a pasta do projeto:
    ```bash
    cd <NOME_DA_PASTA_DO_PROJETO>
    ```
3.  Execute o script principal:
    ```bash
    python main.py
    ```

## 👨‍💻 Autor

- **[Seu Nome Aqui]**