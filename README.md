# Missão Aurora-11 - Sistema Inteligente de Monitoramento Espacial

## Equipe

Nome da equipe:  

- Dayse Borges de Sousa - rm573029
- Lucas Sousa - rm573029

## Resumo do problema

Este projeto desenvolve um sistema inteligente de monitoramento para uma missão espacial experimental. O sistema recebe dados simulados de telemetria, interpreta o estado dos módulos críticos, identifica riscos, gera alertas automáticos e apresenta recomendações técnicas.

O objetivo é apoiar decisões operacionais em um cenário com energia limitada, comunicação instável, radiação elevada e possíveis inconsistências nos dados.

## Dados analisados

O sistema utiliza dados simulados contendo:

- status binário de módulos críticos;
- geração solar;
- geração eólica;
- consumo energético;
- reserva de energia;
- temperatura interna e externa;
- nível de radiação;
- qualidade da comunicação;
- velocidade do vento;
- log de eventos operacionais.

## Estruturas de dados utilizadas

### Listas

Foram usadas para armazenar séries de dados, como reserva de energia, consumo e leituras por horário.

### Fila

Foi usada para organizar os alertas gerados pelo sistema em ordem de chegada.

### Pilha

Foi usada para registrar os últimos eventos críticos analisados, permitindo consultar primeiro o evento mais recente.

### Dicionário

Foi usado para acessar rapidamente o status dos módulos pelo nome.

### Hierarquia

Foi representada por dicionários aninhados, separando áreas como energia e habitat.

### Matriz

Foi usada para representar leituras por horário e variável.

## Regras lógicas principais

A principal expressão booleana do diagnóstico foi:

```python
missao_critica = (
    suporte_vida == 0 or
    reserva_energia < 35 and consumo > geracao_total or
    comunicacao == 0 or
    qualidade_comunicacao < 30 or
    radiacao > 70
)
```

Essa regra classifica a missão como crítica quando existe falha no suporte à vida, energia em nível perigoso, comunicação comprometida ou radiação elevada.

### Técnica de previsão

A técnica utilizada foi a extrapolação simples de tendência.

O sistema calcula a variação média da reserva de energia entre os ciclos anteriores e estima a reserva do próximo ciclo.

Exemplo:

Reservas analisadas:

```txt
88, 81, 73, 61, 47, 32
```

Média de queda:

```txt
-11,2%
```

Previsão:

```txt
20,8%
```

Como a reserva prevista ficou abaixo de 25%, o sistema recomenda ativar o modo de emergência energética.

### Como executar

No terminal, execute:

```bash
python -X utf8 src/sistema.py
```

### Exemplo de entrada

Arquivo:

```txt
data/dados.csv
```

Exemplo de linha:

```txt
20:00,20,15,105,32,31,-75,74,28,44
```

Exemplo de saída

```txt
STATUS GERAL DA MISSÃO:
CRÍTICO

Reserva prevista para o próximo ciclo: 20.80%

[CRÍTICO] Reserva de energia baixa e consumo maior que a geração.
Recomendação: Ativar modo de economia, desligar laboratório e priorizar suporte à vida.
```

### Recomendações geradas

O sistema pode recomendar:

- ativar modo de economia;
- desligar laboratório;
- priorizar suporte à vida;
- ativar canal de emergência;
- verificar sensores inconsistentes;
- suspender atividades externas;
- mover tripulação para área protegida.

### Link do vídeo

```txt
https://drive.google.com/file/d/1qZh0ny-IDxihGD2QH7OAtRCQRH8EoelO/view?usp=sharing
```

### Conclusões e aprendizados

O projeto permitiu aplicar conceitos de lógica, estruturas de dados, análise simples e tomada de decisão em um cenário de missão espacial. A solução mostra como dados simulados podem ser organizados e interpretados para gerar diagnósticos automáticos e recomendações técnicas.
