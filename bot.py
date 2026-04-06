
import time

# histórico (simulação)
historico = []

def analisar_padrao(historico):
    if len(historico) < 5:
        return None

    ultimos = historico[-5:]

    # padrão 1: repetição 3x (ex: azul azul azul)
    if ultimos[-1] == ultimos[-2] == ultimos[-3]:
        return "vermelho" if ultimos[-1] == "azul" else "azul"

    # padrão 2: alternando (azul vermelho azul vermelho)
    if ultimos[-1] != ultimos[-2] and ultimos[-2] != ultimos[-3]:
        return ultimos[-2]

    # padrão 3: quebra de sequência (azul azul vermelho)
    if ultimos[-3] == ultimos[-2] and ultimos[-1] != ultimos[-2]:
        return ultimos[-2]

    return None

# simulação de entrada de dados
dados_fake = ["azul","azul","azul","vermelho","azul","vermelho","vermelho","azul"]

for cor in dados_fake:
    historico.append(cor)

    sinal = analisar_padrao(historico)

    if sinal:
        print(f"SINAL: Entrar no {sinal}")

    time.sleep(2)
