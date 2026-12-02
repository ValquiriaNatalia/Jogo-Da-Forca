import random

palavras =  [
    "BOA VIAGEM", "RECIFE ANTIGO", "SANTO ANTONIO", "IBURA", "CORDEIRO",
    "ILHA DO LEITE", "NOVA DESCOBERTA", "DERBY", "ESPINHEIRO", "AREIAS",
    "GRACAS", "JAQUEIRA", "PARNAMIRIM", "TAMARINEIRA", "CASA FORTE",
    "APIPUCOS", "MONTEIRO", "CAXANGA", "JOANA BEZERRA", "MADALENA"
]
forca_desenhos = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]

max_erros = len(forca_desenhos) - 1

while True:
    print("\n=== JOGO DA FORCA ===")
    nome = input("Qual é o seu nome? ")
    print("\n=== BEM VINDO AO JOGO,", nome, "===")
    print("1 - Nova partida")
    print("2 - Sair")
    opcao = input("Escolha uma opção: ").strip()

    match opcao:
        case "2":
            print("Encerrando o programa...")
            break
        case "1":
            palavra_secreta = random.choice(palavras)
            letras_certas = []
            letras_erradas = []
            letras_usadas = []
            erros = 0

            while erros < max_erros:
                exibicao = ""
                for letra in palavra_secreta:
                    if letra in letras_certas:
                        exibicao = exibicao + letra + " "
                    else:
                        exibicao = exibicao + "_ "

                restantes = max_erros - erros
                print(forca_desenhos[erros])
                print("Palavra:", exibicao)
                print("Letras já utilizadas:", letras_usadas)
                print("Erros:", erros, "/", max_erros, "\nTentativas restantes:", restantes)

                faltam_letras = False
                for letra in palavra_secreta:
                    if letra not in letras_certas:
                        faltam_letras = True
                        break

                if not faltam_letras:
                    print("\nParabéns! Você venceu! A palavra era:", palavra_secreta)
                    break

                palpite = input("Digite uma letra: ").strip().upper()

                if len(palpite) != 1 or not palpite.isalpha():
                    print("Digite apenas UMA letra válida.")
                elif palpite in letras_usadas:
                    print("Você já tentou essa letra.")
                elif palpite in palavra_secreta:
                    letras_usadas.append(palpite)
                    letras_certas.append(palpite)
                    print("Acertou!")
                else:
                    letras_usadas.append(palpite)
                    letras_erradas.append(palpite)
                    erros = erros + 1
                    print("Errou!")

            if erros == max_erros:
                print(forca_desenhos[erros])
                print("\nVocê perdeu! Acabaram as tentativas. A palavra era:", palavra_secreta)
        case _:
            print("Opção inválida! Escolha 1 ou 2.")