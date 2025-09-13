# MODELO CONCEITUAL E-R - SISTEMA VELOZCAR

## ENTIDADES E ATRIBUTOS

### 1. CLIENTE
- **PK**: cod_cliente (INT)
- **Atributos**:
  - nome_completo (VARCHAR)
  - cpf (VARCHAR)
  - telefone (VARCHAR)
  - email (VARCHAR)
  - endereco (VARCHAR)
  - data_nascimento (DATE)
  - cnh_numero (VARCHAR)
  - cnh_validade (DATE)

### 2. FUNCIONARIO
- **PK**: cod_funcionario (INT)
- **Atributos**:
  - nome_completo (VARCHAR)
  - cpf (VARCHAR)
  - telefone (VARCHAR)
  - email (VARCHAR)
  - cargo (VARCHAR)
  - salario (DECIMAL)
  - data_admissao (DATE)
  - status_ativo (BOOLEAN)

### 3. VEICULO
- **PK**: cod_veiculo (INT)
- **Atributos**:
  - placa (VARCHAR)
  - modelo (VARCHAR)
  - marca (VARCHAR)
  - ano_fabricacao (INT)
  - cor (VARCHAR)
  - quilometragem (INT)
  - valor_diaria (DECIMAL)
  - status_disponivel (BOOLEAN)

### 4. CONTRATO_ALUGUEL
- **PK**: cod_contrato (INT)
- **FK**: cod_cliente (INT) → CLIENTE
- **FK**: cod_funcionario (INT) → FUNCIONARIO
- **FK**: cod_veiculo (INT) → VEICULO
- **Atributos**:
  - data_inicio (DATE)
  - data_fim (DATE)
  - valor_total (DECIMAL)
  - status_contrato (VARCHAR)
  - observacoes (TEXT)
  - quilometragem_inicial (INT)
  - quilometragem_final (INT)

### 5. PAGAMENTO
- **PK**: cod_pagamento (INT)
- **FK**: cod_contrato (INT) → CONTRATO_ALUGUEL
- **Atributos**:
  - valor_pago (DECIMAL)
  - data_pagamento (DATE)
  - forma_pagamento (VARCHAR)
  - status_pagamento (VARCHAR)
  - numero_transacao (VARCHAR)
  - observacoes (TEXT)

### 6. MANUTENCAO
- **PK**: cod_manutencao (INT)
- **FK**: cod_veiculo (INT) → VEICULO
- **FK**: cod_funcionario (INT) → FUNCIONARIO
- **Atributos**:
  - tipo_manutencao (VARCHAR)
  - data_manutencao (DATE)
  - custo_manutencao (DECIMAL)
  - descricao_servico (TEXT)
  - quilometragem_manutencao (INT)
  - proxima_manutencao (DATE)

## RELACIONAMENTOS E CARDINALIDADES

### Relacionamentos 1:N (Um para Muitos)

1. **CLIENTE** (1) ←→ (N) **CONTRATO_ALUGUEL**
   - Um cliente pode ter vários contratos de aluguel
   - Um contrato pertence a apenas um cliente

2. **FUNCIONARIO** (1) ←→ (N) **CONTRATO_ALUGUEL**
   - Um funcionário pode processar vários contratos
   - Um contrato é processado por apenas um funcionário

3. **VEICULO** (1) ←→ (N) **CONTRATO_ALUGUEL**
   - Um veículo pode ser alugado várias vezes
   - Um contrato envolve apenas um veículo

4. **CONTRATO_ALUGUEL** (1) ←→ (N) **PAGAMENTO**
   - Um contrato pode ter vários pagamentos (parcelas)
   - Um pagamento pertence a apenas um contrato

5. **VEICULO** (1) ←→ (N) **MANUTENCAO**
   - Um veículo pode ter várias manutenções
   - Uma manutenção é feita em apenas um veículo

6. **FUNCIONARIO** (1) ←→ (N) **MANUTENCAO**
   - Um funcionário pode realizar várias manutenções
   - Uma manutenção é realizada por apenas um funcionário

## OBSERVAÇÕES IMPORTANTES

- Todos os relacionamentos são 1:N, não havendo relacionamentos N:N
- Não foi necessário criar tabelas associativas
- As chaves estrangeiras garantem a integridade referencial
- Cada entidade possui pelo menos 6 atributos conforme solicitado
- O modelo contempla todas as necessidades do sistema VelozCar
