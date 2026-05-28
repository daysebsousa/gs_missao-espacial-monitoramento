import csv

def ler_dados_csv(caminho):
    dados = []

    with open(caminho, "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)

        for linha in leitor:
            registro = {
                "horario": linha["horario"],
                "geracao_solar": float(linha["geracao_solar"]),
                "geracao_eolica": float(linha["geracao_eolica"]),
                "consumo": float(linha["consumo"]),
                "reserva_energia": float(linha["reserva_energia"]),
                "temp_interna": float(linha["temp_interna"]),
                "temp_externa": float(linha["temp_externa"]),
                "radiacao": float(linha["radiacao"]),
                "qualidade_comunicacao": float(linha["qualidade_comunicacao"]),
                "vento": float(linha["vento"])
            }

            dados.append(registro)

    return dados


def gerar_alerta(fila_alertas, severidade, mensagem, recomendacao):
    alerta = {
        "severidade": severidade,
        "mensagem": mensagem,
        "recomendacao": recomendacao
    }

    fila_alertas.append(alerta)


def prever_reserva_energia(reservas):
    quedas = []

    for i in range(1, len(reservas)):
        diferenca = reservas[i] - reservas[i - 1]
        quedas.append(diferenca)

    soma = 0

    for queda in quedas:
        soma += queda

    media_queda = soma / len(quedas)

    proxima_reserva = reservas[-1] + media_queda

    return proxima_reserva, media_queda


def classificar_modulos(modulos):
    tabela_status = {}

    for nome, valor in modulos.items():
        if valor == 1:
            tabela_status[nome] = "NORMAL"
        else:
            tabela_status[nome] = "CRÍTICO"

    return tabela_status


def analisar_missao(dados, modulos):
    fila_alertas = []
    pilha_eventos_criticos = []

    ultimo = dados[-1]

    geracao_total = ultimo["geracao_solar"] + ultimo["geracao_eolica"]
    consumo = ultimo["consumo"]
    reserva = ultimo["reserva_energia"]
    radiacao = ultimo["radiacao"]
    qualidade_comunicacao = ultimo["qualidade_comunicacao"]
    temp_interna = ultimo["temp_interna"]

    # Regra 1: energia baixa
    if reserva < 35 and consumo > geracao_total:
        gerar_alerta(
            fila_alertas,
            "CRÍTICO",
            "Reserva de energia baixa e consumo maior que a geração.",
            "Ativar modo de economia, desligar laboratório e priorizar suporte à vida."
        )
        pilha_eventos_criticos.append("Energia em estado crítico")

    elif reserva < 50:
        gerar_alerta(
            fila_alertas,
            "ALERTA",
            "Reserva de energia em queda.",
            "Reduzir consumo de sistemas não prioritários."
        )

    else:
        gerar_alerta(
            fila_alertas,
            "NORMAL",
            "Reserva de energia dentro da faixa segura.",
            "Manter monitoramento contínuo."
        )

    # Regra 2: comunicação comprometida
    if modulos["comunicacao"] == 0 or qualidade_comunicacao < 30:
        gerar_alerta(
            fila_alertas,
            "CRÍTICO",
            "Comunicação comprometida.",
            "Ativar canal de emergência e reduzir envio de dados não prioritários."
        )
        pilha_eventos_criticos.append("Falha de comunicação")

    # Regra 3: inconsistência proposital
    if modulos["comunicacao"] == 1 and qualidade_comunicacao < 30:
        gerar_alerta(
            fila_alertas,
            "ALERTA",
            "Inconsistência detectada: módulo de comunicação ativo, mas qualidade abaixo de 30%.",
            "Verificar sensor de comunicação e antena principal."
        )
        pilha_eventos_criticos.append("Inconsistência em comunicação")

    # Regra 4: radiação elevada
    if radiacao > 70:
        gerar_alerta(
            fila_alertas,
            "CRÍTICO",
            "Nível de radiação elevado.",
            "Mover tripulação para área protegida e suspender atividades externas."
        )
        pilha_eventos_criticos.append("Radiação elevada")

    elif radiacao > 50:
        gerar_alerta(
            fila_alertas,
            "ALERTA",
            "Radiação acima do ideal.",
            "Reduzir exposição externa e acompanhar tendência."
        )

    # Regra 5: temperatura interna
    if temp_interna > 30:
        gerar_alerta(
            fila_alertas,
            "ALERTA",
            "Temperatura interna acima da faixa confortável.",
            "Ajustar controle térmico do habitat."
        )

    # Regra 6: suporte à vida
    if not modulos["suporte_vida"]:
        gerar_alerta(
            fila_alertas,
            "CRÍTICO",
            "Falha no suporte à vida.",
            "Prioridade máxima: restaurar oxigênio, pressão e controle térmico."
        )
        pilha_eventos_criticos.append("Falha no suporte à vida")

    # Diagnóstico principal
    missao_critica = (
        modulos["suporte_vida"] == 0 or
        reserva < 35 and consumo > geracao_total or
        modulos["comunicacao"] == 0 or
        qualidade_comunicacao < 30 or
        radiacao > 70
    )

    if missao_critica:
        status_geral = "CRÍTICO"
    elif reserva < 50 or radiacao > 50 or temp_interna > 30:
        status_geral = "ALERTA"
    else:
        status_geral = "NORMAL"

    return status_geral, fila_alertas, pilha_eventos_criticos


def ordenar_alertas_por_severidade(alertas):
    prioridade = {
        "CRÍTICO": 1,
        "ALERTA": 2,
        "NORMAL": 3
    }

    alertas_ordenados = sorted(alertas, key=lambda alerta: prioridade[alerta["severidade"]])

    return alertas_ordenados


def exibir_resultados(dados, modulos, hierarquia, matriz_leituras):
    print("=" * 60)
    print("SISTEMA INTELIGENTE DE MONITORAMENTO ESPACIAL")
    print("Missão Aurora-11")
    print("=" * 60)

    print("\nSTATUS DOS MÓDULOS:")
    tabela_status = classificar_modulos(modulos)

    for modulo, status in tabela_status.items():
        print(f"- {modulo}: {status}")

    status_geral, fila_alertas, pilha_eventos_criticos = analisar_missao(dados, modulos)

    print("\nSTATUS GERAL DA MISSÃO:")
    print(status_geral)

    print("\nHIERARQUIA DA MISSÃO:")
    for area, subsistemas in hierarquia.items():
        print(f"\n{area.upper()}:")
        for nome, estado in subsistemas.items():
            print(f"  - {nome}: {estado}")

    print("\nMATRIZ DE LEITURAS:")
    print("Horário | Solar | Eólica | Consumo | Reserva")
    for linha in matriz_leituras:
        print(f"{linha[0]} | {linha[1]} | {linha[2]} | {linha[3]} | {linha[4]}")

    reservas = []

    for registro in dados:
        reservas.append(registro["reserva_energia"])

    previsao, media_queda = prever_reserva_energia(reservas)

    print("\nANÁLISE DE PREVISÃO:")
    print(f"Reservas analisadas: {reservas}")
    print(f"Média de variação por ciclo: {media_queda:.2f}%")
    print(f"Reserva prevista para o próximo ciclo: {previsao:.2f}%")

    if previsao < 25:
        print("Decisão baseada na previsão: ativar modo de emergência energética.")
    elif previsao < 40:
        print("Decisão baseada na previsão: reduzir consumo preventivamente.")
    else:
        print("Decisão baseada na previsão: manter operação normal monitorada.")

    print("\nALERTAS GERADOS:")
    alertas_ordenados = ordenar_alertas_por_severidade(fila_alertas)

    for alerta in alertas_ordenados:
        print(f"\n[{alerta['severidade']}] {alerta['mensagem']}")
        print(f"Recomendação: {alerta['recomendacao']}")

    print("\nÚLTIMOS EVENTOS CRÍTICOS ANALISADOS:")
    if len(pilha_eventos_criticos) == 0:
        print("Nenhum evento crítico registrado.")
    else:
        while len(pilha_eventos_criticos) > 0:
            evento = pilha_eventos_criticos.pop()
            print(f"- {evento}")

    print("\nLOG DE EVENTOS SIMULADOS:")
    eventos = [
        "00:10 - Inicialização do sistema de telemetria",
        "01:30 - Ajuste automático de geração solar",
        "03:20 - Pequena oscilação no consumo",
        "06:45 - Reinicialização do sensor térmico",
        "09:15 - Mudança de prioridade para economia parcial",
        "12:40 - Alerta de radiação moderada",
        "16:25 - Falha temporária no laboratório",
        "20:05 - Comunicação abaixo da qualidade mínima"
    ]

    for evento in eventos:
        print(f"- {evento}")


def main():
    caminho = "data/dados.csv"

    dados = ler_dados_csv(caminho)

    modulos = {
        "suporte_vida": 1,
        "energia": 1,
        "comunicacao": 1,
        "habitat": 1,
        "laboratorio": 0,
        "armazenamento": 1
    }

    hierarquia = {
        "energia": {
            "solar": "ativo",
            "eolica": "ativo",
            "baterias": "alerta"
        },
        "habitat": {
            "oxigenio": "normal",
            "temperatura": "alerta",
            "comunicacao": "critico"
        }
    }

    matriz_leituras = []

    for registro in dados:
        linha = [
            registro["horario"],
            registro["geracao_solar"],
            registro["geracao_eolica"],
            registro["consumo"],
            registro["reserva_energia"]
        ]

        matriz_leituras.append(linha)

    exibir_resultados(dados, modulos, hierarquia, matriz_leituras)


main()