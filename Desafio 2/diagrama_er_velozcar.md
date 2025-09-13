# DIAGRAMA E-R - SISTEMA VELOZCAR

## Diagrama Entidade-Relacionamento

```mermaid
erDiagram
    CLIENTE {
        int cod_cliente PK
        varchar nome_completo
        varchar cpf UK
        varchar telefone
        varchar email UK
        varchar endereco
        date data_nascimento
        varchar cnh_numero UK
        date cnh_validade
    }
    
    FUNCIONARIO {
        int cod_funcionario PK
        varchar nome_completo
        varchar cpf UK
        varchar telefone
        varchar email UK
        varchar cargo
        decimal salario
        date data_admissao
        boolean status_ativo
    }
    
    VEICULO {
        int cod_veiculo PK
        varchar placa UK
        varchar modelo
        varchar marca
        int ano_fabricacao
        varchar cor
        int quilometragem
        decimal valor_diaria
        boolean status_disponivel
    }
    
    CONTRATO_ALUGUEL {
        int cod_contrato PK
        int cod_cliente FK
        int cod_funcionario FK
        int cod_veiculo FK
        date data_inicio
        date data_fim
        decimal valor_total
        varchar status_contrato
        text observacoes
        int quilometragem_inicial
        int quilometragem_final
    }
    
    PAGAMENTO {
        int cod_pagamento PK
        int cod_contrato FK
        decimal valor_pago
        date data_pagamento
        varchar forma_pagamento
        varchar status_pagamento
        varchar numero_transacao
        text observacoes
    }
    
    MANUTENCAO {
        int cod_manutencao PK
        int cod_veiculo FK
        int cod_funcionario FK
        varchar tipo_manutencao
        date data_manutencao
        decimal custo_manutencao
        text descricao_servico
        int quilometragem_manutencao
        date proxima_manutencao
    }

    %% Relacionamentos 1:N
    CLIENTE ||--o{ CONTRATO_ALUGUEL : "possui"
    FUNCIONARIO ||--o{ CONTRATO_ALUGUEL : "processa"
    VEICULO ||--o{ CONTRATO_ALUGUEL : "é_alugado_em"
    CONTRATO_ALUGUEL ||--o{ PAGAMENTO : "tem"
    VEICULO ||--o{ MANUTENCAO : "recebe"
    FUNCIONARIO ||--o{ MANUTENCAO : "realiza"
```

## Legenda dos Relacionamentos

- **||--o{** : Relacionamento 1:N (Um para Muitos)
- **PK** : Chave Primária
- **FK** : Chave Estrangeira  
- **UK** : Chave Única

## Resumo das Cardinalidades

1. **CLIENTE (1) ←→ (N) CONTRATO_ALUGUEL**
   - Um cliente pode ter vários contratos
   - Um contrato pertence a apenas um cliente

2. **FUNCIONARIO (1) ←→ (N) CONTRATO_ALUGUEL**
   - Um funcionário pode processar vários contratos
   - Um contrato é processado por apenas um funcionário

3. **VEICULO (1) ←→ (N) CONTRATO_ALUGUEL**
   - Um veículo pode ser alugado várias vezes
   - Um contrato envolve apenas um veículo

4. **CONTRATO_ALUGUEL (1) ←→ (N) PAGAMENTO**
   - Um contrato pode ter vários pagamentos
   - Um pagamento pertence a apenas um contrato

5. **VEICULO (1) ←→ (N) MANUTENCAO**
   - Um veículo pode ter várias manutenções
   - Uma manutenção é feita em apenas um veículo

6. **FUNCIONARIO (1) ←→ (N) MANUTENCAO**
   - Um funcionário pode realizar várias manutenções
   - Uma manutenção é realizada por apenas um funcionário
