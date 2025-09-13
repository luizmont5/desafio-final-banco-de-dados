# DOCUMENTAÇÃO DAS CONSULTAS SQL - SISTEMA VELOZCAR

## Visão Geral

Este documento apresenta a análise detalhada das consultas SQL implementadas no sistema da concessionária VelozCar, explicando cada consulta, seus resultados esperados e os insights práticos para a gestão do negócio.

---

## 1. RELATÓRIO DE RECEITA POR FUNCIONÁRIO

### Consulta SQL
```sql
SELECT 
    f.nome_completo AS funcionario,
    f.cargo,
    COUNT(c.cod_contrato) AS total_contratos,
    SUM(c.valor_total) AS receita_total,
    AVG(c.valor_total) AS ticket_medio
FROM FUNCIONARIO f
INNER JOIN CONTRATO_ALUGUEL c ON f.cod_funcionario = c.cod_funcionario
WHERE f.status_ativo = TRUE
GROUP BY f.cod_funcionario, f.nome_completo, f.cargo
ORDER BY receita_total DESC;
```

### Objetivo
Identificar quais funcionários estão gerando mais receita para a empresa através dos contratos de aluguel processados.

### Resultados Esperados
- **Roberto Lima (Vendedor)**: 4 contratos, R$ 2.805,00 receita total, R$ 701,25 ticket médio
- **Maria Fernanda Costa (Vendedora)**: 4 contratos, R$ 2.480,00 receita total, R$ 620,00 ticket médio
- **Carlos Alberto Silva (Gerente Geral)**: 0 contratos (não processa vendas diretamente)

### Insights Práticos
- **Performance Individual**: Permite identificar os melhores vendedores para programas de incentivo
- **Capacitação**: Funcionários com menor performance podem receber treinamento adicional
- **Meta de Vendas**: Estabelecer metas baseadas no histórico de cada funcionário
- **Comissões**: Calcular comissões baseadas na receita gerada por cada vendedor

---

## 2. ANÁLISE DE VEÍCULOS MAIS LUCRATIVOS

### Consulta SQL
```sql
SELECT 
    v.placa,
    v.modelo,
    v.marca,
    COUNT(c.cod_contrato) AS total_alugueis,
    SUM(c.valor_total) AS receita_total,
    AVG(c.valor_total) AS valor_medio_aluguel,
    MAX(c.data_fim) AS ultimo_aluguel
FROM VEICULO v
LEFT JOIN CONTRATO_ALUGUEL c ON v.cod_veiculo = c.cod_veiculo
GROUP BY v.cod_veiculo, v.placa, v.modelo, v.marca
ORDER BY receita_total DESC;
```

### Objetivo
Identificar quais veículos estão gerando mais receita e são mais procurados pelos clientes.

### Resultados Esperados
- **DEF-5678 (Corolla 2023)**: 1 aluguel, R$ 650,00 receita total, R$ 650,00 valor médio
- **ABC-1234 (Civic 2022)**: 1 aluguel, R$ 600,00 receita total, R$ 600,00 valor médio
- **VWX-9753 (Cruze 2023)**: 1 aluguel, R$ 875,00 receita total, R$ 875,00 valor médio

### Insights Práticos
- **Estratégia de Frota**: Investir em mais veículos dos modelos mais lucrativos
- **Precificação**: Ajustar valores de diária baseado na demanda
- **Marketing**: Destacar veículos populares nas campanhas publicitárias
- **Renovação**: Priorizar renovação da frota com modelos de maior retorno

---

## 3. RELATÓRIO DE MANUTENÇÕES POR VEÍCULO

### Consulta SQL
```sql
SELECT 
    v.placa,
    v.modelo,
    v.marca,
    COUNT(m.cod_manutencao) AS total_manutencoes,
    SUM(m.custo_manutencao) AS custo_total_manutencao,
    AVG(m.custo_manutencao) AS custo_medio_manutencao,
    MAX(m.data_manutencao) AS ultima_manutencao
FROM VEICULO v
LEFT JOIN MANUTENCAO m ON v.cod_veiculo = m.cod_veiculo
GROUP BY v.cod_veiculo, v.placa, v.modelo, v.marca
ORDER BY custo_total_manutencao DESC;
```

### Objetivo
Monitorar os custos de manutenção por veículo para identificar problemas e otimizar a gestão da frota.

