import itertools
import sys

def calcular_digito(cpf_base: str) -> str:
    """
    Calcula os dois dígitos verificadores de um CPF base (9 dígitos).
    """
    def soma_peso(cpf_parcial, pesos):
        return sum(int(dig) * peso for dig, peso in zip(cpf_parcial, pesos))

    # Primeiro dígito
    soma = soma_peso(cpf_base, range(10, 1, -1))
    dig1 = (soma * 10 % 11) % 10

    # Segundo dígito
    soma = soma_peso(cpf_base + str(dig1), range(11, 1, -1))
    dig2 = (soma * 10 % 11) % 10

    return f"{dig1}{dig2}"


def cpf_valido(cpf: str) -> bool:
    """
    Verifica se um CPF é válido.
    """
    if len(cpf) != 11 or not cpf.isdigit():
        return False

    base = cpf[:9]
    digitos = cpf[9:]
    return calcular_digito(base) == digitos

def gerar_cpfs_possiveis(padrao: str):
    """
    Gera todos os CPFs válidos que batem com o padrão informado.
    Exemplo: 123??????89
    """
    if len(padrao) != 11:
        raise ValueError("O CPF deve ter 11 caracteres (use ? para dígitos desconhecidos).")

    indices = [i for i, ch in enumerate(padrao) if ch == "?"]

    if len(indices) > 6:
        raise ValueError("O CPF não pode ter mais de 6 dígitos desconhecidos ('?').")

    if not all(ch.isdigit() or ch == '?' for ch in padrao):
        raise ValueError("O padrão deve conter apenas dígitos ou '?'.")
    
    print(f"Indices dos '?' encontrados: {indices}")
    print(f"Total de '?' encontrados: {len(indices)}")

    total_possibilidades = 10 ** len(indices)
    print(f"Total de possibilidades a serem geradas: {total_possibilidades}")

    for digitos in itertools.product("0123456789", repeat=len(indices)):
        cpf_lista = list(padrao)
        for idx, valor in zip(indices, digitos):
            cpf_lista[idx] = valor
        cpf_teste = "".join(cpf_lista)

        if cpf_valido(cpf_teste):
            yield cpf_teste


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python main.py <cpf_com_?>")
        sys.exit(1)

    padrao = sys.argv[1]
    print(f"Gerando CPFs possíveis para o padrão: {padrao}\n")

    encontrados = list(gerar_cpfs_possiveis(padrao))

    if encontrados:
      ## salvar on file
      with open("cpfs_validos.txt", "w") as arquivo:
          for cpf in encontrados:
              arquivo.write(f"{cpf}\n")
    else:
        print("Nenhum CPF válido encontrado para esse padrão.")

    print(f"\nTotal de CPFs válidos encontrados: {len(encontrados)}")
    print("\nProcesso concluído.")