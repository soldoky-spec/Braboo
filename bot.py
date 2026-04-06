import time

# Histórico de resultados (simulação)
historico = ["azul", "vermelho", "azul", "azul", "vermelho"]

def analisar_padrao(historico):
    if len(historico) < 3:
        return None
    
    ultimos = historico[-3:]
    
    # padrão de repetição
    if ultimos[0] == ultimos[1] == ultimos[2]:
        if ultimos[0] == "azul":
            return "vermelho"
        else:
            return "azul"
    
    return None

while True:
    sinal = analisar_padrao(historico)
    
    if sinal:
        print(f"SINAL: Entrar no {sinal}")
    
    time.sleep(5)