### Resultados Esperados
- **PQR-2468 (Ka 2021)**: 1 manutenção, R$ 800,00 custo total (reparo de motor)
- **JKL-3456 (Onix 2022)**: 1 manutenção, R$ 600,00 custo total (troca de pneus)
- **DEF-5678 (Corolla 2023)**: 1 manutenção, R$ 380,00 custo total (revisão preventiva)

### Insights Práticos
- **Manutenção Preventiva**: Veículos com custos altos precisam de atenção especial
- **Decisão de Venda**: Veículos com custos excessivos podem ser vendidos
- **Orçamento**: Planejar orçamento de manutenção baseado no histórico
- **Qualidade**: Investir em veículos de melhor qualidade para reduzir custos

---

## 4. ANÁLISE DE PAGAMENTOS POR FORMA

### Consulta SQL
```sql
SELECT 
    forma_pagamento,
    COUNT(*) AS total_pagamentos,
    SUM(valor_pago) AS valor_total_pago,
    AVG(valor_pago) AS valor_medio_pagamento,
    COUNT(CASE WHEN status_pagamento = 'PAGO' THEN 1 END) AS pagamentos_realizados,
    COUNT(CASE WHEN status_pagamento = 'PENDENTE' THEN 1 END) AS pagamentos_pendentes
FROM PAGAMENTO
GROUP BY forma_pagamento
ORDER BY valor_total_pago DESC;
```

### Objetivo
Analisar as preferências dos clientes por formas de pagamento e identificar tendências.

### Resultados Esperados
- **CARTAO_CREDITO**: 4 pagamentos, R$ 2.945,00 total, R$ 736,25 médio
- **PIX**: 4 pagamentos, R$ 1.925,00 total, R$ 481,25 médio
- **CARTAO_DEBITO**: 2 pagamentos, R$ 1.150,00 total, R$ 575,00 médio

### Insights Práticos
- **Facilidade de Pagamento**: PIX está crescendo devido à praticidade
- **Taxas**: Considerar custos de transação de cada forma de pagamento
- **Promoções**: Oferecer descontos para formas de pagamento preferenciais
- **Liquidez**: Cartão de crédito oferece melhor fluxo de caixa

---

## 5. RELATÓRIO DE CLIENTES MAIS ATIVOS

### Consulta SQL
```sql
SELECT 
    c.nome_completo AS cliente,
    c.email,
    COUNT(ca.cod_contrato) AS total_contratos,
    SUM(ca.valor_total) AS valor_total_gasto,
    AVG(ca.valor_total) AS ticket_medio,
    MAX(ca.data_fim) AS ultimo_aluguel
FROM CLIENTE c
LEFT JOIN CONTRATO_ALUGUEL ca ON c.cod_cliente = ca.cod_cliente
WHERE c.status_ativo = TRUE
GROUP BY c.cod_cliente, c.nome_completo, c.email
ORDER BY total_contratos DESC, valor_total_gasto DESC;
```

### Objetivo
Identificar os clientes mais valiosos para programas de fidelidade e marketing direcionado.

### Resultados Esperados
- **João Silva Santos**: 1 contrato, R$ 600,00 gasto total, R$ 600,00 ticket médio
- **Maria Oliveira Costa**: 1 contrato, R$ 650,00 gasto total, R$ 650,00 ticket médio
- **Pedro Almeida Souza**: 1 contrato, R$ 700,00 gasto total, R$ 700,00 ticket médio

### Insights Práticos
- **Programa de Fidelidade**: Criar benefícios para clientes frequentes
- **Marketing**: Segmentar campanhas baseadas no valor do cliente
- **Retenção**: Desenvolver estratégias para manter clientes valiosos
- **Upselling**: Oferecer serviços premium para clientes de alto valor

---

## 6. ANÁLISE DE PERFORMANCE POR MÊS

### Consulta SQL
```sql
SELECT 
    MONTH(ca.data_inicio) AS mes,
    YEAR(ca.data_inicio) AS ano,
    COUNT(ca.cod_contrato) AS total_contratos,
    SUM(ca.valor_total) AS receita_mensal,
    AVG(ca.valor_total) AS ticket_medio_mensal,
    COUNT(DISTINCT ca.cod_cliente) AS clientes_unicos
FROM CONTRATO_ALUGUEL ca
WHERE ca.status_contrato = 'FINALIZADO'
GROUP BY YEAR(ca.data_inicio), MONTH(ca.data_inicio)
ORDER BY ano DESC, mes DESC;
```

