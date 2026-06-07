# Documentação do Uso de IA no Projeto

## Introdução

Este documento registra os pontos onde ferramentas de IA foram utilizadas para apoiar o desenvolvimento, validação e refinamento do Sistema Inteligente de Monitoramento Espacial (Missão Aurora-11).

O uso de IA foi limitado a tarefas de revisão, validação e refinamento, mantendo o núcleo lógico e estrutural como desenvolvimento próprio.

---

## 1. Refinamento de Mensagens de Alerta

**Atividades:**

- Assistência na formulação de recomendações técnicas precisas e acionáveis para cada tipo de alerta
- Validação da clareza e objetividade das mensagens geradas aos operadores
- Revisão de terminologia técnica para garantir compreensão em situações críticas

**Resultado:** Mensagens mais diretas e com recomendações estruturadas em três níveis (CRÍTICO, ALERTA, NORMAL)

---

## 2. Validação de Regras de Diagnóstico

**Atividades:**

- Revisão da expressão booleana principal para garantir cobertura de cenários críticos
- Verificação de consistência nas prioridades de alerta (energia, comunicação, radiação)
- Validação de valores limiares (reserva < 35%, qualidade < 30%, radiação > 70)

**Resultado:** Regras lógicas validadas e coerentes com os requisitos da missão

---

## 3. Design e Escolha de Estruturas de Dados

**Atividades:**

- Orientação na seleção de estruturas adequadas ao caso de uso:
  - **Fila** para alertas (FIFO - processamento em ordem de chegada)
  - **Pilha** para eventos críticos (LIFO - acesso ao evento mais recente)
  - **Dicionários** para status de módulos (acesso O(1))
  - **Listas** para séries temporais
  - **Matriz** para dados de telemetria multidimensionais
- Avaliação de performance e adequação estrutural

**Resultado:** Estruturas de dados alinhadas com objetivos operacionais

---

## 4. Padronização de Código e Nomenclatura

**Atividades:**

- Assistência na nomenclatura consistente de variáveis e funções
- Revisão de legibilidade do código Python
- Validação de padrões de função (argumentos, retornos, efeitos colaterais)

**Resultado:** Código mais limpo, consistente e fácil de manutenção

---

## 5. Brainstorming de Cenários de Teste

**Atividades:**

- Sugestão de casos de teste edge case:
  - Radiação extrema simultânea com falha de comunicação
  - Falha múltipla de módulos críticos
  - Geração zero com reserva em queda
  - Inconsistências propositais nos dados
- Validação de cobertura de cenários

**Resultado:** Dados de teste mais robustos e abrangentes

---

## 6. Refinamento da Técnica de Previsão

**Atividades:**

- Avaliação da abordagem de extrapolação simples vs. alternativas
- Validação da fórmula de previsão (média de queda)
- Revisão do cálculo de percentual de queda para recomendações

**Resultado:** Método de previsão validado e funcional para o escopo do projeto

---

## Conclusão

O uso de IA foi instrumental em tarefas de validação, refinamento e revisão, permitindo uma entrega mais robusta e bem documentada. O desenvolvimento lógico, estrutural e das decisões principais permaneceu como responsabilidade direta do projeto.
