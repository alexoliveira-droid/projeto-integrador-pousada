import json
import os

# ==============================
# SISTEMA DIGITAL - POUSADA SÃO GONÇALO
# Cadastro de hóspedes + produtos + consumo
# ==============================

ARQUIVO_HOSPEDES = "hospedes.json"
ARQUIVO_PRODUTOS = "produtos.json"


# ---------- Funções de arquivo ----------
def carregar_json(nome_arquivo):
    """Carrega dados de um arquivo JSON."""
    if os.path.exists(nome_arquivo):
        try:
            with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except:
            return []
    return []


def salvar_json(nome_arquivo, dados):
    """Salva dados em um arquivo JSON."""
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)


# ---------- Carregamento inicial ----------
hospedes = carregar_json(ARQUIVO_HOSPEDES)
produtos = carregar_json(ARQUIVO_PRODUTOS)


# ---------- Menus ----------
def mostrar_menu():
    print("\n===== POUSADA SÃO GONÇALO - SISTEMA DIGITAL =====")
    print("1. Cadastrar hóspede")
    print("2. Listar hóspedes")
    print("3. Excluir hóspede")
    print("4. Cadastrar produto")
    print("5. Listar produtos")
    print("6. Registrar consumo do hóspede")
    print("7. Ver conta do hóspede")
    print("8. Sair")


# ---------- Hóspedes ----------
def cadastrar_hospede():
    print("\n--- Novo Cadastro de Hóspede ---")

    hospede = {
        "nome": input("Nome completo: ").strip(),
        "cpf": input("CPF: ").strip(),
        "telefone": input("Telefone: ").strip(),
        "cidade": input("Cidade/UF: ").strip(),
        "email": input("E-mail: ").strip(),
        "valor_hospedagem": ler_valor("Valor da hospedagem: R$ "),
        "consumos": []
    }

    hospedes.append(hospede)
    salvar_json(ARQUIVO_HOSPEDES, hospedes)

    print(f"\n✔ Hóspede '{hospede['nome']}' cadastrado com sucesso!")


def listar_hospedes():
    if not hospedes:
        print("\n[!] Nenhum hóspede cadastrado.")
        return False

    print("\n=== Hóspedes Registrados ===")
    for i, hospede in enumerate(hospedes, start=1):
        print(f"{i}. {hospede['nome']} | CPF: {hospede['cpf']} | Tel: {hospede['telefone']}")

    return True


def selecionar_hospede():
    if not listar_hospedes():
        return None

    try:
        numero = int(input("\nDigite o número do hóspede: "))
        indice = numero - 1

        if indice < 0 or indice >= len(hospedes):
            print("[!] Hóspede inválido.")
            return None

        return indice

    except:
        print("[!] Digite apenas números.")
        return None


def excluir_hospede():
    indice = selecionar_hospede()

    if indice is not None:
        removido = hospedes.pop(indice)
        salvar_json(ARQUIVO_HOSPEDES, hospedes)
        print(f"\n✔ Hóspede '{removido['nome']}' removido com sucesso!")


# ---------- Produtos ----------
def cadastrar_produto():
    print("\n--- Cadastro de Produto ---")

    produto = {
        "nome": input("Nome do produto: ").strip().lower(),
        "valor": ler_valor("Valor do produto: R$ ")
    }

    produtos.append(produto)
    salvar_json(ARQUIVO_PRODUTOS, produtos)

    print(f"\n✔ Produto '{produto['nome']}' cadastrado com sucesso!")


def listar_produtos():
    if not produtos:
        print("\n[!] Nenhum produto cadastrado.")
        return False

    print("\n=== Produtos Cadastrados ===")
    for i, produto in enumerate(produtos, start=1):
        print(f"{i}. {produto['nome'].title()} - R$ {produto['valor']:.2f}")

    return True


def buscar_produto_por_nome(nome):
    nome = nome.strip().lower()

    for produto in produtos:
        if produto["nome"] == nome:
            return produto

    return None


# ---------- Consumo ----------
def registrar_consumo():
    print("\n--- Registrar Consumo do Hóspede ---")

    indice_hospede = selecionar_hospede()
    if indice_hospede is None:
        return

    if not listar_produtos():
        print("[!] Cadastre produtos antes de registrar consumo.")
        return

    nome_produto = input("\nDigite o nome do produto consumido: ").strip().lower()
    produto = buscar_produto_por_nome(nome_produto)

    if produto is None:
        print("[!] Produto não encontrado. Cadastre o produto primeiro.")
        return

    quantidade = ler_inteiro("Quantidade consumida: ")

    consumo = {
        "produto": produto["nome"],
        "valor_unitario": produto["valor"],
        "quantidade": quantidade,
        "valor_total": produto["valor"] * quantidade
    }

    # Garante que hóspedes antigos também tenham a chave "consumos"
    if "consumos" not in hospedes[indice_hospede]:
        hospedes[indice_hospede]["consumos"] = []

    hospedes[indice_hospede]["consumos"].append(consumo)
    salvar_json(ARQUIVO_HOSPEDES, hospedes)

    print(f"\n✔ Consumo registrado para {hospedes[indice_hospede]['nome']}.")
    print(f"Produto: {produto['nome'].title()} | Total: R$ {consumo['valor_total']:.2f}")


def ver_conta_hospede():
    print("\n--- Conta do Hóspede ---")

    indice_hospede = selecionar_hospede()
    if indice_hospede is None:
        return

    hospede = hospedes[indice_hospede]

    if "consumos" not in hospede:
        hospede["consumos"] = []

    valor_hospedagem = float(hospede.get("valor_hospedagem", 0))
    total_consumo = sum(item["valor_total"] for item in hospede["consumos"])
    total_geral = valor_hospedagem + total_consumo

    print("\n================================")
    print(f"Hóspede: {hospede['nome']}")
    print(f"CPF: {hospede['cpf']}")
    print(f"Valor da hospedagem: R$ {valor_hospedagem:.2f}")
    print("--------------------------------")
    print("Consumos:")

    if not hospede["consumos"]:
        print("Nenhum consumo registrado.")
    else:
        for item in hospede["consumos"]:
            print(
                f"- {item['produto'].title()} | "
                f"Qtd: {item['quantidade']} | "
                f"Unitário: R$ {item['valor_unitario']:.2f} | "
                f"Total: R$ {item['valor_total']:.2f}"
            )

    print("--------------------------------")
    print(f"Total de consumo: R$ {total_consumo:.2f}")
    print(f"Total geral: R$ {total_geral:.2f}")
    print("================================")


# ---------- Validações simples ----------
def ler_valor(mensagem):
    while True:
        try:
            valor = input(mensagem).replace(",", ".")
            return float(valor)
        except:
            print("[!] Digite um valor válido. Exemplo: 25.50")


def ler_inteiro(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            if valor <= 0:
                print("[!] Digite uma quantidade maior que zero.")
            else:
                return valor
        except:
            print("[!] Digite apenas números inteiros.")


# ---------- Loop principal ----------
while True:
    mostrar_menu()
    opcao = input("Escolha: ").strip()

    if opcao == "1":
        cadastrar_hospede()
    elif opcao == "2":
        listar_hospedes()
    elif opcao == "3":
        excluir_hospede()
    elif opcao == "4":
        cadastrar_produto()
    elif opcao == "5":
        listar_produtos()
    elif opcao == "6":
        registrar_consumo()
    elif opcao == "7":
        ver_conta_hospede()
    elif opcao == "8":
        print("\nSistema encerrado.")
        break
    else:
        print("\n[!] Opção inválida.")
