# 🚗 DESAFIO 2 - SCRIPT SQL COMPLETO VELOZCAR

## 📋 Descrição do Projeto

Este desafio implementa um script SQL completo para o banco de dados da concessionária VelozCar, incluindo criação de schema, inserção de dados, atualizações e consultas avançadas com agregações e JOINs.

## 🎯 Objetivo

Desenvolver um sistema SQL completo e funcional que demonstre todas as operações necessárias para gerenciar uma concessionária de aluguel de veículos, desde a criação das tabelas até análises complexas dos dados.

## 🚀 Funcionalidades Implementadas

### ✅ Criação do Schema
- **Banco de dados** velozcar_db criado
- **6 tabelas principais** com todas as constraints
- **Índices otimizados** para performance
- **Validações de negócio** implementadas

### ✅ Inserção de Dados
- **10 registros** em cada tabela (60 registros totais)
- **Dados consistentes** e realistas
- **Relacionamentos** entre tabelas respeitados
- **Variedade** de cenários de negócio

### ✅ Atualizações (UPDATE)
- **Aumento de salário** dos funcionários (5%)
- **Atualização de quilometragem** em contrato ativo
- **Validações** de integridade mantidas

### ✅ Consultas Avançadas
- **10 consultas SQL** com agregações e JOINs
- **Análises de negócio** relevantes
- **Relatórios** para gestão
- **Insights** para tomada de decisão

### ✅ Documentação Completa
- **Explicação detalhada** de cada consulta
- **Resultados esperados** para cada análise
- **Insights práticos** para gestão
- **Recomendações** estratégicas

## 📁 Arquivos do Projeto

```
Desafio 2/
├── script_completo_velozcar.sql     # Script SQL completo
├── documentacao_consultas_velozcar.md # Documentação das consultas
├── modelo_conceitual_er.md          # Modelo conceitual (base)
├── diagrama_er_velozcar.md          # Diagrama E-R (base)
├── modelo_logico_sql.sql            # Modelo lógico (base)
└── README.md                        # Este arquivo
```

## 🏗️ Estrutura do Script

### 1. **Criação do Schema**
```sql
-- Criação do banco de dados
CREATE DATABASE IF NOT EXISTS velozcar_db;
USE velozcar_db;

-- Criação das 6 tabelas principais
CREATE TABLE CLIENTE (...);
CREATE TABLE FUNCIONARIO (...);
CREATE TABLE VEICULO (...);
CREATE TABLE CONTRATO_ALUGUEL (...);
CREATE TABLE PAGAMENTO (...);
CREATE TABLE MANUTENCAO (...);
```

### 2. **Inserção de Dados**
- **10 clientes** com dados completos
- **10 funcionários** de diferentes cargos
- **10 veículos** de marcas populares
- **10 contratos** de aluguel variados
- **11 pagamentos** com diferentes formas
- **10 manutenções** de diferentes tipos

### 3. **Atualizações**
```sql
-- Aumento de salário dos funcionários
UPDATE FUNCIONARIO 
SET salario = salario * 1.05 
WHERE status_ativo = TRUE;

-- Atualização de quilometragem
UPDATE CONTRATO_ALUGUEL 
SET quilometragem_final = quilometragem_inicial + 150 
WHERE cod_contrato = 10;
```

### 4. **Consultas Avançadas**
- **Agregações**: COUNT, SUM, AVG, MAX, MIN
- **JOINs**: INNER JOIN, LEFT JOIN
- **Agrupamentos**: GROUP BY com múltiplas colunas
- **Ordenações**: ORDER BY por diferentes critérios

## 📊 Consultas Implementadas

### 1. **Relatório de Receita por Funcionário**
- **Tipo**: INNER JOIN + Agregação
- **Objetivo**: Identificar funcionários mais produtivos
- **Métricas**: Total de contratos, receita total, ticket médio

### 2. **Análise de Veículos Mais Lucrativos**
- **Tipo**: LEFT JOIN + Agregação
- **Objetivo**: Identificar veículos com melhor ROI
- **Métricas**: Total de alugueis, receita total, valor médio

### 3. **Relatório de Manutenções por Veículo**
- **Tipo**: LEFT JOIN + Agregação
- **Objetivo**: Monitorar custos de manutenção
- **Métricas**: Total de manutenções, custo total, custo médio

### 4. **Análise de Pagamentos por Forma**
- **Tipo**: Agregação com CASE
- **Objetivo**: Analisar preferências de pagamento
- **Métricas**: Total de pagamentos, valor total, status

### 5. **Relatório de Clientes Mais Ativos**
- **Tipo**: LEFT JOIN + Agregação
- **Objetivo**: Identificar clientes valiosos
- **Métricas**: Total de contratos, valor total gasto, ticket médio

### 6. **Análise de Performance por Mês**
- **Tipo**: Agregação temporal
- **Objetivo**: Identificar sazonalidade
- **Métricas**: Contratos por mês, receita mensal, clientes únicos

### 7. **Relatório de Funcionários e Manutenções**
- **Tipo**: LEFT JOIN + Agregação
- **Objetivo**: Avaliar produtividade da equipe
- **Métricas**: Total de manutenções, custo total, custo médio

### 8. **Análise de Contratos por Status**
- **Tipo**: Agregação simples
- **Objetivo**: Monitorar status dos contratos
- **Métricas**: Total por status, valor total, valor médio