### Objetivo
Analisar a sazonalidade do negócio e identificar tendências mensais.

### Resultados Esperados
- **Janeiro 2024**: 1 contrato, R$ 600,00 receita, R$ 600,00 ticket médio, 1 cliente único
- **Fevereiro 2024**: 1 contrato, R$ 650,00 receita, R$ 650,00 ticket médio, 1 cliente único
- **Março 2024**: 1 contrato, R$ 700,00 receita, R$ 700,00 ticket médio, 1 cliente único

### Insights Práticos
- **Sazonalidade**: Identificar meses de maior/menor demanda
- **Planejamento**: Ajustar estoque e funcionários conforme sazonalidade
- **Promoções**: Criar campanhas em períodos de baixa demanda
- **Orçamento**: Planejar metas mensais baseadas no histórico

---

## 7. RELATÓRIO DE FUNCIONÁRIOS E SUAS MANUTENÇÕES

### Consulta SQL
```sql
SELECT 
    f.nome_completo AS funcionario,
    f.cargo,
    COUNT(m.cod_manutencao) AS total_manutencoes_realizadas,
    SUM(m.custo_manutencao) AS custo_total_manutencoes,
    AVG(m.custo_manutencao) AS custo_medio_manutencao,
    MAX(m.data_manutencao) AS ultima_manutencao
FROM FUNCIONARIO f
LEFT JOIN MANUTENCAO m ON f.cod_funcionario = m.cod_funcionario
WHERE f.status_ativo = TRUE
GROUP BY f.cod_funcionario, f.nome_completo, f.cargo
ORDER BY total_manutencoes_realizadas DESC;
```

### Objetivo
Avaliar a produtividade da equipe de manutenção e distribuir responsabilidades.

### Resultados Esperados
- **João Pedro Oliveira (Mecânico Chefe)**: 4 manutenções, R$ 1.850,00 custo total
- **Fernanda Almeida (Mecânica)**: 3 manutenções, R$ 1.100,00 custo total
- **Paulo Roberto Souza (Mecânico)**: 3 manutenções, R$ 1.230,00 custo total

### Insights Práticos
- **Produtividade**: Identificar funcionários mais eficientes
- **Capacitação**: Treinar funcionários com menor produtividade
- **Distribuição**: Balancear carga de trabalho entre a equipe
- **Especialização**: Desenvolver especialidades dentro da equipe

---

## 8. ANÁLISE DE CONTRATOS POR STATUS

### Consulta SQL
```sql
SELECT 
    status_contrato,
    COUNT(*) AS total_contratos,
    SUM(valor_total) AS valor_total_contratos,
    AVG(valor_total) AS valor_medio_contrato,
    MIN(data_inicio) AS primeiro_contrato,
    MAX(data_inicio) AS ultimo_contrato
FROM CONTRATO_ALUGUEL
GROUP BY status_contrato
ORDER BY total_contratos DESC;
```

### Objetivo
Monitorar o status dos contratos para identificar problemas operacionais.

### Resultados Esperados
- **FINALIZADO**: 9 contratos, R$ 5.685,00 total, R$ 631,67 médio
- **ATIVO**: 1 contrato, R$ 805,00 total, R$ 805,00 médio
- **CANCELADO**: 0 contratos

### Insights Práticos
- **Taxa de Conclusão**: 90% dos contratos são finalizados com sucesso
- **Gestão de Risco**: Monitorar contratos ativos para evitar problemas
- **Processo**: Otimizar processo de finalização de contratos
- **Prevenção**: Implementar medidas para reduzir cancelamentos

---

## 9. RELATÓRIO COMPLETO DE CONTRATOS (Múltiplos JOINs)

### Consulta SQL
```sql
SELECT 
    ca.cod_contrato,
    c.nome_completo AS cliente,
    f.nome_completo AS funcionario_responsavel,
    v.placa,
    v.modelo,
    v.marca,
    ca.data_inicio,
    ca.data_fim,
    ca.valor_total,
    ca.status_contrato,
    p.forma_pagamento,
    p.status_pagamento AS status_pagamento_contrato
FROM CONTRATO_ALUGUEL ca
INNER JOIN CLIENTE c ON ca.cod_cliente = c.cod_cliente
INNER JOIN FUNCIONARIO f ON ca.cod_funcionario = f.cod_funcionario
INNER JOIN VEICULO v ON ca.cod_veiculo = v.cod_veiculo
LEFT JOIN PAGAMENTO p ON ca.cod_contrato = p.cod_contrato
ORDER BY ca.data_inicio DESC;
```

### Objetivo
Fornecer uma visão completa de todos os contratos com informações detalhadas.

### Insights Práticos
- **Visão 360°**: Permite análise completa de cada contrato
- **Rastreabilidade**: Facilita identificação de problemas específicos
- **Relatórios Gerenciais**: Base para relatórios executivos
- **Auditoria**: Facilita processos de auditoria interna

---

## 10. ANÁLISE DE RENTABILIDADE POR VEÍCULO (Múltiplos JOINs)

### Consulta SQL
```sql
SELECT 
    v.placa,
    v.modelo,
    v.marca,
    v.valor_diaria,
    COUNT(ca.cod_contrato) AS total_alugueis,
    SUM(ca.valor_total) AS receita_total,
    SUM(m.custo_manutencao) AS custo_total_manutencao,
    (SUM(ca.valor_total) - COALESCE(SUM(m.custo_manutencao), 0)) AS lucro_liquido,
    ROUND(((SUM(ca.valor_total) - COALESCE(SUM(m.custo_manutencao), 0)) / SUM(ca.valor_total)) * 100, 2) AS margem_lucro_percentual
FROM VEICULO v
LEFT JOIN CONTRATO_ALUGUEL ca ON v.cod_veiculo = ca.cod_veiculo
LEFT JOIN MANUTENCAO m ON v.cod_veiculo = m.cod_veiculo
GROUP BY v.cod_veiculo, v.placa, v.modelo, v.marca, v.valor_diaria
ORDER BY lucro_liquido DESC;
```

### Objetivo
Calcular a rentabilidade real de cada veículo considerando receitas e custos de manutenção.

### Resultados Esperados
- **VWX-9753 (Cruze 2023)**: R$ 875,00 receita, R$ 400,00 custo, R$ 475,00 lucro (54,29% margem)
- **ABC-1234 (Civic 2022)**: R$ 600,00 receita, R$ 350,00 custo, R$ 250,00 lucro (41,67% margem)
- **DEF-5678 (Corolla 2023)**: R$ 650,00 receita, R$ 380,00 custo, R$ 270,00 lucro (41,54% margem)

### Insights Práticos
- **ROI por Veículo**: Identificar veículos com melhor retorno sobre investimento
- **Decisões de Compra**: Priorizar modelos com maior margem de lucro
- **Precificação**: Ajustar valores de diária baseado na rentabilidade
- **Gestão de Frota**: Vender veículos com baixa rentabilidade

---

## RESUMO DOS INSIGHTS ESTRATÉGICOS

### 1. **Gestão de Performance**
- Implementar sistema de metas baseado no histórico de cada funcionário
- Criar programa de incentivos para vendedores de alta performance
- Desenvolver treinamentos específicos para áreas de baixa performance

### 2. **Otimização da Frota**
- Investir em modelos com maior rentabilidade (Cruze, Civic, Corolla)
- Implementar política de renovação baseada em ROI
- Desenvolver estratégias de precificação dinâmica

### 3. **Gestão de Custos**
- Monitorar custos de manutenção por veículo
- Implementar manutenção preventiva para reduzir custos
- Desenvolver parcerias com oficinas para reduzir custos

### 4. **Relacionamento com Clientes**
- Criar programa de fidelidade para clientes de alto valor
- Implementar marketing direcionado baseado em segmentação
- Desenvolver estratégias de retenção de clientes

### 5. **Análise de Tendências**
- Monitorar sazonalidade para planejamento estratégico
- Acompanhar preferências de pagamento dos clientes
- Desenvolver previsões baseadas em dados históricos

### 6. **Operacional**
- Otimizar processos de finalização de contratos
- Implementar controles de qualidade na manutenção
- Desenvolver indicadores de performance operacional

---

## CONCLUSÃO

As consultas SQL implementadas fornecem uma base sólida para a tomada de decisões estratégicas na VelozCar. Através da análise de dados, é possível identificar oportunidades de melhoria, otimizar operações e aumentar a rentabilidade do negócio. A implementação de um sistema de Business Intelligence baseado nessas consultas permitirá à empresa tomar decisões mais assertivas e competitivas no mercado de aluguel de veículos.