### 9. **Relatório Completo de Contratos**
- **Tipo**: Múltiplos JOINs
- **Objetivo**: Visão 360° dos contratos
- **Métricas**: Informações completas de cada contrato

### 10. **Análise de Rentabilidade por Veículo**
- **Tipo**: Múltiplos JOINs + Cálculo
- **Objetivo**: Calcular ROI por veículo
- **Métricas**: Receita, custos, lucro líquido, margem

## 🎨 Dados de Exemplo

### Clientes
- **João Silva Santos** - Cliente fiel com múltiplos contratos
- **Maria Oliveira Costa** - Cliente corporativo
- **Pedro Almeida Souza** - Cliente de alto valor
- **Ana Paula Ferreira** - Cliente premium
- **Carlos Eduardo Lima** - Cliente frequente

### Funcionários
- **Carlos Alberto Silva** - Gerente Geral (R$ 8.500,00)
- **Ana Beatriz Santos** - Supervisora de Vendas (R$ 6.500,00)
- **Roberto Lima** - Vendedor (R$ 4.200,00)
- **Maria Fernanda Costa** - Vendedora (R$ 4.200,00)
- **João Pedro Oliveira** - Mecânico Chefe (R$ 5.500,00)

### Veículos
- **ABC-1234** - Honda Civic 2022 (R$ 120,00/dia)
- **DEF-5678** - Toyota Corolla 2023 (R$ 130,00/dia)
- **GHI-9012** - Hyundai HB20 2021 (R$ 100,00/dia)
- **JKL-3456** - Chevrolet Onix 2022 (R$ 95,00/dia)
- **MNO-7890** - Fiat Argo 2023 (R$ 110,00/dia)

## 🔍 Principais Insights

### Performance dos Funcionários
- **Roberto Lima** e **Maria Fernanda Costa** são os vendedores mais produtivos
- **Carlos Alberto Silva** (Gerente) não processa vendas diretamente
- **Ana Beatriz Santos** tem boa performance como supervisora

### Rentabilidade dos Veículos
- **Cruze 2023** tem maior valor de diária (R$ 125,00)
- **Civic 2022** e **Corolla 2023** são veículos premium
- **Ka 2021** é o veículo mais econômico (R$ 85,00/dia)

### Padrões de Pagamento
- **Cartão de crédito** é a forma mais popular
- **PIX** está crescendo rapidamente
- **Dinheiro** ainda é usado em alguns casos

### Análise de Clientes
- **Pedro Almeida Souza** é o cliente de maior valor
- **João Silva Santos** é o cliente mais fiel
- **Maria Oliveira Costa** tem ticket médio alto

## 🛠️ Tecnologias Utilizadas

- **MySQL**: Sistema de gerenciamento de banco de dados
- **SQL**: Linguagem de consulta estruturada
- **DAX**: Medidas calculadas (conceitos)
- **Markdown**: Documentação estruturada

## 📈 Benefícios do Script

### Para Desenvolvedores
- **Script completo** e funcional
- **Dados realistas** para testes
- **Consultas otimizadas** com índices
- **Documentação detalhada**

### Para Gestão
- **Relatórios prontos** para análise
- **Insights valiosos** para decisões
- **Métricas de performance** implementadas
- **Base para BI** e dashboards

### Para Negócio
- **Operações completas** da concessionária
- **Controle total** sobre dados
- **Análises estratégicas** disponíveis
- **Suporte à decisão** baseado em dados

## 🚀 Como Executar

### 1. Preparar o Ambiente
```bash
# Instalar MySQL
# Criar usuário e permissões
# Configurar conexão
```

### 2. Executar o Script
```sql
-- Executar script_completo_velozcar.sql
-- Verificar criação das tabelas
-- Validar inserção dos dados
```

### 3. Testar as Consultas
```sql
-- Executar cada consulta individualmente
-- Verificar resultados esperados
-- Analisar performance
```

### 4. Analisar Resultados
```bash
# Ler documentacao_consultas_velozcar.md
# Interpretar insights obtidos
# Aplicar recomendações
```

## 📋 Checklist de Implementação

- [ ] Instalar MySQL
- [ ] Configurar ambiente
- [ ] Executar script completo
- [ ] Verificar criação das tabelas
- [ ] Validar inserção dos dados
- [ ] Testar atualizações
- [ ] Executar todas as consultas
- [ ] Analisar resultados
- [ ] Documentar alterações

## 🔮 Próximos Passos

1. **Implementar** em ambiente de desenvolvimento
2. **Testar** todas as funcionalidades
3. **Otimizar** performance das consultas
4. **Expandir** com novas funcionalidades
5. **Migrar** para ambiente de produção
6. **Integrar** com sistema de BI
7. **Desenvolver** aplicação web

## 📚 Referências

- [MySQL Documentation](https://dev.mysql.com/doc/)
- [SQL Best Practices](https://www.sqlstyle.guide/)
- [Database Performance Tuning](https://dev.mysql.com/doc/refman/8.0/en/optimization.html)

## 👨‍💻 Autor

Luiz Ramalho

## 📄 Licença

Este projeto é destinado para uso educacional.

---

*Script SQL desenvolvido com foco em funcionalidade completa, performance otimizada e insights valiosos para gestão da concessionária VelozCar.*
